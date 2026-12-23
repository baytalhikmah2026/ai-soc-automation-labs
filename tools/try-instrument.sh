#!/usr/bin/env bash
# Runs one instrument by hand, without Cortex: no case, no memory, no network.
# Usage: bash tools/try-instrument.sh NAME TYPE VALUE [TLP] [PAP]
#   e.g. bash tools/try-instrument.sh FireHOLBlocklists ip 203.0.113.45
set -euo pipefail

label=$(ls cortex/analyzers/"$1"/*.json)
image=$(jq -r .dockerImage "$label")
name=$(jq -r '.name + "_" + (.version | gsub("\\."; "_"))' "$label")

jq --arg name "$name" --arg type "$2" --arg value "$3" --argjson tlp "${4:-2}" --argjson pap "${5:-2}" \
  '{dataType: $type, data: $value, tlp: $tlp, pap: $pap, config: .[$name].configuration}' cortex/enabled.json |
  docker run --rm -i --network none "$image" |
  jq '{success, labels: [.summary.taxonomies[]? | "\(.level) \(.namespace):\(.predicate)=\(.value)"], report: (.full // .errorMessage)}'
