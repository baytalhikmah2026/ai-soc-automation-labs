# Module 9 Cheat Sheet: Security Hardening, Governance, Reliability, and Observability

[![The hall of a house. At the back, from left to right: a front door with a porter in a cap, a key cabinet with labelled hooks, a wall with seven smoke detectors, the lowest one with a red telephone below it, and an electricity meter. In front: a referee with a whistle behind a desk with a rule book, a shelf with archive boxes that carry a number of days, and an open parachute above a crate with a stopwatch.](maps/module-09.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-09.html)

Your SOC has moved into a proper house. 🏠 Every key hangs on its own hook, a porter opens the front door, and a referee has the last word before anything gets blocked. Smoke detectors listen at night, the meter in the cellar counts, the archive knows what may go, and the parachute has really been opened. An auditor could ring the bell tomorrow. You'd put the kettle on. [Open the interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-09.html).

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The porter at the front door | Caddy | People reach n8n through `https://n8n.localhost`. He ends the TLS connection, renews his certificate by himself, and keeps `/metrics` in the house. | Labs 83, 84 |
| 2 | The key cabinet | The keys | One list says who has which key at five desks. A second page knows all 38 secrets: what each opens, who looks after it, and when it's due. Never a value. | Labs 81, 82 |
| 3 | The smoke detectors | Uptime Kuma | Six of them ask, once a minute. The seventh waits for a call from n8n, and rings when it's quiet for three minutes. | Lab 86 |
| 4 | The electricity meter | Prometheus | Reads n8n's counters every 15 seconds. Good for trends, wrong for exact numbers. Always ask how much a counter has grown. | Lab 87 |
| 5 | The referee with the rule book | OPA | Says yes or no to every block. Six things have to be true. No answer counts as a no, and each decision gets a number. | Lab 85 |
| 6 | The archive boxes | Retention | Ten kinds of records, each with a period and a reason. Finished reports get a fingerprint that notices one changed word. | Lab 88 |
| 7 | The parachute | Backup and restore | A cold copy, unpacked in a house without doors, one good question, and a stopwatch. A copy without its key is worthless. | Lab 89 |

## ⌨️ Commands you used

Always from `~/lindqvist-soc`.

| Command | What it does |
|---|---|
| `docker compose --profile soar --profile ops up -d --wait` | Wakes n8n, the porter, the detectors and the meter |
| `make rights` | Compares the list of keys with every desk that's awake |
| `uv run python tools/inventory.py` | Which secrets are due? |
| `bash tools/thehive-key.sh` | Makes a new key for n8n at TheHive. The old one is dead at once |
| `bash tools/n8n-secrets.sh` | Hands n8n its keys. Always after the line above |
| `uv run tools/replay_dlq.py --send` | Sends letters from the tray once more |
| `make policy` | Checks the house rules and their six tests |
| `uv run python tools/evidence_index.py` | Has anybody changed a report? |
| `bash tools/backup.sh n8n` | A cold copy. n8n sleeps for a moment. The same with `thehive` |
| `bash tools/restore-drill.sh backups/NAME` | Tries a copy out in the house without doors |
| `bash tools/restore-drill.sh clean` | Deletes the practice house and its volumes, nothing else |

## 🔑 Key words

| Word | Meaning |
|---|---|
| RBAC | rights belong to a role, and people get the role |
| Rotation | changing a secret regularly, and proving that the old one is dead |
| TLS | the lock on the line: nobody can read along, and you know who's answering |
| Reverse proxy | the porter: takes every visitor and passes them on to the right room |
| Policy as code | house rules that a program can check, with tests |
| Fail closed | when in doubt, the answer is no |
| Dead-man's switch | an alarm that rings when a sign of life stays away |
| Retention | how long something is kept, and why |
| RPO, RTO | how much we may lose, and how long until it's running again |

## 🩺 Common errors and their fixes

| You see | Why | Fix |
|---|---|---|
| alerts in the tray say `the case desk answered 401` | n8n still has the old key | `bash tools/n8n-secrets.sh`, then `uv run tools/replay_dlq.py --send` (Lab 82) |
| every block is refused with `the house rules don't answer` | OPA is asleep | `docker compose --profile enrich up -d --wait` (Lab 85) |
| Uptime Kuma says `getaddrinfo ENOTFOUND` | the service is asleep, or the name is wrong | Start the service, or pause its monitor (Lab 86) |
| `a workflow ran` stays red | `lq-heartbeat` isn't published, or the number is wrong | `uv run python tools/workflows.py restore lq-heartbeat` (Lab 86) |
| a red test says a report isn't unchanged | somebody has edited a finished report | Look at `git diff reports/` first. If it was on purpose, use `tools/evidence_index.py add` (Lab 88) |

## 💼 Interview questions

1. **"How do you rotate a key while the system is running?"** "I write down who uses it, change it, hand it out, and send whatever got stuck in between once more. Then comes the step that many people forget: I try the old key, and I want to see a 401. Without that, I only know that there's a new one." (Lab 82)
2. **"Your monitoring is all green. What could still be broken?"** "Everything that nobody asks about. A service can be healthy and do nothing. That's why one of my monitors waits for a sign of life from a real workflow. If it's quiet for three minutes, it rings." (Lab 86)
3. **"Do you have backups?"** "I'd rather tell you about the last restore. We unpack the copy in an isolated place, count the workflows, check that it can read its secrets, and stop the clock. And the encryption key lives somewhere else, because a copy without it is worthless." (Lab 89)

## 🔑 What you built, lab by lab

| Lab | What you added |
|---|---|
| 81 | One list of keys for five desks |
| 82 | All secrets on one page, and one of them changed |
| 83 | The plan for one front door |
| 84 | The porter opens, with TLS |
| 85 | House rules in Rego, with six tests |
| 86 | Detectors, and one that rings when it's quiet |
| 87 | A meter, and five good questions |
| 88 | Ten periods with reasons, and fingerprints |
| 89 | Two restore drills with a stopwatch |
| 90 | Milestone: eight questions, eight answers |

## 📁 Your project folder

| Folder | What is in it |
|---|---|
| `policies/` | people, house rules, retention |
| `docs/rbac-matrix.md` | who has which key |
| `docs/secrets-inventory.md` | 38 secrets, and not one value |
| `docs/front-door.md` | who comes in where |
| `docs/monitors.md` | the list of detectors |
| `docs/restore-drill.md` | measured times |
| `evidence/index.json` | fingerprints of the reports |
| `compose/restore.yaml` | the house without doors |

Fell behind, or something got tangled? No stress: [snapshot lab-90 on GitHub](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-90).

## 👉 Next: Module 10, Sovereign Deployment, Decentralized Research, Review Board & Capstone

The house stands. But whom does it depend on? Module 10 is about licences, borders and independence, and it ends with your biggest night.
