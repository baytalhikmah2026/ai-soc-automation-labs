# Which secrets do we have?

Names, places and dates. **Never a value**, not even its first letters. The values are in `.env` on this computer.
`uv run python tools/inventory.py` says what's due.

## Between people and desks

| Name | What it opens | Who looks after it | Since | Change it every | How |
|---|---|---|---|---|---|
| `THEHIVE_MAJA_PASSWORD` | Maja's account in TheHive | maja | 2026-12-23 | 6 months | new line in `.env`, then `tools/hive-people.sh` |
| `THEHIVE_TOMAS_PASSWORD` | Tomas's account in TheHive | tomas | 2026-12-23 | 6 months | the same |
| `THEHIVE_PRIYA_PASSWORD` | Priya's account in TheHive | priya | 2026-12-23 | 6 months | the same |
| `THEHIVE_ELIN_PASSWORD` | Elin's account in TheHive | elin | 2026-12-23 | 6 months | the same |
| `THEHIVE_ADMIN_PASSWORD` | the caretaker of TheHive | you | 2026-12-23 | 6 months | in TheHive, then the line in `.env` |
| `CORTEX_MAJA_PASSWORD` | Maja's account in Cortex | maja | 2026-12-23 | 6 months | new line in `.env`, then `tools/cortex-people.sh` |
| `CORTEX_ADMIN_PASSWORD` | the caretaker of Cortex | you | 2026-12-23 | 6 months | in Cortex, then the line in `.env` |
| `MISP_MAJA_PASSWORD` | Maja's account at the noticeboard | maja | 2026-12-23 | 6 months | in MISP, then the line in `.env` |
| `MISP_TOMAS_PASSWORD` | Tomas's account at the noticeboard | tomas | 2026-12-23 | 6 months | the same |
| `MISP_ADMIN_PASSWORD` | the caretaker of the noticeboard | you | 2026-12-23 | 6 months | the same |
| `KUMA_PASSWORD` | the list of smoke detectors | you | 2026-12-23 | 6 months | in Uptime Kuma under Settings, then the line in `.env` |
| `WAZUH_INDEXER_PASSWORD` | the account `admin` of the detective's memory | you | 2026-12-23 | 6 months | new hash with `tools/wazuh-users.sh`, load it with `securityadmin.sh`, then restart the profile |

## Between two programs

| Name | What it opens | Who looks after it | Since | Change it every | How |
|---|---|---|---|---|---|
| `THEHIVE_API_KEY` | n8n opens and updates cases | you | 2026-12-23 | 3 months | `tools/thehive-key.sh`, then `tools/n8n-secrets.sh` |
| `MISP_N8N_KEY` | n8n reads the noticeboard | you | 2026-12-23 | 6 months | a second key in MISP, switch over, then delete the first |
| `N8N_API_KEY` | `tools/rights.py` reads the names in n8n | you | 2026-12-23 | 3 months | a new key in n8n, then the line in `.env`, then delete the old one |
| `N8N_WEBHOOK_TOKEN` | n8n's front door | you | 2026-12-23 | 6 months | new line in `.env`, then `tools/n8n-secrets.sh` for n8n and the messenger, then start the manager again |
| `N8N_RUNNERS_AUTH_TOKEN` | the workbench may take jobs from n8n | you | 2026-12-23 | 12 months | `.env`, then start `n8n` and `n8n-runners` again together |
| `CORTEX_THEHIVE_KEY` | TheHive gives orders to the laboratory | you | 2026-12-23 | 6 months | new line in `.env`, `tools/cortex-people.sh`, then in TheHive's connection to Cortex |
| `CORTEX_MAJA_KEY` | our tools for the laboratory | you | 2026-12-23 | 6 months | new line in `.env`, then `tools/cortex-people.sh` |
| `BLOCKLIST_TOKEN` | the responder may write to the lab blocklist | you | 2026-12-23 | 6 months | new line in `.env`, start the service again, then `tools/cortex-shelf.sh` |
| `MISP_ADMIN_KEY` | our tools for the noticeboard | you | 2026-12-23 | 6 months | a second key in MISP, switch over, then delete the first |
| `MISP_MAJA_KEY` | Maja's releases | maja | 2026-12-23 | 6 months | delete the old one in MISP, then `tools/misp-people.sh` makes a new one |
| `MISP_TOMAS_KEY` | Tomas's notes | tomas | 2026-12-23 | 6 months | the same |
| `MISP_NORDVIK_KEY` | Nordvik reads what we share | maja | 2026-12-23 | 12 months | the same, and Nordvik gets it on a second channel |
| `MISP_AURORA_KEY` | Aurora reads what we share | maja | 2026-12-23 | 12 months | the same |
| `WAZUH_API_PASSWORD` | the dashboard and our tools ask the detective | you | 2026-12-23 | 6 months | in the Wazuh API, then `.env`, then restart the dashboard |
| `WAZUH_DASHBOARD_PASSWORD` | the dashboard reads the memory | you | 2026-12-23 | 12 months | like `WAZUH_INDEXER_PASSWORD` |
| `WAZUH_ENROLL_PASSWORD` | a new computer may introduce itself | you | 2026-12-23 | 12 months | `tools/wazuh-users.sh`, then start the manager again. Known computers keep their own key |

## Between a program and its memory

| Name | What it opens | Who looks after it | Since | Change it every | How |
|---|---|---|---|---|---|
| `ELASTIC_PASSWORD` | TheHive's card index | you | 2026-12-23 | 12 months | the line in `.env`, then start Elasticsearch, TheHive and Cortex again |
| `CORTEX_ES_PASSWORD` | Cortex's card index | you | 2026-12-23 | 12 months | new line in `.env`, then start the profile `enrich` again: `cortex-prepare` hands it in |
| `MISP_DB_PASSWORD` | MISP's memory | you | 2026-12-23 | 12 months | in the database first, then `.env`, then start MISP again |
| `MISP_DB_ROOT_PASSWORD` | the caretaker of that memory | you | 2026-12-23 | 12 months | the same |
| `MISP_CACHE_PASSWORD` | MISP's notepad | you | 2026-12-23 | 12 months | `.env`, then start the profile again |
| `THEHIVE_SECRET` | signs the logins of TheHive | you | 2026-12-23 | 12 months | `.env`, then start TheHive again. Everybody has to sign in once more |
| `CORTEX_SECRET` | signs the logins of Cortex | you | 2026-12-23 | 12 months | the same, for Cortex |

## The ones we never change

| Name | What it opens | Who looks after it | Since | Change it every | How |
|---|---|---|---|---|---|
| `N8N_ENCRYPTION_KEY` | all secrets inside n8n | elin | 2026-12-23 | never | never: with a new one, n8n can't read its own secrets any more |
| `MISP_ENCRYPTION_KEY` | all secrets inside MISP | elin | 2026-12-23 | never | never: the same |
| `MISP_SALT` | all passwords in MISP | elin | 2026-12-23 | never | never: with a new one, no password there fits any more |

## What isn't in `.env`

| What | Where | Ends |
|---|---|---|
| the owner's password for n8n, and those of Tomas and Maja | with each of them | when the person leaves |
| the certificate of the noticeboard | `compose/misp/private/` | after two years: `tools/misp-cert.sh` makes a new one |
| the certificates of the detective | `compose/wazuh/private/certs/` | see `openssl x509 -enddate` |
| the key of each watched computer | inside `lq-endpoint` | when the computer is thrown away |

## How we change a lock

1. Write down what the key opens, and who holds a copy. That's the row above.
2. Make the new key. If the desk allows two at once, let both work for a while.
3. Hand it out. Try it.
4. **Try the old one, too. It has to fail.** Otherwise you've made a second key, not a new lock.
5. Look at what happened in between: `uv run tools/replay_dlq.py`.
6. `uv run python tools/inventory.py renewed NAME`, and commit the page with the reason.

In an emergency (somebody has seen a key), the order is the same, only today and not on Thursday.
