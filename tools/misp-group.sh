#!/usr/bin/env bash
# Maja sets up the sharing group from cti/people.json. What's already there stays.
set -euo pipefail

misp() { WHO=maja bash tools/misp.sh "$@"; }
name=$(jq -r .sharing_group.name cti/people.json)

group_id() { misp GET sharing_groups/index | jq -r --arg n "$name" '.response[].SharingGroup | select(.name == $n) | .id'; }

if [ -z "$(group_id)" ]; then
  misp POST sharing_groups/add "$(jq -c '.sharing_group | {name, releasability, active: true}' cti/people.json)" > /dev/null
  echo "$name: created"
else
  echo "$name: already there"
fi
id=$(group_id)

# extend: false means a member can't bring friends along
jq -r '.sharing_group.members[]' cti/people.json | while read -r member; do
  org=$(misp GET organisations/index/scope:all | jq -r --arg n "$member" '.[].Organisation | select(.name == $n) | .id')
  if misp GET "sharing_groups/view/$id" | jq -e --arg o "$org" 'any(.SharingGroupOrg[]; .org_id == $o)' > /dev/null; then
    echo "$member: already a member"
  else
    misp POST "sharing_groups/addOrg/$id/$org" '{"extend": false}' > /dev/null
    echo "$member: joined"
  fi
done

misp GET "sharing_groups/view/$id" | jq '{id: .SharingGroup.id, name: .SharingGroup.name,
  members: [.SharingGroupOrg[] | {name: .Organisation.name, may_extend: .extend}]}'
