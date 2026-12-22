#!/usr/bin/env bash
# One question to the laboratory, asked as Maja, who looks after the instruments.
# Usage: bash tools/cortex.sh METHOD path [JSON]     e.g. bash tools/cortex.sh GET analyzer
set -euo pipefail

setting() { grep "^$1=" .env | cut -d= -f2-; }

curl -sS --fail-with-body -X "$1" "http://localhost:$(setting CORTEX_PORT)/api/$2" \
  -H @<(printf 'Authorization: Bearer %s' "$(setting CORTEX_MAJA_KEY)") \
  ${3:+-H 'Content-Type: application/json' -d "$3"}
