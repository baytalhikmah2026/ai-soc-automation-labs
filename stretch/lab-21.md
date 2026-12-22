# Lab 21 Stretch Challenge: solution

Goal: prove that the backup works, with a second n8n that exists only for a few minutes.

First a new volume, filled from the backup file:

```bash
docker volume create lq-n8n-practice
docker run --rm -v lq-n8n-practice:/data -v "$PWD/backups:/backup:ro" ubuntu:24.04 \
  tar xzf /backup/n8n-lab-21.tgz -C /data
```

`x` means "extract", where the backup used `c` for "create". Then the copy, with the second half, the key:

```bash
KEY=$(grep '^N8N_ENCRYPTION_KEY=' .env | cut -d= -f2-)
docker run -d --name lq-n8n-practice -e N8N_ENCRYPTION_KEY="$KEY" \
  -v lq-n8n-practice:/home/node/.n8n -p 127.0.0.1:5670:5678 docker.n8n.io/n8nio/n8n:3.6.8
```

Give it a minute, then ask:

```bash
curl -s http://localhost:5670/rest/settings | jq '.data.userManagement.showSetupOnFirstLoad'
```

```text
false
```

It knows its owner, so the backup is good. Clean up. Read the names before you press Enter: they end in
`-practice`, not in `-data`.

```bash
docker rm -f lq-n8n-practice
docker volume rm lq-n8n-practice
```
