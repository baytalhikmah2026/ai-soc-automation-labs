#!/usr/bin/env bash
# Gives the detective an empty memory: restart, wait for everybody, wait for the "I'm awake" note (rule 502).
set -eu

awake() { docker exec lq-wazuh-manager grep '"id":"502"' /var/ossec/logs/alerts/alerts.json | wc -l; }

before=$(awake)
docker compose restart wazuh.manager
docker compose --profile wazuh up -d --wait
for _ in $(seq 30); do
  if [ "$(awake)" -gt "$before" ]; then
    echo "The detective is awake and remembers nothing."
    exit 0
  fi
  sleep 2
done
echo "No sign of the detective yet. Look at: docker compose logs wazuh.manager" >&2
exit 1
