# The smoke detectors

Uptime Kuma, http://localhost:3001, account `soc`. There's no file for its monitors, so this page is the list.
Whoever sets it up again types it in from here.

| Name | Type | What it asks | What green means |
|---|---|---|---|
| n8n | HTTP(s) | `http://n8n:5678/healthz/readiness` | ready: it has reached its database |
| front door | TCP Port | `caddy`, port 443 | alive: somebody opens |
| checker | HTTP(s) | `http://checker:8000/health` | alive |
| mailbox | HTTP(s) | `http://mailpit:8025/readyz` | ready |
| TheHive | HTTP(s) | `http://thehive:9000/api/v1/status/public` | alive (**pause** it when the desk is asleep) |
| Cortex | HTTP(s) | `http://cortex:9001/api/status` | alive (**pause** it when the desk is asleep) |
| a workflow ran | Push, every 180 seconds | nobody: `lq-heartbeat` calls every minute | working: n8n has really carried something out |

## Rooms without a detector of their own

The databases, OPA, the lab blocklist and the local AI have no door to this network, on purpose. Docker asks them
from the inside: `docker compose ps` shows `healthy`.

## What it can't notice

- If this computer is off, the detectors are off, too. In a real SOC, the watcher lives in another house.
- "A workflow ran" doesn't mean "no alert was lost". `tools/reconcile.py` counts that.

## When one turns red

1. `docker compose ps -a`: is the container there at all?
2. `docker compose logs --tail 30 <name>`: what did it say last?
3. `docker compose --profile <profile> up -d --wait`: start it again. Everything that arrived meanwhile is in the
   tray `dlq/`, or still with Wazuh's messenger.
