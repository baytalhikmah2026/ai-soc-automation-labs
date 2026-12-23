#!/usr/bin/env bash
# Checks the house rules in policies/ without starting a service: tidy, readable, and right.
set -euo pipefail

opa() {
  docker run --rm --network none -v "$PWD/policies:/policies:ro" \
    -v "$PWD/docs/responders/lab-blocklist-drills.json:/drills.json:ro" openpolicyagent/opa:1.23.3 "$@"
}

opa fmt --list --fail /policies
opa check --strict /policies
opa test --fail-on-empty "$@" /policies drills:/drills.json
