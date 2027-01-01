#!/usr/bin/env bash
# MindfulAI runner: FastAPI on :8000, Next.js on :3000
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1

PY="$PWD/backend/mindfulai-env/bin/python3"
[ -d backend ] && [ -d frontend ] || { echo "Error: backend/ or frontend/ folder missing."; exit 1; }
[ -x "$PY" ] || PY="$(command -v python3)"
[ -n "$PY" ] || { echo "Error: python3 not found."; exit 1; }

export NVM_DIR="$HOME/.nvm"
if [ -s "$NVM_DIR/nvm.sh" ]; then
  . "$NVM_DIR/nvm.sh"
  nvm use 22
fi
command -v npm >/dev/null || { echo "Error: npm not found. Install Node.js."; exit 1; }

if command -v lsof >/dev/null; then
  for port in 3000 8000; do
    pids=$(lsof -t -iTCP:$port -sTCP:LISTEN)
    [ -n "$pids" ] && echo "Stopping process on port $port" && kill $pids
  done
  sleep 1
fi

rm -rf frontend/.next

(cd backend && exec "$PY" -m uvicorn main:app --host 0.0.0.0 --port 8000) > backend.log 2>&1 &
BACKEND_PID=$!
trap 'kill $BACKEND_PID 2>/dev/null' EXIT

sleep 2
kill -0 $BACKEND_PID 2>/dev/null || { echo "Backend failed to start:"; tail -20 backend.log; exit 1; }
echo "Backend started (logs: backend.log)"

cd frontend && npm run dev
