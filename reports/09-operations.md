# A walk through the house

What the auditor asked, and what we could show. Every answer is something that anybody can run again.

| | Question | Our proof | How to run it again |
|---|---|---|---|
| 1 | Who has which key? | 3 desks agree with the list today, MISP and Wazuh did in Lab 81; 5 gaps are written down | `uv run python tools/rights.py TheHive Cortex n8n` |
| 2 | How old are your keys? | 38 secrets, each with a keeper. One was changed, and the old one gets `401` | `uv run python tools/inventory.py` |
| 3 | Can somebody read along? | the browser talks to n8n through TLS, `/metrics` is shut from outside | `curl --cacert caddy-root.crt https://n8n.localhost/healthz` |
| 4 | Who decides whether an address gets blocked? | 6 rules with a test, and one refusal with its number | `make policy` |
| 5 | Would you notice an outage? | 7 monitors, one of them rings when it's quiet | `docs/monitors.md` |
| 6 | What happens on a bad night? | 400 alerts through the front door, see below | the scoreboard, `Module 9` |
| 7 | How long do you keep what? | 10 periods, each with a reason | `docs/retention.md` |
| 8 | And if the disk dies? | both jumps measured, see `docs/restore-drill.md` | `tools/restore-drill.sh` |

## The night in numbers

| | |
|---|---|
| Alerts sent, all through `https://n8n.localhost` | 400 |
| Accepted | 309 |
| Duplicates | 85 |
| Refused, because the form was wrong | 6 |
| Cases opened | 9 |
| Letters in the tray | 6, all refused because of their form. Stuck on the way to a case: 0 |

## The plug that was pulled

One service was switched off without telling us. We found out which one, and since when, without asking anybody.

## What isn't good yet

- Everybody still uses `admin` at Wazuh.
- The back door on 5678 is open for our own tools on this computer.
- The name of an approver is a tag. The referee checks that it's there, not who wrote it.
- The detectors stand in the same house as everything they watch.
- If the referee falls over, everybody gets a "no". That's safe, but only a person will notice it.
