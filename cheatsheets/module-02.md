# Module 2 Cheat Sheet: Wazuh Telemetry and Detection Engineering

[![A detective's office. On the left a server called payout-01 with a red telephone on top. In the middle a detective with a hat and a magnifying glass sits at a desk with a bell. In front an open rule book and a box of quiz cards. On the right an archive cabinet. On the wall a map of attack techniques and a screen with a bar chart.](maps/module-02.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-02.html)

The detective has moved in. 🕵️ Wazuh reads what your server writes down, compares it with a rule book you helped to write, and rings the bell when it matters. You played them a whole night with a hidden break-in: they found it, and now you know their weak spots too. [Open the interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-02.html).

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The reporter's phone | payout-01 | A small Linux server with the Wazuh agent. It reads logins, admin commands and file changes, and calls the detective. | Lab 12 |
| 2 | The detective | Wazuh manager | Takes every line apart with decoders, compares it with the rules and gives it a level from 0 to 15. | Lab 11 |
| 3 | The rule book | lq_rules.xml | Our own rules, 100100 to 100199: payout files, service accounts, the portal, and rules that link several events. | Lab 16 |
| 4 | The quiz cards | logtest.py | Shows the detective one line per card and compares the answer with the expected rule. No restart needed. | Lab 17 |
| 5 | The archive | Wazuh indexer | Keeps every alert, from level 3 up, and finds it again within a second. | Lab 11 |
| 6 | The big screen | Dashboard | https://localhost:8443. Search by rule, user or address under Threat Hunting. | Lab 13 |
| 7 | The map of tricks | ATT&CK map | Every rule names the technique it looks for. A checker compares the numbers with version 20.1. | Lab 18 |

## ⌨️ Commands you used

Always from `~/lindqvist-soc`.

| Command | What it does |
|---|---|
| `docker compose --profile wazuh up -d --wait` | Starts the detective, the archive, the dashboard and payout-01, and waits until they're healthy |
| `docker exec lq-wazuh-manager /var/ossec/bin/agent_control -l` | Who reports to the detective, and is it `Active`? |
| `docker exec lq-wazuh-manager tail -n 1 /var/ossec/logs/alerts/alerts.json \| jq` | The latest alert, nicely laid out |
| `docker exec lq-wazuh-manager /var/ossec/bin/wazuh-analysisd -t` | Proofreads the rules. `ERROR` or `WARNING` means: don't restart yet |
| `uv run tools/logtest.py data/samples/logtest-lines.txt` | Runs all quiz cards; the last line should say `0 wrong` |
| `uv run tools/check_attack.py` | Compares the ATT&CK numbers in our rules with version 20.1 |
| `sigma check --fail-on-issues detections/sigma/ssh_failed_password_payout.yml` | Checks the Sigma rule, and really stops when something is wrong |
| `bash tools/fresh-start.sh` | Restarts the detective with an empty memory, before each measurement |
| `docker compose --profile wazuh down` | Closes the office for today. The alerts stay in their volumes |

## 🔑 Key words

| Word | Meaning |
|---|---|
| Agent | The reporter: a small program on each watched machine |
| Decoder | Takes a log line apart: who, from where, what |
| Rule, level | Decides what a line means / how loud it is, from 0 (silent) to 15 |
| File integrity monitoring | Remembers how files look, and reports every change |
| Frequency rule | Waits for several matching events within a certain time |
| Sigma | A common language for detection rules, for every product |
| ATT&CK | MITRE's public map of attackers' techniques, each with a number |
| False positive, tuning | An alarm for nothing / making rules more exact, not just quieter |

## 🩺 Common errors and their fixes

| You see | Why | Fix |
|---|---|---|
| The agent is `Disconnected`, or no new alerts arrive | The stack was off or has just been restarted | `docker compose --profile wazuh up -d --wait`, then give it half a minute (Lab 12) |
| The manager never becomes healthy after a change | A rule or decoder file has a mistake, often a missing closing tag | Run `logtest.py`: it names the rule and the line (Lab 16) |
| `Field 'dstuser' is static` | Basic fields have tags of their own | Write `<user>`, `<srcip>` or `<status>` instead of `<field name=...>` (Lab 19) |
| The alert arrives, but the ATT&CK part is missing | Wazuh doesn't know that technique number yet | Use a number from its version; logtest shows a warning (Lab 18) |
| Harmless servers look like attackers in a test | The night was replayed too fast | Judge linking rules only at real speed (Lab 20) |

## 💼 Interview questions

1. **"How do you know that a detection works?"** "I replay a recorded night with a known attack and count both sides: what was seen, and what rang for nothing. In my project, false positives fell from 236 to 41 while all 12 break-in lines were seen." (Lab 20)
2. **"An alert is noisy. Do you switch it off?"** "No. First I look for the cause. If an exception is needed, I make it as narrow as possible, for example this user and this folder, so a real attack still rings." (Lab 20)
3. **"Your SIEM is replaced next year. What happens to your rules?"** "The ideas are in Sigma, with sample events and a mapping table. Only the translation has to be written again." (Lab 19)

## 🔎 What you built, lab by lab

| Lab | What you added |
|---|---|
| 11 | Manager, archive and dashboard, with own certificates |
| 12 | The server payout-01 and its agent, with a password for joining |
| 13 | Nine wrong passwords, and the evidence for it |
| 14 | A watched payout file that shows what changed |
| 15 | Admin commands and the audit records |
| 16 | Our first rule: a changed payout file is level 12 |
| 17 | A decoder for the portal, and the quiz cards |
| 18 | ATT&CK numbers, with a checker |
| 19 | A Sigma rule and its translation by hand |
| 20 | Milestone: replay, tuning, the quality report |

## 📁 Your project folder

| Folder | What is in it |
|---|---|
| `compose/wazuh/` | settings and certificates of the detective |
| `endpoint/` | how payout-01 is built, and what it watches |
| `detections/` | wazuh/ (rules, decoders), sigma/, the ATT&CK list |
| `tools/` | logtest, check_attack, replay, fresh-start, quality |
| `reports/, docs/runbooks/` | evidence, 02-detection-quality.md; failed-login.md |

Fell behind, or something got tangled? No stress: [snapshot lab-20 on GitHub](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-20).

## 👉 Next: Module 3, n8n SOAR-Style Orchestration and Alert Contracts

The detective writes wonderful notes, and then they lie in a drawer. In Module 3 they get a messenger: n8n carries every alert to where it's needed. 📨
