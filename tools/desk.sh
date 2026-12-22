#!/usr/bin/env bash
# Changes the mood of the pretend case desk, or counts who knocked.
# Usage: bash tools/desk.sh awake|tired|busy|broken|strict|count
set -eu

desk=http://localhost:8089/__admin
mood=${1:?awake, tired, busy, broken, strict or count?}

if [ "$mood" = count ]; then
  curl -sf "$desk/requests" | jq -r '.requests | reverse[]
    | [.request.loggedDateString[11:19], .response.status,
       (.request.headers | with_entries(.key |= ascii_downcase) | .["idempotency-key"])] | @tsv'
  exit
fi

curl -sf -X DELETE "$desk/requests" > /dev/null
case "$mood" in
  awake) curl -sf -X POST "$desk/scenarios/reset" ;;
  *)     curl -sf -X PUT "$desk/scenarios/desk/state" -H 'Content-Type: application/json' -d "{\"state\": \"$mood\"}" ;;
esac > /dev/null
echo "The case desk is now: $mood"
