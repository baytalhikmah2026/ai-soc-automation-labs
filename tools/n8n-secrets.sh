#!/usr/bin/env bash
# Hands out the secrets of the post room: the token for Wazuh's messenger and for n8n's door.
set -eu

setting() { grep "^$1=" .env | cut -d= -f2-; }

# 1. For the messenger: a small file, copied into the manager when it starts
mkdir -p compose/wazuh/private
setting N8N_WEBHOOK_TOKEN > compose/wazuh/private/n8n-token
chmod 644 compose/wazuh/private/n8n-token
echo "written: compose/wazuh/private/n8n-token"

# 2. For n8n: a credential, encrypted as soon as it arrives
jq -n --arg token "Bearer $(setting N8N_WEBHOOK_TOKEN)" '[
  {id: "lqWebhookToken01", name: "Wazuh messenger", type: "httpHeaderAuth",
   data: {name: "Authorization", value: $token}},
  {id: "lqMailpit0000001", name: "Practice mailbox", type: "smtp",
   data: {host: "mailpit", port: 1025, secure: false, disableStartTls: true, user: "", password: ""}}
]' | docker compose exec -T n8n sh -c '
  umask 077
  cat > /tmp/secrets.json
  n8n import:credentials --input=/tmp/secrets.json > /dev/null
  rm /tmp/secrets.json'
echo "imported into n8n: Wazuh messenger, Practice mailbox"
