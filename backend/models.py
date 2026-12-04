from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional
from pydantic import BaseModel, Field


class Severity(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class IncidentStatus(str, Enum):
    DETECTING = "DETECTING"
    INVESTIGATING = "INVESTIGATING"
    PATCH_READY = "PATCH_READY"
    VALIDATED = "VALIDATED"
    DEPLOYED = "DEPLOYED"
    FAILED = "FAILED"


class TelemetryPayload(BaseModel):
    service: str = Field(..., example="payment-gateway-api")
    endpoint: str = Field(..., example="/api/v1/charge")
    latency_ms: float = Field(..., example=42.5)
    cpu_percent: float = Field(..., example=28.0)
    memory_mb: float = Field(..., example=256.0)
    status_code: int = Field(default=200)
    error_type: Optional[str] = None
    error_message: Optional[str] = None
    stack_trace: Optional[str] = None
    source_file: Optional[str] = None
    commit_hash: Optional[str] = "a94f21c"
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class TestResult(BaseModel):
    name: str
    passed: bool
    duration_ms: float
    output: str = ""


class Incident(BaseModel):
    id: str
    title: str
    service: str
    category: str
    severity: Severity
    status: IncidentStatus
    occurrences: int = 1
    anomaly_score: float = 0.0
    error_type: str
    error_message: str
    stack_trace: str
    source_file: str
    commit_hash: str
    root_cause: str = ""
    reasoning_steps: List[str] = []
    confidence: float = 0.0
    suggested_patch_diff: str = ""
    patched_code: str = ""
    test_results: List[TestResult] = []
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
