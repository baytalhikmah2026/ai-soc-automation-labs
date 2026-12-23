#!/usr/bin/env bash
# Hands one alert from the alert day to the delivery, with a number of your choice.
# Usage: bash tools/knock.sh NUMBER [RULE] [ADDRESS]
#   e.g. bash tools/knock.sh 0901 member-login-failed 198.51.100.77
set -euo pipefail

number=${1:?a number with four digits, please, for example 0901}
rule=${2:-payout-login-failed}
address=${3:-}

jq -c --arg rule "$rule" 'select(.rule.id == $rule)' data/alert-day/alert-day-v1.jsonl | sed -n 1p |
  jq --arg id "LQ-20261118-$number" --arg address "$address" '.severity = "high" | .correlation_id = $id
    | if $address == "" then . else (.observables[] | select(.type == "ip") | .value) = $address end' |
  curl -s -w '  %{http_code}\n' -X POST http://localhost:5678/webhook/replay \
    -H @<(printf 'Authorization: Bearer %s' "$(cat compose/wazuh/private/n8n-token)") \
    -H 'Content-Type: application/json' -d @-
