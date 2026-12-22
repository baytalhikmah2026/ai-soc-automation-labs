#!/usr/bin/env bash
# Gives n8n's account in TheHive a new API key and puts it into .env.
# The key is never shown on the screen. The old key stops working at once.
set -euo pipefail
umask 077    # whatever this script writes is for your eyes only

setting() { grep "^$1=" .env | cut -d= -f2-; }

URL="http://localhost:$(setting THEHIVE_PORT)/api/v1"
ACCOUNT=n8n@lindqvist.test
ANSWER=$(mktemp)
trap 'rm -f "$ANSWER"' EXIT

# 1. Maja leads the SOC, so she may hand out a new key
code=$(curl -s -o "$ANSWER" -w '%{http_code}' -X POST "$URL/user/$ACCOUNT/key/renew" \
  -u "maja@lindqvist.test:$(setting THEHIVE_MAJA_PASSWORD)")
if [ "$code" != 200 ]; then
  echo "no new key ($code): $(jq -r .message "$ANSWER")"
  exit 1
fi
key=$(tr -d '"\r\n' < "$ANSWER")

# 2. Replace the line in .env
grep -v '^THEHIVE_API_KEY=' .env > .env.new
echo "THEHIVE_API_KEY=$key" >> .env.new
mv .env.new .env
echo "new key saved in .env (${#key} characters)"

# 3. Try it out: whom does TheHive see?
bash tools/hive.sh GET user/current | jq -r '"TheHive says: hello, \(.login), \(.profile)"'
