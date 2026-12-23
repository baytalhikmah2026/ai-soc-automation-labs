# Port plan

Every service gets its own door number, decided once. All doors open on `127.0.0.1` only,
so nobody else on the office or home network can reach them.

| Service | Address on this computer | Profile |
|---|---|---|
| Wazuh dashboard | https://localhost:8443 | `wazuh` |
| Wazuh API | https://localhost:55000 | `wazuh` |
| n8n | http://localhost:5678 | `soar` |
| Caddy, the front door to n8n | https://n8n.localhost | `soar` |
| Mailpit (practice mailbox) | http://localhost:8025 | `soar` |
| WireMock (pretend case desk) | http://localhost:8089 | `soar` |
| Uptime Kuma (smoke detectors) | http://localhost:3001 | `ops` |
| Prometheus (meter readings) | http://localhost:9090 | `ops` |
| TheHive | http://localhost:9000 | `case` |
| Cortex | http://localhost:9001 | `enrich` |
| Lab blocklist | none, only the laboratory's own containers reach it | `enrich` |
| OPA (house rules) | none, only the lab blocklist reaches it, through the network `lq-neurons` | `enrich` |
| MISP | https://localhost:8444 | `cti` |
| Ollama (local AI) | none, only the checker reaches it, through the network `lq-ai` | `ai` |

All these doors belong to one service, the **hatch** (profile `hatch`). It hands everything on to the desk behind it.
The desks themselves stand in `lq-soc`, a room without a way out: `docker compose --profile hatch up -d` once, and
from then on the hatch comes back by itself.

## The rule

In a Compose file a port is always written with three parts:

    "127.0.0.1:8443:5601"
     who may knock : door on this computer : door inside the container

Never leave out the first part. Without it, the door is open to the whole network, even when
the Linux firewall `ufw` says otherwise.
