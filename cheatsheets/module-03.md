# Module 3 Cheat Sheet: n8n SOAR-Style Orchestration and Alert Contracts

[![A post room. On the left a door with a letter slot and a bell. In the middle two desks: a clerk who fills in a form, and a front desk with a stamp and a list of rules. In front an open book on a stand and a tray with dead letters. On the wall a shelf with five pigeonholes and a clock. On the right a messenger with a bag, next to the door of the case desk.](maps/module-03.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-03.html)

The detective's notes don't lie in a drawer any more. 📨 A bell rings, a clerk fills in your form, a front desk checks it, a book remembers it, and a patient messenger carries it on. You sent a whole night through this post room, and you can say of each of the 400 letters where it ended up. [Open the interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-03.html).

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The door with the bell | Webhook | `lq-intake`. Wazuh's messenger rings at `/webhook/wazuh-alert`, everybody else at `/webhook/alert`. Only the right token opens. | Lab 23 |
| 2 | The clerk with the form | Normalise | Copies Wazuh's note onto the contract from Lab 7, and gives it a case number that leads back to its run. | Lab 24 |
| 3 | The front desk | lq-checker | 202 fits, 422 doesn't fit, 503 means nobody's there: then nothing gets in, and the sender comes back. | Lab 25 |
| 4 | The book | lq_seen | Same rule, machine and observables within the same hour: counted, not reported again. | Lab 27 |
| 5 | The pigeonholes | How urgent? | Critical, high and medium get a mail draft, low is only noted. The hole with the question mark catches everything else. | Lab 26 |
| 6 | The patient messenger | lq-deliver | Up to five tries with pauses of 2, 4, 8 and 16 seconds. If the note on the door says seven, he waits seven. | Lab 28 |
| 7 | The tray of dead letters | dlq/ | One file per failure, with the stage and the reason. And there's a way back. | Lab 29 |

## ⌨️ Commands you used

Always from `~/lindqvist-soc`.

| Command | What it does |
|---|---|
| `docker compose --profile soar up -d --wait` | Opens the post room: n8n, its workbench, the front desk, the mailbox and the pretend case desk |
| `docker compose --profile wazuh --profile soar up -d --wait` | The same with the detective next door |
| `uv run tools/replay_dlq.py` | What's in the tray, and why? |
| `uv run tools/replay_dlq.py --send` | Sends the letters again, after the cause is repaired |
| `docker exec -u wazuh lq-wazuh-manager /var/ossec/integrations/custom-n8n resend` | Wazuh's messenger brings everything that waited while n8n was closed |
| `uv run tools/reconcile.py --since 2026-12-22T18:00:00Z` | Cashes up: is every Wazuh alert since then in the book? Put in your own time, in UTC |
| `bash tools/desk.sh awake` | Wakes the pretend case desk; `count` shows who knocked |
| `bash tools/n8n-secrets.sh` | Hands the token to both sides again |
| `bash tools/clean-workflow.sh lq-intake` | Fetches a clean drawing out of n8n for Git |

## 🔑 Key words

| Word | Meaning |
|---|---|
| Webhook, token | An address that starts a workflow / the secret that opens it |
| Normalise | Translate once at the entrance, so everybody inside speaks one language |
| Fail closed | If the check is out of order, the gate stays shut |
| Deduplication key, window | What makes two alerts "the same", and for how long |
| Race condition | A bug that depends on who's faster; cured with a queue |
| Backoff, jitter | Longer pauses after each failure, with a bit of chance |
| Idempotent | Doing it twice does no harm |
| Dead-letter queue | The place for what couldn't be processed, with a reason and a way back |

## 🩺 Common errors and their fixes

| You see | Why | Fix |
|---|---|---|
| Alerts are in Wazuh, but nothing arrives in n8n | The post room was closed, so they wait with the messenger | `docker compose --profile soar up -d --wait`, then `resend` (Lab 23) |
| Your change in the workflow has no effect | Production uses the last published version | Press **Publish** (Lab 24) |
| 403, `Authorization data is wrong!` | The token is missing or old | `bash tools/n8n-secrets.sh`, then recreate the manager (Lab 23) |
| Every letter gets a 503 | The front desk doesn't answer | `docker compose logs checker`, and look at the URL in the box (Lab 25) |
| `STUCK` in the cash-up | n8n was restarted during a pause, and nobody wrote a dead letter | Look at the run in n8n, and send the alert again (Lab 30) |

## 💼 Interview questions

1. **"How do you make sure that no alert gets lost?"** "Three things: the sender keeps an alert until I've confirmed it, every failure lands in a dead-letter queue with a reason, and I count on both sides. I sent 400 alerts through my pipeline and could account for each one." (Lab 30)
2. **"When do you retry, and when don't you?"** "I retry temporary failures such as 429 or 503, with growing pauses, some chance, and an end. A 400 stays wrong, so I stop at once and put it aside." (Lab 28)
3. **"What's a good deduplication key?"** "One that says what the event is, not when it came: rule, machine, address, account. A source port would make every repeat look new." (Lab 27)

## 📬 What you built, lab by lab

| Lab | What you added |
|---|---|
| 21 | n8n with a volume, a key and a first backup |
| 22 | The first workflow, by hand, and into Git |
| 23 | Wazuh rings at n8n's door, with a token |
| 24 | Wazuh's note becomes your contract form |
| 25 | Every alert passes the front desk |
| 26 | Sorted by severity, with mail drafts |
| 27 | Keys, the book, and a race you caught |
| 28 | Retries with patience and manners |
| 29 | Dead letters with a reason and a way back |
| 30 | Milestone: 400 alerts and the cash-up |

## 📁 Your project folder

| Folder | What is in it |
|---|---|
| `workflows/n8n/` | the drawings; code/ holds the programs inside the boxes |
| `compose/wazuh/integrations/` | custom-n8n, Wazuh's messenger |
| `compose/checker/, wiremock/` | the front desk, and the pretend case desk with its moods |
| `tools/` | checker, replay, replay_dlq, reconcile, desk.sh |
| `dlq/` | dead letters, never in Git |
| `reports/` | 03-routing.md and the scoreboard |

Fell behind, or something got tangled? No stress: [snapshot lab-30 on GitHub](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-30).

## 👉 Next: Module 4, TheHive Case Management and Analyst Workflow

Only the desk at the end of the line is still made of cardboard. In Module 4 the real one moves in: TheHive, where your alerts become cases that people work on. 🐝
