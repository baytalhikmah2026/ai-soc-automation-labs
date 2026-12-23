# Module 6 Cheat Sheet: MISP Threat Intelligence and CTI Governance

[![A small street with lawns and a hedge. On the left the Lindqvist house with a guard and a sheet called WATCHLIST, in front of it Tomas at a table with an open case. In the middle a garden gate with five lamps and the sign 5 QUESTIONS, and behind it a large noticeboard called MISP, with Maja and her stamp next to it. On the right the houses of Nordvik and Aurora with letterboxes, a panel with coloured TLP and PAP labels, and a milk carton next to a freshness scale.](maps/module-06.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-06.html)

On the street outside, there's a noticeboard now. 📌 You and the other pension funds pin up what you've seen: a strange address, a fake page, a trick. But not everything may hang there, not everybody may read everything, and old notes have to come down. So there's a gate with five questions, a label on every note, a use-by date, and Maja, who signs last. What has passed all that is watched for by a guard at your own door. [Open the interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-06.html).

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The noticeboard | MISP | Each note is an event: what happened, and which lines help others. Tomas pins it up, Maja releases it. Every change after that takes it down until she signs again. | Labs 51, 53, 59 |
| 2 | The two neighbours | Sharing group | Nordvik has signed the rules and may read. Aurora hasn't, and doesn't even notice that a note exists. The reach decides that, nothing else. | Lab 52 |
| 3 | The coloured labels | TLP and PAP | TLP: who may know it? PAP: what may they do with it? A label is a request, not a lock, so it has to fit the reach. | Lab 54 |
| 4 | The milk carton | Ageing | Every line loses points day by day. From 45 it's active, below 30 it's expired. Somebody has seen it again? Then the clock starts anew. | Lab 56 |
| 5 | The open case | The slip in the case | n8n asks the board about every address in a new case and leaves a slip: known, nothing found, or no answer. Three different things. | Lab 57 |
| 6 | The garden gate | Five gates | Kind, label, our own, a person, news. `promote.py` asks all five and proposes what's left. It can't release anything. | Lab 58 |
| 7 | The guard and the sheet | Watchlist | Wazuh looks out for what's been released and is still fresh. It raises its hand. It never blocks. | Lab 59 |

## ⌨️ Commands you used

Always from `~/lindqvist-soc`. Where you see a gap, such as `"..."`, fill it in yourself.

| Command | What it does |
|---|---|
| `docker compose --profile cti up -d --wait` | Wakes up the noticeboard; the first start takes a few minutes |
| `bash tools/misp-who-sees.sh EVENT` | Asks with everybody's own key who can read this note |
| `uv run python tools/ageing.py EVENT` | Shows how fresh each line is, and how many days it has left |
| `bash tools/misp-seen.sh 203.0.113.45 "case 53"` | Says "I've seen it again", and the clock starts anew |
| `uv run python tools/promote.py 53 --sure high --why "..." --send` | Proposes what a case has found; leave out `--send` to look first |
| `bash tools/misp-release.sh EVENT` | Maja checks and releases; publishing comes last |
| `uv run python tools/watchlist.py` | Writes the watchlists anew, from what's released and fresh |
| `docker compose --profile wazuh up -d --wait --force-recreate wazuh.manager` | Gives the detective the new lists; `restart` isn't enough |
| `uv run python tools/bulletin.py nordvik --out cti/bulletins/december.md` | Writes a letter with exactly what this partner may see |

## 🔑 Key words

| Word | Meaning |
|---|---|
| Event, attribute | A note on the board / one line on it |
| IOC | A fact that points to an attack, marked by a person |
| Distribution | The reach: only us, a group, or everybody |
| Sharing group | A list of organisations that may read |
| TLP, PAP | Who may know it / what they may do with it |
| Decay | Points that get fewer every day |
| Sighting | "I've seen it again!" |
| Candidate | A proposal that only we can see |
| CDB list | Wazuh's form of a watchlist: `key:value` |
| Defang | Make a link unclickable: `hxxps://evil[.]test` |

## 🩺 Common errors and their fixes

| You see | Why | Fix |
|---|---|---|
| MISP doesn't answer (…). Is it awake? | The noticeboard is asleep or still starting | `docker compose --profile cti up -d --wait` (Lab 53) |
| Nordvik suddenly sees nothing | Somebody has changed the note, and every change takes it down | `bash tools/misp-release.sh EVENT` (Labs 52, 60) |
| nobody has marked it as an IOC | In TheHive, the switch only counts after Save | Turn on **IOC** and click **Save** in the yellow bar (Lab 58) |
| The guard doesn't know a new entry | Lists are only copied into a new container | `up -d --wait --force-recreate wazuh.manager` (Lab 59) |
| left out: … (expired) | Nobody has seen it for too long | Seen it again? `bash tools/misp-seen.sh VALUE SOURCE` (Labs 56, 59) |

## 💼 Interview questions

1. **"How do you make sure that no customer data ends up in shared threat intelligence?"** "The first gate is about the kind of data: accounts and machine names never leave, whatever their label says. Then a contract checks the text, and a second person reads it before it goes out." (Lab 58)
2. **"Why not simply load a list with 200,000 bad addresses?"** "Because nobody stands behind them. On my watchlist there's only what somebody has released, what's still fresh, and what isn't ours. Each alarm says which note it comes from." (Lab 59)
3. **"What does threat intelligence bring you?"** "I can show it in numbers: in one night, the board already knew the answer in two of nine cases, and we've warned a partner about two attacks. Two approvals, zero unapproved actions." (Lab 60)

## 📌 What you built, lab by lab

| Lab | What you added |
|---|---|
| 51 | MISP moves in: five containers and a certificate of our own |
| 52 | Who may read what? Four roles, two neighbours, one group |
| 53 | The first note: PayoutPhish, from a file onto the board |
| 54 | TLP and PAP: the coloured corner on every note |
| 55 | Which trick is it? Techniques and the bigger story |
| 56 | A use-by date for everything we know |
| 57 | n8n asks the board, and a slip lands in the case |
| 58 | Five gates between a case and the noticeboard |
| 59 | Maja signs, and Wazuh watches |
| 60 | Milestone: a night with the board, and the first bulletin |

## 📁 Your project folder

| Folder | What is in it |
|---|---|
| `cti/` | people.json, labels.json, ageing.json, own-house.json and the notes in events/ |
| `cti/candidates/, bulletins/, watchlists/` | Amber, so not in Git |
| `tools/` | misp-*.sh, ageing.py, labelcheck.py, promote.py, watchlist.py, bulletin.py, ctireport.py |
| `docs/` | cti-labels.md, cti-decay-policy.md, cti-promotion.md |
| `detections/wazuh/` | lq_cti_rules.xml, four rules that look into the lists |
| `reports/` | 06-shared-intelligence.md, the scoreboard |

Fell behind, or something got tangled? No stress: [snapshot lab-60 on GitHub](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-60).

## 👉 Next: Module 7, AI-Assisted SOC Triage with Guardrails

Your SOC can receive, sort, examine, decide and share. In Module 7, an AI moves in as an assistant. 🤖 But first you'll write down what it may see, what it may do, and what it must never decide.
