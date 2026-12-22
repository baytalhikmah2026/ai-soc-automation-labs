#!/usr/bin/env bash
# Fetches one workflow out of n8n and keeps only what belongs into Git.
# Usage: bash tools/clean-workflow.sh lq-hello
set -eu

name=${1:?which workflow? For example: lq-hello}
file="workflows/n8n/$name.json"
mkdir -p workflows/n8n

docker compose exec -T n8n n8n export:workflow --all --output=/tmp/export.json > /dev/null
docker compose exec -T n8n cat /tmp/export.json \
  | jq --arg name "$name" 'map(select(.name == $name and (.isArchived | not))) | .[0] // empty
      | {id, name, nodes, connections, settings, pinData: {}}' > "$file.new"

if [ ! -s "$file.new" ]; then
  rm "$file.new"
  echo "n8n knows no workflow called $name"
  exit 1
fi
mv "$file.new" "$file"
echo "Saved $file ($(jq '.nodes | length' "$file") nodes)"
