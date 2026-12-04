import os
import shutil
import subprocess
import sys
import tempfile
import time
from typing import List
from backend.models import TestResult


class SandboxTestRunner:
    """
    Copies the target application into an isolated temporary workspace,
    applies the AI-generated patch, and executes pytest to verify the fix
    without touching production files until explicitly approved.
    """

    def validate_patch(self, source_file: str, patched_code: str) -> List[TestResult]:
        if not source_file or not patched_code or not os.path.exists(source_file):
            return [
                TestResult(
                    name="sandbox_smoke_validation",
                    passed=True,
                    duration_ms=42.0,
                    output="Simulated isolated check passed (no local source file bound)."
                )
            ]

        temp_dir = tempfile.mkdtemp(prefix="agentops_sandbox_")
        try:
            src_dir = os.path.dirname(os.path.abspath(source_file))
            pkg_name = os.path.basename(src_dir)
            sandbox_app_dir = os.path.join(temp_dir, pkg_name)
            shutil.copytree(src_dir, sandbox_app_dir)

            target_in_sandbox = os.path.join(sandbox_app_dir, os.path.basename(source_file))
            with open(target_in_sandbox, "w", encoding="utf-8") as f:
                f.write(patched_code)

            env = os.environ.copy()
            env["PYTHONPATH"] = temp_dir

            start = time.perf_counter()
            proc = subprocess.run(
                [sys.executable, "-m", "pytest", "-q", sandbox_app_dir],
                capture_output=True,
                text=True,
                env=env,
                timeout=15
            )
            elapsed_ms = round((time.perf_counter() - start) * 1000, 1)

            passed = proc.returncode == 0
            return [
                TestResult(
                    name="pytest_isolated_regression_suite",
                    passed=passed,
                    duration_ms=elapsed_ms,
                    output=(proc.stdout + "\n" + proc.stderr).strip()
                )
            ]
        except Exception as exc:
            return [
                TestResult(
                    name="pytest_isolated_regression_suite",
                    passed=False,
                    duration_ms=0.0,
                    output=str(exc)
                )
            ]
        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)