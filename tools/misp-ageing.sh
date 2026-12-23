#!/usr/bin/env bash
# Gives MISP our ageing model from cti/ageing.json. You can run it again at any time.
set -euo pipefail

misp() { WHO=maja bash tools/misp.sh "$@"; }
PLAN=cti/ageing.json
name=$(jq -r .name "$PLAN")

model_id() { misp GET decayingModel/index | jq -r --arg n "$name" '.[].DecayingModel | select(.name == $n) | .id'; }

if [ -z "$(model_id)" ]; then
  misp POST decayingModel/add "$(jq -c '{name, description, formula: "Polynomial", all_orgs: 1,
    parameters: {lifetime, decay_speed, threshold, default_base_score, base_score_config: {(.confidence): 1}}}' "$PLAN")" > /dev/null
  echo "$name: created"
else
  echo "$name: already there"
fi
id=$(model_id)

# Which kinds of evidence may grow old? MISP wants this list as text inside the JSON
misp POST "decayingModelMapping/linkAttributeTypeToModel/$id" \
  "$(jq -c '{DecayingModelMapping: {attributetypes: (.types | tojson)}}' "$PLAN")" > /dev/null
misp POST "decayingModel/enable/$id" '{}' | jq -r .message
