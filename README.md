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
| `compose/` | How each service starts |
| `docs/` | Decisions, runbooks and policies |
| `schemas/` | The forms our data must fit |
| `tools/` | Small helper programs |
| `data/` | Made-up alerts to practise with |
| `reports/` | Incident reports and the scoreboard |

## Rules of engagement

1. Everything runs on our own computer, in containers we own.
2. Every attack is simulated or harmless.
3. No tool is ever pointed at a real address or at someone else's system.
4. All people, members, companies and addresses are made up.
5. A human approves every response. Automation prepares, people decide.
