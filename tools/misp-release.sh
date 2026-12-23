#!/usr/bin/env bash
# Maja releases a note: from now on it's used for detection, and the group may read it.
# Usage: bash tools/misp-release.sh EVENT     (its number or its uuid)
set -euo pipefail

misp() { WHO=maja bash tools/misp.sh "$@"; }
event=$(misp GET "events/view/$1" | jq .Event)
id=$(jq -r .id <<< "$event"); uuid=$(jq -r .uuid <<< "$event")

# Four eyes: nobody releases a note of their own
author=$(jq -r '.event_creator_email // ""' <<< "$event")
if [ -z "$author" ] || [ "$author" = maja@lindqvist.test ]; then
  echo "This note is by Maja herself, or by nobody we know. Somebody else has to release it." >&2; exit 1
fi

group=$(misp GET sharing_groups/index | jq -r --arg n "$(jq -r .sharing_group.name cti/people.json)" \
  '.response[].SharingGroup | select(.name == $n) | .id')
misp POST "events/edit/$id" "{\"distribution\": \"4\", \"sharing_group_id\": \"$group\"}" > /dev/null

# Label and reach must agree, and nothing in it may be about us. Otherwise it goes back to "only us", and that's the end of it
if ! uv run python tools/labelcheck.py "$id" || ! uv run python tools/shareable.py look "$id"; then
  misp POST "events/edit/$id" '{"distribution": "0"}' > /dev/null
  echo "Not released." >&2; exit 1
fi

if jq -e '[.Tag[]?.name] | index("workflow:state=\"draft\"")' <<< "$event" > /dev/null; then
  misp POST tags/removeTagFromObject "$(jq -nc --arg u "$uuid" '{uuid: $u, tag: "workflow:state=\"draft\""}')" > /dev/null
fi
misp POST tags/attachTagToObject "$(jq -nc --arg u "$uuid" '{uuid: $u, tag: "workflow:state=\"release\""}')" > /dev/null

# Publishing comes last: every change before it would take the note down again
misp POST "events/publish/$id" '{}' > /dev/null
for _ in $(seq 15); do
  sleep 2
  if [ "$(misp GET "events/view/$id" | jq .Event.published)" = true ]; then echo "released: event $id"; exit 0; fi
done
echo "MISP hasn't published it yet. Look at: docker compose logs misp-core" >&2; exit 1
