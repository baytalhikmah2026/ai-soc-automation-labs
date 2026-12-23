# Module 4 Cheat Sheet: TheHive Case Management and Analyst Workflow

[![A case desk in front of a wall shaped like a honeycomb, with a file in most cells. On the left a board with five badges, a small table with printed forms and a courier who holds up a brass key. In the middle an analyst at a desk with an open case file, three labels, a yellow note and a stamp. On the right a notebook with the question Same story, and a side table with a checklist and a report.](maps/module-04.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-04.html)

The cardboard desk is gone, and a real one has moved in. 🐝 Behind it stands a honeycomb full of files: that's TheHive. Your courier looks before opening a new file, writes a label on every fact, and adds a note when an old story comes back. Out of 400 alerts came nine stories, and four of them were one break-in. That last part was you. [Open the interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-04.html).

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The honeycomb wall | TheHive | Keeps every case. Behind it work Cassandra (the store) and Elasticsearch (the search), on a network of their own. | Lab 31 |
| 2 | The badge board | Accounts | Maja `org-admin`, Tomas `analyst`, Priya and Elin `read-only`, n8n a Service account. Everybody gets the smallest profile that works. | Lab 32 |
| 3 | The printed forms | Template | `credential-attack` brings six tasks and three fields. What's mandatory must be answered before the case can close. | Labs 33, 34 |
| 4 | The courier with the key | n8n's key | One API key, only for n8n, only for the host `thehive`. A new key makes the old one useless at once. | Lab 36 |
| 5 | The file on the desk | Open case | Machine and address are `AMBER`. A member's account is `AMBER+STRICT` to see and `RED` to use: look here, send nowhere. | Labs 35, 38 |
| 6 | The notebook of stories | Case key | Rule + machine + source, without the time. The same key in an open case means: a note, not a new file. | Lab 39 |
| 7 | Checklist and report | Report | Seven questions before closing. Then `casereport.py` writes the report, and leaves protected facts out. | Lab 40 |

## ⌨️ Commands you used

Always from `~/lindqvist-soc`.

| Command | What it does |
|---|---|
| `docker compose --profile case --profile soar up -d --wait` | Opens the case desk and the post room; TheHive needs about two minutes |
| `bash tools/hive-people.sh` | Creates the organisation and the accounts, or brings them back in order |
| `bash tools/hive-fields.sh` | Loads the fields from thehive/custom-fields.json |
| `bash tools/hive-templates.sh` | Loads every form from thehive/templates/ |
| `bash tools/thehive-key.sh` then `bash tools/n8n-secrets.sh` | Makes a new key for n8n and hands it over; the old one stops working |
| `bash tools/hive.sh GET case/85` | One question to TheHive with n8n's key; put in your own case number |
| `bash tools/knock.sh 0901 member-login-failed` | Sends one practice alert with the number you choose |
| `uv run tools/casereport.py --night "Module 4"` | Lists the stories of the night and fills in the scoreboard |
| `uv run tools/casereport.py 85 --out reports/04-payout-break-in.md` | Writes the incident report of a case and its linked cases |

## 🔑 Key words

| Word | Meaning |
|---|---|
| Case, task, observable | The file, what has to be done, and a fact that can be looked up |
| Profile | What an account may do; the smallest one that works is the right one |
| TLP, PAP | Who may see a fact / what may be done with it |
| Custom field | A question your house wants answered in every case |
| Case key | Rule, machine and source: the same story, no matter when |
| DORA class | Must this incident be reported to the authority? A person decides |
| Time to case | From the arrival of an alert to its case; here about one second |
| Triage | Sorting by urgency before working on anything |

## 🩺 Common errors and their fixes

| You see | Why | Fix |
|---|---|---|
| TheHive doesn't answer after a start | Cassandra and Elasticsearch come first; two minutes are normal | `docker compose --profile case ps`, and wait for `healthy` (Lab 31) |
| 401 from `hive.sh` or in n8n | The key was replaced, and one side still has the old one | `bash tools/thehive-key.sh`, then `bash tools/n8n-secrets.sh` (Lab 36) |
| 403 although the key works | The account isn't allowed to do that. The key is fine | Look up the profile in `docs/roles.md` (Lab 36) |
| A case refuses to close | A mandatory task or field is still open | Answer it. That's what it's there for (Labs 33, 34) |
| The case's date is in January 1970 | TheHive counts in milliseconds and got seconds | Multiply by 1000 (Lab 35) |

## 💼 Interview questions

1. **"How do you keep one incident from becoming fifty tickets?"** "With a key that describes the story: rule, machine, source, no time. Repeats become notes in the open case. In my test night, 76 alerts for the case desk became nine cases." (Lab 39)
2. **"What does your automation never do?"** "It never decides. It opens the case, fills in facts and leaves the verdict and the DORA class empty. TheHive won't close the case until a person has answered." (Labs 34, 37)
3. **"How do you keep personal data out of reports?"** "Each fact gets its TLP and PAP when it's written down. The report tool prints nothing above the limit, and a test fails if somebody changes that." (Labs 38, 40)

## 🐝 What you built, lab by lab

| Lab | What you added |
|---|---|
| 31 | TheHive moves in, with its two databases |
| 32 | Five accounts, each with the smallest profile |
| 33 | A form with six tasks for guessed passwords |
| 34 | Fields that ask before a case may close |
| 35 | Your first case, completely by hand |
| 36 | A key for n8n, and how to change the lock |
| 37 | Every alert opens a case, but only once |
| 38 | Facts with labels, tasks for everybody |
| 39 | Repeats become notes, and no twins |
| 40 | Milestone: 400 alerts, nine stories, one report |

## 📁 Your project folder

| Folder | What is in it |
|---|---|
| `thehive/` | templates/ and custom-fields.json |
| `workflows/n8n/code/` | case-form, case-key, observables, judge |
| `tools/` | hive.sh, thehive-key.sh, knock.sh, casereport.py |
| `docs/` | roles.md and closing-checklist.md |
| `reports/` | case-01 by hand, 04-payout-break-in.md, the scoreboard |
| `tests/` | test_casereport.py guards the red label |

Fell behind, or something got tangled? No stress: [snapshot lab-40 on GitHub](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-40).

## 👉 Next: Module 5, Cortex Enrichment and Safe Response Design

One question you still answered from memory: is this address known for anything? In Module 5 a small laboratory moves in next door. Cortex examines addresses, files and names, and puts its findings into the case. 🔬
