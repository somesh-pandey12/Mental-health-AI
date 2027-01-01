"""Run MindfulAI (backend + frontend) with a single backend worker."""
import os
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BACKEND = ROOT / "backend"
FRONTEND = ROOT / "frontend"
VENV_PYTHON = BACKEND / "mindfulai-env" / "bin" / "python3"
PYTHON = str(VENV_PYTHON) if VENV_PYTHON.exists() else sys.executable


def cleanup_ports():
    if not shutil.which("lsof"):
        return
    for port in (3000, 8000):
        result = subprocess.run(
            ["lsof", "-t", f"-iTCP:{port}", "-sTCP:LISTEN"],
            capture_output=True, text=True,
        )
        for pid in result.stdout.split():
            print(f"🧹 Stopping process {pid} on port {port}")
            try:
                os.kill(int(pid), signal.SIGTERM)
            except ProcessLookupError:
                pass
    time.sleep(1)


def start(cmd, cwd):
    # A new session lets us stop child processes too (npm starts its own)
    return subprocess.Popen(cmd, cwd=cwd, start_new_session=True)


def stop(proc):
    try:
        os.killpg(proc.pid, signal.SIGTERM)
        proc.wait(timeout=10)
    except ProcessLookupError:
        pass
    except subprocess.TimeoutExpired:
        os.killpg(proc.pid, signal.SIGKILL)


def main():
    if not BACKEND.is_dir() or not FRONTEND.is_dir():
        print("❌ backend/ or frontend/ folder missing.")
        return 1
    npm = shutil.which("npm")
    if not npm:
        print("❌ npm not found. Install Node.js (or run 'nvm use 22').")
        return 1

    cleanup_ports()
    procs = []
    try:
        procs.append(start(
            [PYTHON, "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"],
            BACKEND,
        ))
        time.sleep(2)
        procs.append(start([npm, "run", "dev", "--", "-p", "3000"], FRONTEND))
        print("\nFrontend: http://localhost:3000\nBackend:  http://localhost:8000")
        print("Press Ctrl+C to stop.\n")
        while all(p.poll() is None for p in procs):
            time.sleep(2)
        print("❌ A service stopped. Check the messages above.")
        return 1
    except KeyboardInterrupt:
        print("\n🛑 Stopping MindfulAI...")
        return 0
    finally:
        for p in procs:
            stop(p)


if __name__ == "__main__":
    sys.exit(main())
