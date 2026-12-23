#!/usr/bin/env bash
# Opens the laboratory: its tables, the first admin, our organisation, and Maja with her key.
# You can run it again at any time. What's already there stays.
set -euo pipefail

setting() { grep "^$1=" .env | cut -d= -f2-; }

URL="http://localhost:$(setting CORTEX_PORT)/api"
ANSWER=$(mktemp)
SESSION=$(mktemp)
trap 'rm -f "$ANSWER" "$SESSION"' EXIT

# One request: METHOD path. The JSON comes through the pipe. Prints the status code.
# Cortex hands out a slip (XSRF token) with the login, and wants to see it with every change.
ask() {
  curl -s -o "$ANSWER" -w '%{http_code}' -X "$1" "$URL/$2" -b "$SESSION" -c "$SESSION" \
    -H "X-CORTEX-XSRF-TOKEN: $(awk '$6 == "CORTEX-XSRF-TOKEN" {print $7}' "$SESSION")" \
    -H 'Content-Type: application/json' -d @-
}

# Says what happened: name, status code
told() {
  case "$2" in
    2*)  echo "$1: done" ;;
    *)   if grep -qi "already exist\|conflict" "$ANSWER"; then echo "$1: already there"
         else echo "$1: $2 $(jq -r '.message // .type' "$ANSWER")"; return 1; fi ;;
  esac
}

told "tables" "$(echo '{}' | ask POST maintenance/migrate)"

login() {
  PASSWORD=$(setting CORTEX_ADMIN_PASSWORD) jq -n '{user: "admin", password: env.PASSWORD}' | ask POST login
}

# In an empty laboratory, the very first account needs no login. After that, only an admin may create one
if [ "$(login)" != 200 ]; then
  told "admin" "$(PASSWORD=$(setting CORTEX_ADMIN_PASSWORD) jq -n '{login: "admin", name: "Laboratory admin",
    roles: ["superadmin"], organization: "cortex", password: env.PASSWORD}' | ask POST user)"
fi
told "login as admin" "$(login)"
ask GET user/current < /dev/null > /dev/null    # picks up the slip

told "organisation lindqvist" "$(echo '{"name": "lindqvist", "description": "Lindqvist Pension Services",
  "status": "Active"}' | ask POST organization)"

person() {  # login, name, roles as a list, name of the key in .env
  told "$1" "$(jq -n --arg login "$1" --arg name "$2" --argjson roles "$3" \
    '{login: $login, name: $name, roles: $roles, organization: "lindqvist"}' | ask POST user)"
  told "key of $1" "$(KEY=$(setting "$4") jq -n '{key: env.KEY}' | ask POST "user/$1/key/set")"
}

person maja "Maja Eriksson" '["read", "analyze", "orgadmin"]' CORTEX_MAJA_KEY
told "password of maja" "$(PASSWORD=$(setting CORTEX_MAJA_PASSWORD) jq -n '{password: env.PASSWORD}' |
  ask POST user/maja/password/set)"
person thehive "TheHive, the case desk" '["read", "analyze"]' CORTEX_THEHIVE_KEY
