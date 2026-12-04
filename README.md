# AgentOps — AI-Powered Software Monitoring, Debugging & Automated Repair Platform

AgentOps continuously ingests application logs, stack traces, and performance metrics, detects anomalies via Machine Learning (Isolation Forest + TF-IDF cosine similarity clustering), investigates root causes using an AI/LLM analysis engine, generates code patches, and validates fixes in an isolated test runner before surfacing them to developers.

## Project Structure
```text
agentops/
├── backend/
│   ├── main.py                 # FastAPI server, REST APIs & WebSocket live stream
│   ├── models.py               # Pydantic schemas (Telemetry, Incidents, Patches)
│   ├── ml_detector.py          # Isolation Forest anomaly detection & stack trace clustering
│   ├── ai_investigator.py      # AI Root-Cause Analysis & automated patch generator
│   ├── sandbox_runner.py       # Isolated pytest sandbox validator
│   └── requirements.txt
├── sample_target_app/
│   ├── buggy_service.py        # Simulated microservice with real injectable bugs
│   ├── test_buggy_service.py   # Automated test suite used by the sandbox runner
│   └── traffic_generator.py    # Simulates normal traffic + sudden failures
├── frontend/
│   └── index.html              # Interactive real-time AgentOps developer dashboard
└── README.md
```

## Quick Start (VS Code)

### 1. Create & Activate a Virtual Environment
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
```

### 2. Install Required Libraries
```bash
pip install -r backend/requirements.txt
```

### 3. Start the AgentOps Backend
```bash
uvicorn backend.main:app --reload --port 8000
```

### 4. Open the Interactive Dashboard
Open `frontend/index.html` in your browser (or use VS Code Live Server). It connects automatically to `http://localhost:8000` (and works in standalone simulation mode if offline).

### 5. Run the Fault Simulator (Optional, in a second terminal)
```bash
python sample_target_app/traffic_generator.py
```
