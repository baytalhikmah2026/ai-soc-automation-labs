# Stretch solution, Lab 82: a change without any gap

The noticeboard allows several keys for one account at the same time. So nobody ever has to stand outside.

```bash
docker compose --profile cti --profile soar up -d --wait
n8n_id=$(bash tools/misp.sh GET admin/users/index | jq -r '.[].User | select(.email == "n8n@lindqvist.test") | .id')

# 1. Which key does n8n have today? Its number is enough
bash tools/misp.sh GET auth_keys/index | jq -r '.[] | select(.User.email == "n8n@lindqvist.test")
  | [.AuthKey.id, .AuthKey.comment, .AuthKey.expiration] | @tsv'

# 2. A second one next to it. The old one still works
key=$(bash tools/misp.sh POST "auth_keys/add/$n8n_id" '{"comment": "Lab 82", "read_only": true}' | jq -r .AuthKey.authkey_raw)
(umask 077; grep -v '^MISP_N8N_KEY=' .env > .env.new) && mv .env.new .env
echo "MISP_N8N_KEY=$key" >> .env
unset key

# 3. Hand it out, and try it
bash tools/n8n-secrets.sh
WHO=n8n bash tools/misp.sh GET users/view/me | jq -r .User.email

# 4. Only now the old one ends. Put its number from step 1 in the place of OLD
bash tools/misp.sh POST "auth_keys/revoke/OLD" '{}' | jq -r .message

# 5. The date on the page
uv run python tools/inventory.py renewed MISP_N8N_KEY
```

Between steps 2 and 4, two keys fit the same lock. That's on purpose, and it's why step 4 mustn't be forgotten: put it
into your calendar *before* you begin. A second key that nobody ends is the drawer from Lab 81 all over again.
