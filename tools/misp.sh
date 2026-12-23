#!/usr/bin/env bash
# One question to MISP. Usage: bash tools/misp.sh METHOD path [JSON]
#   bash tools/misp.sh GET servers/getVersion
#   WHO=tomas bash tools/misp.sh GET users/view/me      (asks with somebody else's key)
set -euo pipefail

setting() { grep "^$1=" .env | cut -d= -f2-; }

WHO=${WHO:-admin}
NAME=$(tr '[:lower:]' '[:upper:]' <<< "$WHO")    # maja becomes MAJA, as in .env

# --cacert: we trust our own certificate, and only that one. The key travels through a file, as in hive.sh
curl -sS --fail-with-body -X "$1" "https://localhost:$(setting MISP_PORT)/$2" \
  --cacert compose/misp/private/cert.pem \
  -H @<(printf 'Authorization: %s' "$(setting "MISP_${NAME}_KEY")") \
  -H 'Accept: application/json' -H 'Content-Type: application/json' ${3:+-d "$3"}
