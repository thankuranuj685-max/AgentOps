import os
import uuid
from datetime import datetime
from typing import List
from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

from backend.models import Incident, IncidentStatus, Severity, TelemetryPayload
from backend.ml_detector import MLAnomalyAndClusterEngine
from backend.ai_investigator import AIInvestigationEngine
from backend.sandbox_runner import SandboxTestRunner

app = FastAPI(title="AgentOps Platform API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

ml_engine = MLAnomalyAndClusterEngine()
ai_engine = AIInvestigationEngine()
sandbox = SandboxTestRunner()

incidents_db: List[Incident] = []
telemetry_history: List[dict] = []
active_sockets: List[WebSocket] = []


async def broadcast(event: dict):
    dead = []
    for ws in active_sockets:
        try:
            await ws.send_json(event)
        except Exception:
            dead.append(ws)
    for ws in dead:
        active_sockets.remove(ws)


@app.get("/api/health")
def health():
    return {
        "status": "healthy",
        "active_incidents": len([i for i in incidents_db if i.status != IncidentStatus.DEPLOYED]),
        "resolved_incidents": len([i for i in incidents_db if i.status == IncidentStatus.DEPLOYED]),
        "telemetry_points": len(telemetry_history),
    }


@app.get("/api/incidents", response_model=List[Incident])
def list_incidents():
    return incidents_db


@app.get("/api/telemetry")
def get_telemetry():
    return telemetry_history[-60:]


@app.post("/api/ingest")
async def ingest_telemetry(payload: TelemetryPayload):
    is_anomaly, anomaly_score = ml_engine.score_telemetry(payload)

    point = {
        "timestamp": payload.timestamp.isoformat(),
        "service": payload.service,
        "endpoint": payload.endpoint,
        "latency_ms": payload.latency_ms,
        "cpu_percent": payload.cpu_percent,
        "memory_mb": payload.memory_mb,
        "status_code": payload.status_code,
        "is_anomaly": is_anomaly,
        "anomaly_score": anomaly_score,
    }
    telemetry_history.append(point)
    await broadcast({"type": "telemetry", "data": point})

    if not is_anomaly:
        return {"status": "normal", "anomaly_score": anomaly_score}

    # Check if stack trace belongs to an existing incident cluster
    trace_sig = f"{payload.error_type or ''} {payload.error_message or ''} {payload.stack_trace or ''}"
    existing_sigs = [f"{i.error_type} {i.error_message} {i.stack_trace}" for i in incidents_db]
    cluster_idx = ml_engine.find_matching_cluster(trace_sig, existing_sigs)

    if cluster_idx >= 0:
        inc = incidents_db[cluster_idx]
        inc.occurrences += 1
        inc.updated_at = datetime.utcnow()
        await broadcast({"type": "incident_updated", "data": inc.model_dump(mode="json")})
        return {"status": "clustered", "incident_id": inc.id, "occurrences": inc.occurrences}

    # New incident -> Run AI Investigation + Sandbox Validation
    analysis = ai_engine.investigate_and_patch(payload)
    test_results = sandbox.validate_patch(payload.source_file or "", analysis["patched_code"])
    all_passed = all(t.passed for t in test_results)

    incident = Incident(
        id=f"INC-{str(uuid.uuid4())[:6].upper()}",
        title=analysis["title"],
        service=payload.service,
        category=analysis["category"],
        severity=Severity.CRITICAL if payload.status_code >= 500 else Severity.HIGH,
        status=IncidentStatus.VALIDATED if all_passed else IncidentStatus.PATCH_READY,
        anomaly_score=anomaly_score,
        error_type=payload.error_type or "PerformanceAnomaly",
        error_message=payload.error_message or f"Latency spike ({payload.latency_ms}ms)",
        stack_trace=payload.stack_trace or "No stack trace attached",
        source_file=payload.source_file or "sample_target_app/buggy_service.py",
        commit_hash=payload.commit_hash or "a94f21c",
        root_cause=analysis["root_cause"],
        reasoning_steps=analysis["reasoning_steps"],
        confidence=analysis["confidence"],
        suggested_patch_diff=analysis["suggested_patch_diff"],
        patched_code=analysis["patched_code"],
        test_results=test_results,
    )
    incidents_db.insert(0, incident)
    await broadcast({"type": "incident_created", "data": incident.model_dump(mode="json")})
    return {"status": "incident_created", "incident": incident}


@app.post("/api/incidents/{incident_id}/deploy")
async def deploy_patch(incident_id: str):
    for inc in incidents_db:
        if inc.id == incident_id:
            if inc.patched_code and os.path.exists(inc.source_file):
                with open(inc.source_file, "w", encoding="utf-8") as f:
                    f.write(inc.patched_code)
            inc.status = IncidentStatus.DEPLOYED
            inc.updated_at = datetime.utcnow()
            await broadcast({"type": "incident_updated", "data": inc.model_dump(mode="json")})
            return {"status": "deployed", "incident_id": inc.id}
    raise HTTPException(status_code=404, detail="Incident not found")


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    active_sockets.append(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        if websocket in active_sockets:
            active_sockets.remove(websocket)
