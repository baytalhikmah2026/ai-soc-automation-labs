#!/usr/bin/env bash
# One question to TheHive, asked with n8n's key.
# Usage: bash tools/hive.sh METHOD path [JSON]     e.g. bash tools/hive.sh GET case/1
set -euo pipefail

setting() { grep "^$1=" .env | cut -d= -f2-; }

# The key goes to curl through a file, so it never shows up in the list of running programs
curl -sS --fail-with-body -X "$1" "http://localhost:$(setting THEHIVE_PORT)/api/v1/$2" \
  -H @<(printf 'Authorization: Bearer %s' "$(setting THEHIVE_API_KEY)") \
  -H 'Content-Type: application/json' ${3:+-d "$3"}
