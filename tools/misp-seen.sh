#!/usr/bin/env bash
# "I've seen it again!" Starts the clock anew. Usage: bash tools/misp-seen.sh VALUE SOURCE
set -euo pipefail

WHO=tomas bash tools/misp.sh POST sightings/add \
  "$(jq -nc --arg value "$1" --arg source "$2" '{values: [$value], source: $source, type: "0"}')" > /dev/null
echo "seen again: $1 (source: $2)"
