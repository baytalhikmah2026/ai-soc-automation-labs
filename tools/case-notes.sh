#!/usr/bin/env bash
# Prints the notes in a case. Usage: bash tools/case-notes.sh NUMBER     (the four digits from knock.sh)
set -euo pipefail

bash tools/hive.sh POST query "$(jq -nc --arg tag "lq:LQ-20261118-$1" '{query: [
  {_name: "listCase"}, {_name: "filter", _field: "tags", _value: $tag}, {_name: "comments"}]}')" \
  | jq -r 'if length == 0 then "no notes yet" else .[].message end'
