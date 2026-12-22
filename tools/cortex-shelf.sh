#!/usr/bin/env bash
# Builds every instrument in cortex/ and switches on what cortex/enabled.json lists.
# An instrument that's already switched on gets its settings from the file again.
set -euo pipefail

for recipe in cortex/*/*/Dockerfile; do
  folder=$(dirname "$recipe")
  image=$(jq -r .dockerImage "$folder"/*.json)
  docker build -q -t "$image" "$folder" > /dev/null
  echo "built: $image"
done

# Cortex looks at its shelf again
bash tools/cortex.sh POST analyzerdefinition/scan
bash tools/cortex.sh POST responderdefinition/scan

on=$(bash tools/cortex.sh GET 'analyzer?range=all')
jq -c 'to_entries[]' cortex/enabled.json | while read -r entry; do
  name=$(jq -r .key <<< "$entry")
  body=$(jq -c '{name: .key} + .value' <<< "$entry")
  id=$(jq -r --arg name "$name" '.[] | select(.name == $name) | .id' <<< "$on")
  if [ -n "$id" ]; then
    bash tools/cortex.sh PATCH "analyzer/$id" "$body" > /dev/null
  else
    bash tools/cortex.sh POST "organization/analyzer/$name" "$body" > /dev/null
  fi
  echo "switched on: $name"
done
