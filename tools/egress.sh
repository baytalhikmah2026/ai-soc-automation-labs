#!/usr/bin/env bash
# Does the house keep to policies/egress.rego? Reads the plan of the house, and starts nothing.
set -euo pipefail

# --no-interpolate: the passwords stay in .env
FOUND=$(docker compose --profile '*' config --format json --no-interpolate |
  docker run --rm -i --network none -v "$PWD/policies:/policies:ro" openpolicyagent/opa:1.23.3 \
    eval --stdin-input --data /policies --format json 'data.lindqvist.egress.deny' |
  jq -r '.result[0].expressions[0].value[]')
if [ -n "$FOUND" ]; then echo "$FOUND"; exit 1; fi
echo "Every desk stands in a closed room."
