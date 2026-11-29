#!/bin/bash
# Construit la page Pyxel et la sert pour le navigateur du Codespace.
set -euo pipefail

cd "$(dirname "$0")/.."

python scripts/build_web.py

if [[ -f /tmp/pong-http.pid ]] && kill -0 "$(cat /tmp/pong-http.pid)" 2>/dev/null; then
  kill "$(cat /tmp/pong-http.pid)" || true
  sleep 0.2
fi

nohup python -m http.server 8000 --directory dist >/tmp/pong-http.log 2>&1 &
echo $! >/tmp/pong-http.pid
