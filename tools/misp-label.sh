#!/usr/bin/env bash
# Tomas sticks labels on an event or an attribute. Usage: bash tools/misp-label.sh UUID LABEL [LABEL...]
set -euo pipefail

uuid=$1; shift
for label in "$@"; do
  # The label travels in the body: in an address, the + of amber+strict would get lost
  WHO=tomas bash tools/misp.sh POST tags/attachTagToObject \
    "$(jq -nc --arg uuid "$uuid" --arg tag "$label" '{uuid: $uuid, tag: $tag}')" | jq -r '.message // .name'
done
