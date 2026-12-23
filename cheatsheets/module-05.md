# Module 5 Cheat Sheet: Cortex Enrichment and Safe Response Design

[![A tiled laboratory. On the left a counter with the sign CORTEX, a person in a white coat and a rack of coloured tubes, and in front of it two lamps, TLP and PAP, with a barrier. In the middle a board with three portraits and a magnifying glass, a machine with the two dials SCORE and SURE, and an analyst with an open file, finding on one side and decision on the other, next to a green tag that says Maja, yes. On the right a drill plan with coloured dots, a fire extinguisher, and a keeper with an audit book in front of a cabinet called LAB LIST.](maps/module-05.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-05.html)

Next door to the case desk, a small laboratory has moved in. 🔬 It examines addresses, files and names without asking anybody outside, and it says so when it doesn't know something. The finding goes into the case, and a person decides. If something has to be done, a second person says yes first. That's how a red label becomes a careful step, and never a hasty one. [Open the interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-05.html).

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The laboratory counter | Cortex | Takes samples, starts one small container per examination and hands back a report. Its instruments have no way out to the internet. | Labs 41, 42 |
| 2 | The two lamps at the gate | TLP and PAP | TLP: who may see the sample? PAP: what may be done with it? Above the instrument's limit, the gate stays shut. | Lab 42 |
| 3 | The board and the magnifying glass | Ready-made instruments | `FireHOLBlocklists` looks for an address on a list. `ValidateObservable` finds names that only pretend to be real. | Labs 43, 44 |
| 4 | The machine with two dials | LqReputation | Your own instrument. One dial says how bad, the other how sure. If it knows nothing, it says `unknown`, and never `0`. | Labs 45, 46 |
| 5 | The open file on the desk | Finding and decision | `evidence.py` writes the finding into the case. The decision has a name, reasons, and something that speaks against it. | Lab 47 |
| 6 | The plan on the wall | Fire drill plan | Six rules and ten drills, written before the first line of the responder. Four eyes, one address, 24 hours, and a way back. | Lab 48 |
| 7 | The keeper and the cabinet | Lab blocklist | Only the service writes the list. Every request lands in the audit, even the refused ones. No firewall reads the list. | Lab 49 |

## ⌨️ Commands you used

Always from `~/lindqvist-soc`.

| Command | What it does |
|---|---|
| `docker compose --profile case --profile enrich up -d --wait` | Opens the case desk and the laboratory |
| `bash tools/cortex-people.sh` | Sets up the accounts in Cortex and TheHive's key |
| `bash tools/cortex-shelf.sh` | Builds all instruments and puts them on the shelf; run it after every change |
| `bash tools/try-instrument.sh LqReputation ip 203.0.113.45` | Tries out an instrument on the bench, without Cortex and without its memory |
| `bash tools/check-instruments.sh` | Asks every instrument a question whose answer you know |
| `uv run tools/evidence.py 40` | Has the addresses of a case examined and writes the finding into it; put in your own case number |
| `cat cortex/blocklist/lab-blocklist.txt` | Shows who's on the lab blocklist, and until when |
| `uv run tools/labreport.py "Module 5" --out reports/05-enrichment-and-response.md` | Writes the page about findings, approvals and actions |

## 🔑 Key words

| Word | Meaning |
|---|---|
| Analyzer, responder | One examines and writes a report; the other one does something |
| Job | One run of an analyzer or a responder |
| Score, confidence | How bad is it? / How sure are we? |
| `null` | There's no value here. Not the same as 0 |
| Punycode | How computers write names with special letters: `xn--…` |
| Finding, decision | What an instrument found / what a person makes of it |
| Four eyes | One person asks, another one approves |
| Idempotent | Pressing twice does no harm |
| Audit | A diary that only ever gets longer |

## 🩺 Common errors and their fixes

| You see | Why | Fix |
|---|---|---|
| Connection refused: localhost/…:9001 | That's the address for your browser, not for TheHive | Enter `http://cortex:9001` (Lab 42) |
| The case still shows the old answer | The list lives in the image, and Cortex remembers answers for ten minutes | `bash tools/cortex-shelf.sh`, then ask on the bench first (Lab 43) |
| A new instrument is missing in TheHive | TheHive only asks its neighbour once a minute | Wait a minute, then reload the page (Lab 45) |
| Every fingerprint is different | A Windows editor has changed the line endings | `git restore endpoint/payouts` (Lab 44) |
| Refused: wrong token. | Service and responder have different tokens | Start `blocklist` again with `up -d --wait`, then `bash tools/cortex-shelf.sh` (Lab 49) |

## 💼 Interview questions

1. **"Why does your instrument have two numbers instead of one?"** "Because “how bad” and “how sure” are two questions. If it doesn't know an address, the score is empty and not zero, so nobody takes a stranger for a friend." (Lab 46)
2. **"Would you let a red label block an address automatically?"** "No. A label is one fact. I want a second one that doesn't depend on it, a decision with reasons, and a yes from somebody else. In my test night: one approval, zero unapproved actions." (Labs 47, 50)
3. **"What can't your approval step do?"** "The approval is a tag, and everybody who works on the case could set it. So it protects against mistakes, not against a dishonest colleague. That's written in the plan, and a real gate comes later." (Lab 48)

## 🔬 What you built, lab by lab

| Lab | What you added |
|---|---|
| 41 | Cortex gets a room of its own and a first instrument |
| 42 | A door between TheHive and Cortex |
| 43 | Is this address on a list? And what's that worth? |
| 44 | Fingerprints of files, and names that pretend |
| 45 | Your own instrument, from the inside out |
| 46 | Two answers: how bad, and how sure |
| 47 | The finding goes into the case, a person decides |
| 48 | A fire drill plan before the first button |
| 49 | Block and unblock, with approval and audit |
| 50 | Milestone: a whole night, and one page about it |

## 📁 Your project folder

| Folder | What is in it |
|---|---|
| `cortex/analyzers/` | FireHOLBlocklists, ValidateObservable and your LqReputation |
| `cortex/responders/` | LqEcho for practice, LqBlocklist for the drill |
| `cortex/blocklist/` | The list and the audit; not in Git |
| `tools/` | cortex-shelf.sh, check-instruments.sh, evidence.py, blocklist.py, labreport.py |
| `docs/responders/` | The fire drill plan and its ten drills |
| `reports/` | 05-enrichment-and-response.md, the scoreboard |

Fell behind, or something got tangled? No stress: [snapshot lab-50 on GitHub](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-50).

## 👉 Next: Module 6, MISP Threat Intelligence and CTI Governance

Your laboratory only knows what you've written into its book. Other pension funds know other attackers. In Module 6 you'll set up MISP, the place where such knowledge is shared, carefully and with rules. 🤝
