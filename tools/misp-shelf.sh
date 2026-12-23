#!/usr/bin/env bash
# Puts the label sets from cti/labels.json on the shelf, so that everybody can use them.
# The caretaker does this once. You can run it again at any time.
set -euo pipefail

misp() { bash tools/misp.sh "$@"; }

jq -r '.taxonomies[]' cti/labels.json | while read -r name; do
  id=$(misp GET taxonomies/index | jq -r --arg n "$name" '.[].Taxonomy | select(.namespace == $n) | .id')
  misp POST "taxonomies/enable/$id" '{}' > /dev/null
  misp POST "taxonomies/addTag/$id" '{}' > /dev/null    # makes the labels, with the numbers behind them
  echo "$name: ready"
done
