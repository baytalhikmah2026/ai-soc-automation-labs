#!/usr/bin/env bash
# Hands out the secrets of the post room: the token for Wazuh's messenger and for n8n's door,
# and n8n's keys for TheHive and for MISP.
set -eu

setting() { grep "^$1=" .env | cut -d= -f2-; }

# 1. For the messenger: a small file, copied into the manager when it starts
mkdir -p compose/wazuh/private
setting N8N_WEBHOOK_TOKEN > compose/wazuh/private/n8n-token
chmod 644 compose/wazuh/private/n8n-token
echo "written: compose/wazuh/private/n8n-token"

# 2. For n8n: the credentials, encrypted as soon as they arrive.
#    The keys for TheHive and MISP may each be sent to one machine only.
TOKEN="Bearer $(setting N8N_WEBHOOK_TOKEN)" KEY="Bearer $(setting THEHIVE_API_KEY)" \
MISP_KEY=$(setting MISP_N8N_KEY) REVIEW=$(setting AI_REVIEW_PASSWORD) jq -n '[
  {id: "lqWebhookToken01", name: "Wazuh messenger", type: "httpHeaderAuth",
   data: {name: "Authorization", value: env.TOKEN}},
  {id: "lqMailpit0000001", name: "Practice mailbox", type: "smtp",
   data: {host: "mailpit", port: 1025, secure: false, disableStartTls: true, user: "", password: ""}},
  {id: "lqTheHiveKey0001", name: "TheHive key", type: "httpHeaderAuth",
   data: {name: "Authorization", value: env.KEY,
          allowedHttpRequestDomains: "domains", allowedDomains: "thehive"}},
  {id: "lqMispKey0000001", name: "MISP key (read only)", type: "httpHeaderAuth",
   data: {name: "Authorization", value: env.MISP_KEY,
          allowedHttpRequestDomains: "domains", allowedDomains: "misp"}},
  {id: "lqAiReview000001", name: "AI reviewers", type: "httpBasicAuth",
   data: {user: "review", password: env.REVIEW}}
]' | docker compose exec -T n8n sh -c '
  umask 077
  cat > /tmp/secrets.json
  n8n import:credentials --input=/tmp/secrets.json > /dev/null
  rm /tmp/secrets.json'
echo "imported into n8n: Wazuh messenger, Practice mailbox, TheHive key, MISP key, AI reviewers"
