#!/usr/bin/env bash
# Tries out a copy: new volumes, a house without doors, one question, and the clock is running.
# Usage: bash tools/restore-drill.sh backups/n8n-…       (the original can stay awake)
#        bash tools/restore-drill.sh backups/thehive-…   (the original has to sleep: memory)
#        bash tools/restore-drill.sh clean               throws the practice house away
set -euo pipefail

house() { docker compose -f compose/restore.yaml --env-file .env --profile n8n --profile thehive "$@"; }
if [ "${1:-}" = clean ]; then house down -v 2>&1 | tail -1; exit; fi

FOLDER=${1:?"which copy? ls backups"}
WHAT=$(basename "$FOLDER"); WHAT=${WHAT%%-*}
if [ "$WHAT" = thehive ] && [ -n "$(docker ps -q --filter name='^lq-thehive$')" ]; then
  echo "TheHive itself is awake. Put it to sleep first: docker compose --profile case stop"; exit 1
fi
(cd "$FOLDER" && sha256sum --check --quiet SHA256SUMS)    # is it still the copy that we made?

house down -v > /dev/null 2>&1    # only the practice house: its volumes all begin with lindqvist-restore_
START=$(date +%s)
for file in "$FOLDER"/*.tgz; do
  volume=$(basename "$file" .tgz); volume=${volume#lq-}; volume=lindqvist-restore_${volume%-data}
  docker volume create --label com.docker.compose.project=lindqvist-restore \
    --label com.docker.compose.volume="${volume#*_}" "$volume" > /dev/null
  docker run --rm --network none -v "$volume:/data" -v "$PWD/$file:/copy.tgz:ro" ubuntu:24.04 \
    tar xzf /copy.tgz --numeric-owner -C /data
done
echo "unpacked after $(($(date +%s) - START)) seconds"
docker compose -f compose/restore.yaml --env-file .env --profile "$WHAT" up -d --wait 2>&1 | tail -1

case "$WHAT" in
  n8n)
    house exec -T n8n n8n export:workflow --all --output=/tmp/all.json > /dev/null
    echo "workflows in the copy: $(house exec -T n8n cat /tmp/all.json | jq '[.[] | select(.isArchived | not)] | length')"
    # Only if the key fits can n8n read its own secrets
    house exec -T n8n n8n export:credentials --all --decrypted --output=/tmp/keys.json > /dev/null
    echo "secrets it can read: $(house exec -T n8n cat /tmp/keys.json | jq length)"
    house exec -T n8n rm /tmp/keys.json ;;
  thehive)
    KEY=$(grep '^THEHIVE_API_KEY=' .env | cut -d= -f2-)
    echo "cases in the copy: $(printf 'header = "Authorization: Bearer %s"' "$KEY" |
      house exec -T thehive curl -s -K - -H 'Content-Type: application/json' http://localhost:9000/api/v1/query \
        -d '{"query":[{"_name":"listCase"},{"_name":"count"}]}')" ;;
esac
echo "taken at $(cat "$FOLDER/taken-at"), running again after $(($(date +%s) - START)) seconds"
