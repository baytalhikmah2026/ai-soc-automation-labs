# Module 7 Cheat Sheet: AI-Assisted SOC Triage with Guardrails

[![An open office. In the middle a glass room with the sign NO WAY OUT, in it a small golden robot at a desk and a crossed-out telephone on the wall. On the left a framed page called OUR RULES, and in front of it a reception with a parcel and a detector arch. In the front a table with a covered copy and a black marker, a table where a robot with glasses checks a form, and Tomas with a tray for signatures and an open visitors' book. On the right a shelf with approved pages.](maps/module-07.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-07.html)

Your SOC has a trainee now, and the trainee is an AI. 🤖 It writes quickly and nicely, and sometimes it makes things up. So it works in a room without a telephone, reads only what's been covered, uses only pages that somebody has approved, and fills in a form that gets checked. And what it writes stays in a tray until a person signs. It helps. It never decides. [Open the interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-07.html).

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The signed page | Boundary policy | What the AI may do, what it may see, and what it must never decide. Once for people, once as `boundary.json` for programs, and a test keeps the two together. | Lab 61 |
| 2 | The room without a telephone | Local AI | Ollama runs the model on your own computer. Only the checker has a key to the room, and there's no way out of it. | Lab 62 |
| 3 | The detector for parcels | Injection filter | A file name can hold a message for the AI. The detector finds known tricks, and then the AI isn't even asked. It never finds all of them. | Lab 66 |
| 4 | The copy and the black marker | Redaction | Copies only the allowed fields, and covers members, accounts and addresses. The same value always gets the same name, such as `[ADDRESS_1]`. | Lab 63 |
| 5 | The shelf with stamped pages | Runbooks | A list says which page belongs to which alert. Only a page that Maja has approved, and that nobody has changed since, goes into the room. | Lab 67 |
| 6 | The examiner with glasses | Form and check | The answer has to come as a form. Then a program looks: is each quote really in the alert? No verdict, no made-up deed? Two tries, not more. | Labs 64, 65 |
| 7 | The tray and the visitors' book | Review and log | Only a clear yes from Tomas or Maja puts a draft into the case. No answer is a no. The book notes each step, but never the content. | Labs 68, 69 |

## ⌨️ Commands you used

Always from `~/lindqvist-soc`. Where you see a gap, such as `"..."`, fill it in yourself.

| Command | What it does |
|---|---|
| `docker compose --profile ai up -d --wait` | Wakes up the AI. For drafts in cases, add `--profile soar --profile case` |
| `bash tools/ai.sh local_ai.py "..."` | Asks the AI one question |
| `uv run python tools/redact.py payout-login-ok` | Shows exactly what the AI would get to read |
| `uv run python tools/screen.py --text "..."` | Does this text ring the detector? |
| `uv run python tools/runbook.py approve failed-login --by maja` | Approves a page again after a change, once Maja has read it |
| `bash tools/ai.sh triage.py payout-login-ok` | The whole way for one alert, up to the checked draft |
| `uv run python tools/ai_audit.py --cases` | Reads the visitors' book, and compares it with the notes in TheHive |
| `bash tools/ai.sh ai_eval.py run > tmp/eval.jsonl` | The exam: sixteen tasks. Have a coffee, it takes a while |
| `uv run python tools/ai_eval.py count tmp/eval.jsonl` | Counts the results of the exam |
| `docker compose stop ollama` | Sends the trainee home, and gives the memory back |

## 🔑 Key words

| Word | Meaning |
|---|---|
| Local model | An AI that runs on your own computer |
| Prompt | The written job for the AI, with a version |
| Token | A piece of a word. Costs time and memory |
| Redaction | Covering before somebody reads it |
| Pseudonymised | Covered, but with a list you could still find out |
| Hallucination | Made up, in a friendly and confident voice |
| Prompt injection | Data that pretends to be an order |
| Structured output | The answer comes as a form, not as a letter |
| Human in the loop | Without a person's yes, nothing happens |
| Evaluation | An exam with answers written down before |

## 🩺 Common errors and their fixes

| You see | Why | Fix |
|---|---|---|
| the AI can't be reached | The trainee is asleep, or still loading | `docker compose --profile ai up -d --wait` (Lab 62) |
| The answer takes many minutes | The computer has too little memory or too much to do | Let Wazuh and MISP sleep: `docker compose --profile wazuh --profile cti --profile lab stop` (Labs 62, 68) |
| was changed after its approval | The fingerprint of the page no longer fits | Read the change, then `uv run python tools/runbook.py approve NAME --by maja` (Lab 67) |
| the quote … isn't in the field … | The AI has written the quote in its own words | Nothing to repair: the check has done its job. Ask again (Lab 65) |
| No mail arrives for a new case | There's no draft: the AI is asleep, the detector rang, or the check said no | Look into the case and the run in n8n. The case works without a draft, too (Labs 68, 70) |

## 💼 Interview questions

1. **"How do you stop an AI assistant from leaking personal data?"** "It never gets it. A program copies only the allowed fields, covers what's personal, and looks once more before asking. And the model runs locally, in a network without a way out." (Labs 62, 63)
2. **"How do you protect yourself against prompt injection?"** "In layers. A filter finds the known tricks, and I know that it misses some. So the model has no rights, its answer has to fit a form, each quote is checked, and a person signs." (Labs 65, 66, 68)
3. **"How do you know that the AI is good enough?"** "I wrote down sixteen tasks with the expected results first, and only then I asked. I count what passed, look at each miss, and run the same tasks again after every change of the prompt." (Lab 70)

## 🤖 What you built, lab by lab

| Lab | What you added |
|---|---|
| 61 | The page with the rules: may, sees, never |
| 62 | The trainee moves in: a model in a room without a telephone |
| 63 | The photocopy and the black marker |
| 64 | The job description: a prompt with a version and limits |
| 65 | A form instead of a letter, and an examiner who checks it |
| 66 | The note in the parcel: a detector for prompt injection |
| 67 | The right page of the manual, with stamp and fingerprint |
| 68 | The tray for signatures: nothing goes in without a yes |
| 69 | The visitors' book: who asked, when, and what came of it |
| 70 | Milestone: the exam with sixteen tasks, and a whole night |

## 📁 Your project folder

| Folder | What is in it |
|---|---|
| `ai/` | boundary-policy.md, boundary.json, injection-rules.json, prompts/triage.md, eval/cases.jsonl |
| `ai/audit/` | The visitors' book. It stays on your computer, not in Git |
| `tools/` | local_ai.py, redact.py, screen.py, runbook.py, triage.py, draftcheck.py, review.py, ai_audit.py, ai_eval.py |
| `schemas/` | ai-triage.schema.json (the form), ai-use.schema.json (a line in the book) |
| `docs/runbooks/` | The pages, and index.json with approvals and fingerprints |
| `workflows/n8n/` | lq-ai-draft.json, the tray |
| `reports/` | 07-ai-triage.md, the scoreboard |

Fell behind, or something got tangled? No stress: [snapshot lab-70 on GitHub](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-70).

## 👉 Next: Module 8, Detection-as-Code, Playbook-as-Code, and Secure Engineering

Your SOC can now receive, sort, examine, decide, share and draft. That's a lot of files! In Module 8, the project gets the order of a real engineering team: tidy folders, checks that run on their own, and changes that a second person looks at. 🧰
