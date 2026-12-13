#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."
tmp="$(mktemp -d)"
backend_pid=""
frontend_pid=""
cleanup() {
  if [[ -n "$frontend_pid" ]]; then kill "$frontend_pid" 2>/dev/null || true; fi
  if [[ -n "$backend_pid" ]]; then kill "$backend_pid" 2>/dev/null || true; fi
  rm -rf -- "$tmp"
}
trap cleanup EXIT
export RETRATOS_DATABASE_URL="sqlite:///$tmp/smoke.sqlite3"
export NEXT_TELEMETRY_DISABLED=1
export SECRET_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
api_port="${SMOKE_API_PORT:-18000}"
web_port="${SMOKE_WEB_PORT:-13000}"
export NEXT_PUBLIC_API_URL="http://127.0.0.1:$api_port"

wait_for() {
  local url="$1" file="$2" pid="$3"
  for ((i=0;i<90;i++)); do
    kill -0 "$pid" 2>/dev/null || return 1
    if curl --fail --silent --max-time 2 "$url" -o "$file"; then return 0; fi
    sleep 1
  done
  return 1
}

# Run only on an empty, disposable SQLite database. Never use retratos.db.
python -m alembic upgrade head
python -m alembic current
python -m uvicorn app.main:app --app-dir src --host 127.0.0.1 --port "$api_port" >"$tmp/backend.log" 2>&1 &
backend_pid=$!
if ! wait_for "$NEXT_PUBLIC_API_URL/openapi.json" "$tmp/openapi.json" "$backend_pid"; then
  cat "$tmp/backend.log"
  exit 1
fi
curl --fail --silent --show-error --max-time 10 "$NEXT_PUBLIC_API_URL/public/timeline" -o "$tmp/timeline.json"
python - "$tmp/timeline.json" <<'PY'
import json
import sys
from pathlib import Path
assert json.loads(Path(sys.argv[1]).read_text()) == [], "A timeline de um acervo vazio deve ser []"
PY

node "$PWD/src/frontend/node_modules/next/dist/bin/next" dev "$PWD/src/frontend" --hostname 127.0.0.1 --port "$web_port" >"$tmp/frontend.log" 2>&1 &
frontend_pid=$!
if ! wait_for "http://127.0.0.1:$web_port/" "$tmp/index.html" "$frontend_pid"; then
  cat "$tmp/frontend.log"
  exit 1
fi
grep -q "Retratos de Bonito" "$tmp/index.html"
echo "Baseline OK: migrações, FastAPI, timeline vazia e página inicial Next.js."
