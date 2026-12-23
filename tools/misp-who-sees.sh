#!/usr/bin/env bash
# Who can read this event? Asks with everybody's own key. Usage: bash tools/misp-who-sees.sh EVENT
set -euo pipefail

for who in maja nordvik aurora; do
  if title=$(WHO=$who bash tools/misp.sh GET "events/view/$1" 2> /dev/null | jq -er .Event.info); then
    printf '%-8s sees: %s\n' "$who" "$title"
  else
    printf '%-8s sees nothing\n' "$who"
  fi
done
