#!/usr/bin/env bash
# Loads every case template from thehive/templates/ into TheHive.
# A template that already exists is replaced, so the files in Git always win.
set -euo pipefail

setting() { grep "^$1=" .env | cut -d= -f2-; }

URL="http://localhost:$(setting THEHIVE_PORT)/api/v1/caseTemplate"
ANSWER=$(mktemp)
trap 'rm -f "$ANSWER"' EXIT

# One request as Maja: METHOD address [file]. Prints the status code.
maja() {
  curl -s -o "$ANSWER" -w '%{http_code}' -X "$1" "$2" \
    -u "maja@lindqvist.test:$(setting THEHIVE_MAJA_PASSWORD)" \
    -H 'Content-Type: application/json' ${3:+--data-binary "@$3"}
}

for file in thehive/templates/*.json; do
  name=$(jq -r .name "$file")
  if [ "$(maja GET "$URL/$name")" = 200 ]; then
    code=$(maja PATCH "$URL/$name" "$file"); word=updated
  else
    code=$(maja POST "$URL" "$file"); word=created
  fi
  case "$code" in
    201|204) echo "$name: $word" ;;
    *)       echo "$name: refused ($code) $(jq -r .message "$ANSWER")"; exit 1 ;;
  esac
done
