# Lindqvist SOC platform

The security operations centre (SOC) platform of Lindqvist Pension Fund, a fictional
pension fund with about 60,000 members.

Today four people copy alerts into tickets by hand. This project turns that into a
pipeline: an alert comes in, gets checked, becomes a case, and is closed with evidence.

## How the pieces fit

    endpoint --> Wazuh --> n8n --> TheHive <--> Cortex
    (watched)   (detects)  (routes)  (cases)     (looks things up)
                             |         |
                             |         +--> MISP  (shares threat intelligence)
                             +--> local AI (drafts notes, never decides)

## Folders

| Folder | What lives there |
|---|---|
| `ai/` | The AI's policy, prompts, samples and exam |
| `compose/` | How each service starts |
| `cortex/` | The instruments that look things up, and the ones that act |
| `cti/` | What we share with partners, and with whom |
| `data/` | Made-up alerts to practise with |
| `detections/` | The rules that notice something |
| `dlq/` | Alerts that got stuck (dead letters) |
| `docs/` | Decisions, runbooks and policies |
| `endpoint/` | The computer that is being watched |
| `evidence/` | Fingerprints of our reports |
| `offline/` | What we need without the internet: the list. The archives stay on this computer |
| `playbooks/` | What we do when something happens, step by step |
| `policies/` | Who may do what, and what nobody may do alone |
| `reports/` | Incident reports and the scoreboard |
| `schemas/` | The forms our data must fit |
| `tests/` | What has to stay true |
| `thehive/` | The forms and templates of our cases |
| `tools/` | Small helper programs |
| `workflows/` | The paths an alert takes through n8n |

## Your first hour here

1. You need Docker, Git, `make` and `uv`. `bash tools/check-toolkit.sh` tells you what is missing.
2. `cp .env.example .env`, then fill in the passwords. They never go into Git. Certificates and accounts are made once
   per computer, with the set-up tools in `tools/` and `compose/`.
3. `make` shows the buttons of this project, and `make check` has to end without a single red line.
4. Start only the part you need:

   | You want to work on | Start |
   |---|---|
   | anything in the browser | `docker compose --profile hatch up -d` |
   | detections | `docker compose --profile wazuh up -d --wait` |
   | workflows | `docker compose --profile soar up -d --wait` |
   | cases | `docker compose --profile soar --profile case up -d --wait` |

5. Every change begins on a branch of its own. `make owners` tells you who should look at it.

## Rules of engagement

1. Everything runs on our own computer, in containers we own.
2. Every attack is simulated or harmless.
3. No tool is ever pointed at a real address or at someone else's system.
4. All people, members, companies and addresses are made up.
5. A human approves every response. Automation prepares, people decide.

## What this house can do, and what it can't

It can:

- turn an alert into a case with evidence, without losing one on the way ([a night with four shifts](reports/10-full-simulation.md))
- notice a break-in that nobody had prepared it for ([the last night](reports/11-last-night.md))
- block an address in the lab, but only when a second person says yes
- come back after a crash, from its own backups ([restore drill](docs/restore-drill.md))
- keep to itself: no desk has a way out ([data flows](docs/data-flows.md))

It can't:

- decide whether something is an attack. That's what people are for
- see what never lands in a log
- stay awake when the computer is off

The weak spots we know about, each with a name and a date: [the page for the review board](docs/review-board.md).

Would you like a night of your own? `uv run python tools/alertgen.py night --surprise 7 --out data/my-night`
