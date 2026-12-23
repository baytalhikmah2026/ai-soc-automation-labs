# Module 1 Cheat Sheet: Foundations, Local Environment, and Initial Success

[![A small security office at night. On the left a smoke machine makes practice alerts, next to an easel with the alert form. In the middle a clerk at the front desk has a green and a red tray. On the right a case file lies under a lamp. A key cabinet and a scoreboard hang on the wall, and a logbook lies open on a stand.](maps/module-01.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-01.html)

Ten labs ago there was an empty folder. 🌙 Now a small SOC works the night shift on your own computer: alerts come in, a patient front desk checks each form, and the good ones become a case file with evidence. The decision stays with you. [Open the interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-01.html).

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The smoke machine | alertgen.py | Invents a whole night of 400 alerts with a real break-in hidden inside. Seed 101 always gives the same night. | Lab 8 |
| 2 | The form | The contract | `schemas/alert.schema.json`: twelve fields every alert must have, always in the same place, with the time in UTC. | Lab 7 |
| 3 | The front desk | validate.py | Reads every form and hands back the bad ones with a reason. Exit code `0` means all fit. | Lab 9 |
| 4 | The case file | casestub.py | One page per case: what was seen, which runbook to follow, the original log line and its fingerprint. The decision is left empty for a person. | Lab 10 |
| 5 | The key cabinet | .env | Your real passwords, only on your computer. Git gets the list of names, `.env.example`. | Lab 5 |
| 6 | The logbook | Decision records | `docs/adr/`: why we use containers, one contract, and a human who approves every response. Pages are added, never rewritten. | Lab 6 |
| 7 | The board on the wall | Scoreboard | One row per milestone. What nobody has measured says `not measured yet`, not zero. | Lab 10 |

## ⌨️ Commands you used

Always from `~/lindqvist-soc`. Where you see a gap, such as `"..."`, fill it in yourself.

| Command | What it does |
|---|---|
| `bash tools/check-toolkit.sh` | Is everything installed, and does Docker have enough memory? |
| `bash tools/sync-env.sh` | Adds missing settings and passwords to your `.env`; never changes existing ones |
| `docker compose --profile core up -d` | Starts the toolbox container on the network `lq-soc` (`down` instead of `up -d` stops it) |
| `uv run tools/validate.py data/alert-day/alert-day-v1.jsonl` | Checks all 400 alerts: 394 valid, 6 rejected |
| `uv run tools/casestub.py data/samples/payout-test.json` | Turns one good alert into a case stub in `reports/` |
| `uv run pytest -q` | Five tests that watch over the front desk |
| `git add -A` then `git commit -m "..."` then `git tag lab-NN` | Saves a checkpoint you can always return to |
| `git restore .` then `git clean -nd` then `git clean -fd` | The panic button before saving. Line 2 only shows what line 3 deletes, so read it first |

## 🔑 Key words

| Word | Meaning |
|---|---|
| Data contract | An agreement about the shape of data; ours is a JSON Schema |
| Correlation ID | One number that follows an alert through every tool: `LQ-` date `-` counter |
| Observable | Something you can look up later: an address, a user, a file |
| Compose profile | A name that starts only a part of the platform, such as `core` |
| Seed | The starting number for a random generator: same seed, same night |
| Exit code | The number a program leaves behind: `0` is fine, anything else means look here |
| Runbook, case stub | Instructions for one kind of alert / the first page of a case file |
| ADR | One page that explains an important decision and its price |

## 🩺 Common errors and their fixes

| You see | Why | Fix |
|---|---|---|
| `no service selected` | Compose was started without a profile | Add it: `docker compose --profile core up -d` (Lab 4) |
| A variable is missing, with `run bash tools/sync-env.sh` | Your `.env` lacks a setting a newer lab added | Run the script; your old passwords stay (Lab 5) |
| The validator accepts nonsense dates and addresses | The format checker is off, and nothing says so | Keep `format_checker=CHECKER`; the tests catch it (Lab 9) |
| `No module named 'validate'` or a file is not found | You are standing in another folder | `cd ~/lindqvist-soc`, then try again (Lab 9) |

## 💼 Interview questions

1. **"How do you integrate a new log source?"** "I start with the contract: which fields must be there, in which form. Then I translate the source at the entrance, and everything behind it stays as it is." (Lab 7)
2. **"How do you test detections without real data?"** "I generate a synthetic night with a fixed seed and a hidden attack, using documentation addresses only. Because I know the truth, I can measure what was found." (Lab 8)
3. **"Tell me about a check that failed silently."** "JSON Schema formats are only remarks unless a format checker is switched on. My tests with bad samples showed it at once." (Lab 9)

## 🌙 What you built, lab by lab

| Lab | What you added |
|---|---|
| 1 | The repo, the rules of engagement and the first checkpoint |
| 2 | The tool belt: Git, jq, yq, uv, Python 3.14 and a check script |
| 3 | Docker with enough memory, and the first container |
| 4 | One Compose plan, one network, a port plan |
| 5 | Settings in `.env.example`, secrets in a private `.env` |
| 6 | Three decision records and the logbook's index |
| 7 | Alert contract 1.0 and the first alert by hand |
| 8 | A repeatable night of 400 alerts with a break-in inside |
| 9 | The front desk, three bad samples, five tests |
| 10 | Milestone: runbook, case stubs, the scoreboard |

## 📁 Your project folder

| Folder | What is in it |
|---|---|
| `compose/` | compose.yaml, the plan for all services |
| `docs/` | ports.md, adr/ (decisions), runbooks/ |
| `schemas/` | alert.schema.json, the contract |
| `tools/, tests/` | alertgen, validate, casestub, replay; the tests |
| `data/, reports/` | samples and the alert day; case stubs and scoreboard |

Fell behind, or something got tangled? No stress: [snapshot lab-10 on GitHub](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-10).

## 👉 Next: Module 2, Wazuh Telemetry and Detection Engineering

So far you invented the alerts yourself. In Module 2 a real detective moves in: Wazuh, with a dashboard, its own rules and a machine to watch over. 🔎
