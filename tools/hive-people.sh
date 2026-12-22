#!/usr/bin/env bash
# Gives everybody in the SOC an account in TheHive, with the profile from docs/roles.md.
# An account that already exists only gets its password from .env again.
set -euo pipefail

setting() { grep "^$1=" .env | cut -d= -f2-; }

URL="http://localhost:$(setting THEHIVE_PORT)/api/v1"
ANSWER=$(mktemp)
trap 'rm -f "$ANSWER"' EXIT

# One request as the platform admin: METHOD path [JSON]. Prints the status code.
admin() {
  curl -s -o "$ANSWER" -w '%{http_code}' -X "$1" "$URL/$2" \
    -u "admin@thehive.local:$(setting THEHIVE_ADMIN_PASSWORD)" \
    -H 'X-Organisation: admin' -H 'Content-Type: application/json' \
    ${3:+-d "$3"}
}

person() {  # login, name, profile, type
  local body
  body=$(jq -nc --arg login "$1@lindqvist.test" --arg name "$2" --arg profile "$3" --arg type "$4" \
    '{login: $login, name: $name, profile: $profile, type: $type, organisation: "lindqvist"}')
  case "$(admin GET "user/$1@lindqvist.test")" in
    200) echo "$1: already there as $(jq -r .profile "$ANSWER")" ;;
    *)   if [ "$(admin POST user "$body")" = 201 ]; then
           echo "$1: created as $3"
         else
           echo "$1: $(jq -r .message "$ANSWER")"
           return 1
         fi ;;
  esac
}

password() {  # login, name of the line in .env
  local code
  code=$(admin POST "user/$1@lindqvist.test/password/set" "$(jq -nc --arg p "$(setting "$2")" '{password: $p}')")
  if [ "$code" = 204 ]; then echo "$1: password set"; else echo "$1: password not set ($code)"; return 1; fi
}

person tomas "Tomas Berg"   analyst   Normal
person priya "Priya Nair"   read-only Normal
person elin  "Elin Strand"  read-only Normal
person n8n   "n8n post room" analyst  Service

password maja  THEHIVE_MAJA_PASSWORD
password tomas THEHIVE_TOMAS_PASSWORD
password priya THEHIVE_PRIYA_PASSWORD
password elin  THEHIVE_ELIN_PASSWORD
