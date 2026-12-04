import random
import time
import traceback
import requests
from sample_target_app.buggy_service import calculate_order_total, process_payment

API_URL = "http://127.0.0.1:8000/api/ingest"


def send_telemetry(payload: dict):
    try:
        resp = requests.post(API_URL, json=payload, timeout=5)
        print(f"[{payload['endpoint']}] -> {resp.json()}")
    except Exception as e:
        print(f"Could not reach AgentOps backend: {e}")


def run_simulation():
    print("Starting AgentOps live traffic & fault simulator...")
    step = 0
    while True:
        step += 1
        # Every 4th request, trigger a real bug in buggy_service.py
        if step % 4 == 0:
            try:
                calculate_order_total([], discount=50.0)
            except Exception as exc:
                send_telemetry({
                    "service": "order-checkout-service",
                    "endpoint": "/api/v1/checkout/total",
                    "latency_ms": random.uniform(180, 320),
                    "cpu_percent": random.uniform(55, 75),
                    "memory_mb": 290.0,
                    "status_code": 500,
                    "error_type": type(exc).__name__,
                    "error_message": str(exc),
                    "stack_trace": traceback.format_exc(),
                    "source_file": "sample_target_app/buggy_service.py",
                    "commit_hash": "a94f21c",
                })
        elif step % 7 == 0:
            try:
                process_payment({"amount": 499.0})
            except Exception as exc:
                send_telemetry({
                    "service": "payment-gateway-api",
                    "endpoint": "/api/v1/charge",
                    "latency_ms": random.uniform(210, 410),
                    "cpu_percent": random.uniform(60, 82),
                    "memory_mb": 310.0,
                    "status_code": 500,
                    "error_type": type(exc).__name__,
                    "error_message": str(exc),
                    "stack_trace": traceback.format_exc(),
                    "source_file": "sample_target_app/buggy_service.py",
                    "commit_hash": "b18e09d",
                })
        else:
            # Healthy baseline traffic
            send_telemetry({
                "service": "payment-gateway-api",
                "endpoint": "/api/v1/charge",
                "latency_ms": round(random.uniform(32, 58), 1),
                "cpu_percent": round(random.uniform(18, 32), 1),
                "memory_mb": round(random.uniform(240, 265), 1),
                "status_code": 200,
            })
        time.sleep(2)


if __name__ == "__main__":
    run_simulation()
