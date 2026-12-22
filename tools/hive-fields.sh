#!/usr/bin/env bash
# Creates the custom fields from thehive/custom-fields.json in TheHive.
# A field that already exists gets its texts and rules from the file again.
set -euo pipefail

setting() { grep "^$1=" .env | cut -d= -f2-; }

FILE=thehive/custom-fields.json
URL="http://localhost:$(setting THEHIVE_PORT)/api/v1/customField"
ANSWER=$(mktemp)
trap 'rm -f "$ANSWER"' EXIT

# One request as the platform admin: METHOD address [JSON]. Prints the status code.
admin() {
  curl -s -o "$ANSWER" -w '%{http_code}' -X "$1" "$2" \
    -u "admin@thehive.local:$(setting THEHIVE_ADMIN_PASSWORD)" \
    -H 'X-Organisation: admin' -H 'Content-Type: application/json' ${3:+-d "$3"}
}

admin GET "$URL" > /dev/null
known=$(jq -r '.[].name' "$ANSWER")

jq -c '.[]' "$FILE" | while read -r field; do
  name=$(jq -r .name <<< "$field")
  if grep -qx "$name" <<< "$known"; then
    # The name and the type of a field are fixed for good
    code=$(admin PATCH "$URL/$name" "$(jq -c 'del(.name, .type)' <<< "$field")"); word=updated
  else
    code=$(admin POST "$URL" "$field"); word=created
  fi
  case "$code" in
    201|204) echo "$name: $word" ;;
    *)       echo "$name: refused ($code) $(jq -r .message "$ANSWER")"; exit 1 ;;
  esac
done
