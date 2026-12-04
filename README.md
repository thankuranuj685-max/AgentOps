# 🚀 AgentOps – Autonomous AI System for Detecting and Fixing Software Failures

<p align="center">
  <strong>Detect. Investigate. Fix. Recover.</strong>
</p>

<p align="center">
  An intelligent software reliability platform that detects application failures, investigates their root causes, and assists in generating automated fixes.
</p>

---

## 📌 Overview

**AgentOps** is an AI-powered software reliability and monitoring platform designed to identify, investigate, and help resolve software failures automatically.

Traditional debugging often requires developers to manually inspect logs, identify errors, and locate the root cause of application failures. AgentOps aims to simplify this process through machine learning-based anomaly detection, error analysis, automated investigation, and sandbox-based testing.

The platform demonstrates how intelligent automation can make software debugging faster and more efficient.

## 🎯 Problem Statement

Modern applications can experience unexpected failures, abnormal behavior, and performance issues.

Developers often spend significant time:
- 🔍 Identifying unusual application behavior.
- 📊 Analyzing logs and error patterns.
- 🧠 Investigating possible root causes.
- 🛠️ Developing and testing fixes.
- 🔄 Verifying whether an issue has been resolved.

AgentOps aims to automate and simplify these debugging activities.

## ✨ Key Features

- 🔍 **Automated Failure Detection** – Identifies abnormal application behavior using machine learning.
- 🧠 **ML-Based Anomaly Detection** – Uses Isolation Forest to detect unusual telemetry patterns.
- 📊 **Error Pattern Analysis** – Uses TF-IDF-based analysis to group similar error messages.
- 🕵️ **Automated Investigation** – Performs rule-based analysis to identify potential causes of failures.
- 🛠️ **Fix Recommendations** – Provides predefined fixes for recognized failure patterns.
- 🧪 **Sandbox-Based Testing** – Uses a temporary testing environment to run pytest-based validation.
- 📈 **Interactive Dashboard** – Provides a frontend interface to interact with the system.
- ⚡ **Failure Simulation** – Includes a sample application for generating and testing failure scenarios.

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Sample Target Application] --> B[Failure and Telemetry Generation]
    B --> C[Backend API - FastAPI]
    C --> D[ML Anomaly Detector]
    D --> E[Error Pattern Analysis]
    E --> F[AI Investigation Module]
    F --> G[Fix Recommendation]
    G --> H[Sandbox Testing]
    H --> I[Results and Dashboard]
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| 🐍 Python | Backend development |
| ⚡ FastAPI | REST API development |
| 🤖 Scikit-learn | Machine learning and anomaly detection |
| 📊 TF-IDF | Error pattern analysis |
| 🧪 Pytest | Automated testing |
| 🌐 HTML, CSS, JavaScript | Frontend dashboard |
| 🔄 Uvicorn | ASGI server |

## 📂 Project Structure

```text
AgentOps/
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── ml_detector.py
│   ├── ai_investigator.py
│   ├── sandbox_runner.py
│   └── requirements.txt
│
├── frontend/
│   └── index.html
│
├── sample_target_app/
│   ├── __init__.py
│   ├── buggy_service.py
│   ├── test_buggy_service.py
│   └── traffic_generator.py
│
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

Follow these steps to run AgentOps locally.

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/thankuranuj685-max/AgentOps.git
```

### 2️⃣ Navigate to the Project

```bash
cd AgentOps
```

### 3️⃣ Create a Virtual Environment

```bash
python -m venv .venv
```

### 4️⃣ Activate the Virtual Environment

**Windows:**

```powershell
.venv\Scripts\activate
```

### 5️⃣ Install Dependencies

```bash
pip install -r backend/requirements.txt
```

### 6️⃣ Start the Backend Server

```bash
uvicorn backend.main:app --reload --port 8000
```

The backend API will be available at:

```text
http://127.0.0.1:8000
```

### 7️⃣ Access API Documentation

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

FastAPI provides interactive API documentation for exploring available endpoints.

### 8️⃣ Open the Frontend Dashboard

Open `frontend/index.html` in your browser.

Alternatively, start a local frontend server from the `frontend` directory:

```bash
python -m http.server 5500
```

Then visit:

```text
http://localhost:5500
```

## 🧪 Testing

AgentOps includes a sample buggy application and pytest test file for experimenting with application failures.

To run the sample tests:

```bash
pytest sample_target_app/test_buggy_service.py
```

## 🔬 How AgentOps Works

1. **Failure Generation:** The sample target application generates application behavior and failure scenarios.
2. **Data Analysis:** The backend processes application telemetry and error information.
3. **Anomaly Detection:** The Isolation Forest model identifies unusual patterns.
4. **Error Grouping:** TF-IDF-based analysis helps identify similar error messages.
5. **Investigation:** The investigation module analyzes recognized failure patterns.
6. **Fix Recommendation:** The system provides predefined fixes for supported error patterns.
7. **Validation:** The sandbox runner executes tests to evaluate proposed fixes.
8. **Results:** The results can be explored through the dashboard and backend API.

## 🚧 Current Implementation Status

AgentOps is an evolving academic project and research prototype.

Currently implemented:
- ML-based anomaly detection.
- TF-IDF-based error grouping.
- Rule-based failure investigation.
- Predefined fix recommendations.
- Pytest-based sandbox testing.
- FastAPI backend and frontend dashboard.
- Sample application for failure simulation.

Some advanced capabilities, including live LLM-powered investigation, production-grade container isolation, persistent storage, and safe automated deployment, remain future development goals.

## 🔮 Future Enhancements

- 🤖 Integrate LLM-powered root cause analysis.
- 🐳 Introduce Docker-based isolated execution environments.
- 🔄 Implement safe automated code repair.
- 📦 Add persistent database storage.
- 📊 Develop advanced monitoring and analytics dashboards.
- 🔔 Add real-time failure alerts and notifications.
- ☁️ Support cloud-based deployment and monitoring.
- 🔗 Integrate GitHub Actions for automated CI/CD workflows.

## 🎓 Academic Information

**Project Name:** AgentOps – Autonomous AI System for Detecting and Fixing Software Failures

**Domain:** Artificial Intelligence | Machine Learning | Software Engineering | DevOps

**Project Type:** Final-Year B.Tech Major Project

**Objective:** To explore intelligent automation for software failure detection, investigation, and recovery.

## 👨‍💻 Developer

**Anuj Thakur**

B.Tech – Computer Science and Engineering (Artificial Intelligence)

GitHub: [@thankuranuj685-max](https://github.com/thankuranuj685-max)

Project Repository: [AgentOps](https://github.com/thankuranuj685-max/AgentOps)

---

<p align="center">
  ⭐ If you find this project interesting, consider giving it a star!
</p>

<p align="center">
  <strong>Built with ❤️ and a passion for AI-driven software engineering.</strong>
</p>