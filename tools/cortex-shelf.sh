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

# What isn't on the list any more gets switched off, for example an old version
jq -r '.[] | "\(.id) \(.name)"' <<< "$on" | while read -r id name; do
  if ! jq -e --arg name "$name" 'has($name)' cortex/enabled.json > /dev/null; then
    bash tools/cortex.sh DELETE "analyzer/$id" > /dev/null
    echo "switched off: $name"
  fi
done
