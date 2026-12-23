#!/usr/bin/env bash
# Builds everything in cortex/ and switches on what the two lists name:
# cortex/enabled.json for instruments, cortex/enabled-responders.json for responders.
# What's already switched on gets its settings from the list again.
set -euo pipefail

# The lists are public. Where they say from-env:NAME, the value comes out of .env
BLOCKLIST_TOKEN=$(grep '^BLOCKLIST_TOKEN=' .env | cut -d= -f2-)
export BLOCKLIST_TOKEN

for recipe in cortex/*/*/Dockerfile; do
  folder=$(dirname "$recipe")
  image=$(jq -rs '.[0].dockerImage' "$folder"/*.json)
  docker build -q -t "$image" "$folder" > /dev/null
  echo "built: $image"
done

shelf() {  # analyzer or responder, and its list
  local kind=$1 list=$2 on
  bash tools/cortex.sh POST "${kind}definition/scan"    # Cortex looks at its shelf again
  on=$(bash tools/cortex.sh GET "$kind?range=all")

  jq -c 'to_entries[]' "$list" | while read -r entry; do
    name=$(jq -r .key <<< "$entry")
    body=$(jq -c '{name: .key} + .value |
      walk(if type == "string" and startswith("from-env:") then env[.[9:]] else . end)' <<< "$entry")
    id=$(jq -r --arg name "$name" '.[] | select(.name == $name) | .id' <<< "$on")
    if [ -n "$id" ]; then
      bash tools/cortex.sh PATCH "$kind/$id" @- <<< "$body" > /dev/null
    else
      bash tools/cortex.sh POST "organization/$kind/$name" @- <<< "$body" > /dev/null
    fi
    echo "switched on: $name"
  done

  # What isn't on the list any more gets switched off, for example an old version
  jq -r '.[] | "\(.id) \(.name)"' <<< "$on" | while read -r id name; do
    if ! jq -e --arg name "$name" 'has($name)' "$list" > /dev/null; then
      bash tools/cortex.sh DELETE "$kind/$id" > /dev/null
      echo "switched off: $name"
    fi
  done
}

shelf analyzer cortex/enabled.json
shelf responder cortex/enabled-responders.json
