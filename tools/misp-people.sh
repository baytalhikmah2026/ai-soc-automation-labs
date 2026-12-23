#!/usr/bin/env bash
# Gives the organisations and people from cti/people.json their place at the noticeboard.
# You can run it again at any time. What's already there stays.
set -euo pipefail
umask 077    # whatever this script writes is for your eyes only

LIST=cti/people.json
misp() { bash tools/misp.sh "$@"; }
setting() { grep "^$1=" .env | cut -d= -f2- || true; }

org_id()  { misp GET organisations/index/scope:all | jq -r --arg n "$1" '.[].Organisation | select(.name == $n) | .id'; }
role_id() { misp GET roles/index | jq -r --arg n "$1" '.[].Role | select(.name == $n) | .id'; }
user_id() { misp GET admin/users/index | jq -r --arg e "$1" '.[].User | select(.email == $e) | .id'; }

# 1. The organisations
jq -c '.organisations[]' "$LIST" | while read -r org; do
  name=$(jq -r .name <<< "$org")
  if [ -n "$(org_id "$name")" ]; then echo "$name: already there"; continue; fi
  misp POST admin/organisations/add "$(jq -c '. + {local: true}' <<< "$org")" > /dev/null
  echo "$name: created"
done

# 2. The people, each with the role from the list
jq -c '.people[]' "$LIST" | while read -r person; do
  who=$(jq -r .who <<< "$person"); email=$(jq -r .email <<< "$person"); role=$(jq -r .role <<< "$person")
  NAME=$(tr '[:lower:]' '[:upper:]' <<< "$who")    # maja becomes MAJA, as in .env
  if [ -z "$(user_id "$email")" ]; then
    # Partners get a password that nobody knows: they only ever use their key
    password=$(setting "MISP_${NAME}_PASSWORD"); password=${password:-Lq1-$(openssl rand -hex 16)}
    misp POST admin/users/add "$(PASSWORD=$password jq -nc --arg email "$email" \
      --arg org "$(org_id "$(jq -r .organisation <<< "$person")")" --arg role "$(role_id "$role")" \
      '{email: $email, org_id: $org, role_id: $role, password: env.PASSWORD, change_pw: 0}')" > /dev/null
    echo "$who: created as $role"
  else
    echo "$who: already there"
  fi

  # 3. MISP hands out a first key with every account. Nobody has seen it, so it ends right here
  misp GET auth_keys/index | jq -r --arg e "$email" '.[] | select(.User.email == $e and .AuthKey.comment == ""
    and .AuthKey.expiration == "0") | .AuthKey.id' | while read -r id; do
    misp POST "auth_keys/revoke/$id" '{}' > /dev/null
    echo "$who: spare key ended"
  done

  # 4. Our own key, unless the one in .env still works
  name="MISP_${NAME}_KEY"
  if WHO=$who misp GET users/view/me > /dev/null 2>&1; then echo "$who: key works"; continue; fi
  key=$(misp POST "auth_keys/add/$(user_id "$email")" "$(jq -c \
    '{comment: "Lab 52", read_only: .read_only}' <<< "$person")" | jq -r .AuthKey.authkey_raw)
  grep -v "^$name=" .env > .env.new
  echo "$name=$key" >> .env.new
  mv .env.new .env
  echo "$who: new key saved in .env"
done
