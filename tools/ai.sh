#!/usr/bin/env bash
# Runs one of our tools inside the checker, the only one with a key to the AI's room.
# Usage: bash tools/ai.sh local_ai.py "Your question"
set -euo pipefail
docker compose exec -T checker python "tools/${1:?which tool? For example: local_ai.py}" "${@:2}"
