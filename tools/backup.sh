#!/usr/bin/env bash
# A cold copy: the service sleeps, its volumes are packed, the service wakes up again.
# Usage: bash tools/backup.sh n8n | thehive
set -euo pipefail

WHAT=${1:?"n8n or thehive?"}
case "$WHAT" in
  n8n)     SLEEP=(n8n-runners n8n)  VOLUMES=(lq-n8n-data) ;;
  # All three shelves of the case desk belong to the same moment. Cortex uses the card index, too
  thehive) SLEEP=(thehive cortex elasticsearch cassandra)
           VOLUMES=(lq-cassandra-data lq-elasticsearch-data lq-thehive-data) ;;
  *) echo "I only know n8n and thehive"; exit 1 ;;
esac
FOLDER=backups/$WHAT-$(date +%Y%m%d-%H%M%S)
umask 077
mkdir -p "$FOLDER"

# Only what's awake now is put to sleep, and only that is woken up again
AWAKE=$(docker compose ps --services --status running | grep -Fx "$(printf '%s\n' "${SLEEP[@]}")" || true)
wake() { [ -z "$AWAKE" ] || docker compose up -d --wait $AWAKE > /dev/null 2>&1; }
trap wake EXIT
if grep -qx cassandra <<< "$AWAKE"; then
  docker compose stop thehive cortex > /dev/null 2>&1
  docker compose exec -T cassandra nodetool drain    # everything from memory onto the disk
fi
for service in "${SLEEP[@]}"; do
  if grep -qx "$service" <<< "$AWAKE"; then docker compose stop "$service" > /dev/null 2>&1; fi
done

for volume in "${VOLUMES[@]}"; do
  docker run --rm --network none -v "$volume:/data:ro" -v "$PWD/$FOLDER:/backup" ubuntu:24.04 \
    bash -c "tar czf /backup/$volume.tgz --numeric-owner -C /data . && chown $(id -u):$(id -g) /backup/$volume.tgz"
done
date -u +%FT%TZ > "$FOLDER/taken-at"
(cd "$FOLDER" && sha256sum -- *.tgz > SHA256SUMS)
du -h "$FOLDER"/*.tgz
echo "copied: $FOLDER (without .env, on purpose)"
