# Module 8 Cheat Sheet: Detection-as-Code, Playbook-as-Code, and Secure Engineering

[![A bright restaurant kitchen. At the back, from left to right: a door, a sink with the sign WASH HANDS, a stove with a pot and a recipe on the wall above it, a toaster under a smoke detector, and a shelf full of labelled jars. In front: a tasting counter with a good and a bad bowl, a table where two cooks look at a dish and a checklist, and a counter with a card for three in the morning and a menu.](maps/module-08.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-08.html)

Your SOC works like a good restaurant kitchen now. 🍳 Every shelf has a label, everybody washes their hands at the door, and nobody serves a dish that hasn't been tasted. The smoke detector gets tested with real toast, a second cook looks over your shoulder, and the recipes hang on the wall. And if somebody turns one digit the wrong way, a bell rings. You could even go on holiday. [Open the interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-08.html).

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The shelf with labels | Repository | The README says what's in each folder, `OWNERS` says who gets asked. And every jar has its list of ingredients: 110 parts in the checker alone. | Labs 71, 79 |
| 2 | The hand-wash station | Pre-commit hooks | Eleven small checks at every commit: broken files, wrong form, forgotten passwords. They're quick, and they only look at what's coming in. | Lab 72 |
| 3 | The tasting spoon | Tests and samples | For every contract, there's a good sample and several spoilt ones, each with just one mistake. A contract that swallows a spoilt one is broken. | Lab 73 |
| 4 | The recipe on the wall | Workflows in Git | Three versions of each workflow: on the wall (Git), in the drawer (saved), in the pot (published). If they disagree, Git counts. | Lab 76 |
| 5 | The smoke detector's button | Detection tests | 25 little stories for the real Wazuh. Smoke has to ring, toast mustn't. It's the only guard that notices a rule that's gone silent. | Labs 74, 80 |
| 6 | The second cook | Detection review | Nine questions, and never your own dish. The most important one: what will we no longer see? | Lab 75 |
| 7 | The card and the menu | Playbook and API | The card says what comes next at three in the morning (CACAO). The menu says which doors there are, and what they answer (OpenAPI). Both get compared with reality. | Labs 77, 78 |

## ⌨️ Commands you used

Always from `~/lindqvist-soc`.

| Command | What it does |
|---|---|
| `make` | Shows all the buttons |
| `git switch -c NAME` | Starts a branch for a change |
| `make check` | Hooks and all tests. Before every merge |
| `make detect` | 25 stories for the real Wazuh. After every change to a rule |
| `make workflows` | Compares n8n with Git |
| `make inspect` | All three, one after the other |
| `uv run python tools/workflows.py restore lq-book` | Brings a workflow back from Git, and publishes it. What's in n8n is overwritten |
| `uv run python tools/playbook.py playbooks/credential-attack.json` | Prints the playbook for reading |
| `bash tools/secret-scan.sh history` | Looks for passwords in every commit there's ever been |
| `bash tools/parts.sh` | Reads the labels of our images again |
| `git merge --no-ff -m "Merge NAME" NAME` | Brings the branch into `main` |

## 🔑 Key words

| Word | Meaning |
|---|---|
| Branch | a side road for a change. `main` stays as it is until you merge |
| Hook | a small program that Git starts by itself, for example before each commit |
| Contract test | a test with samples: the good one has to pass, each spoilt one has to be refused |
| Silent failure | something's broken, and nothing turns red |
| Drift | what's running slowly moves away from what's written down |
| CACAO | an open standard for playbooks: steps, questions, arrows |
| OpenAPI | the standard form for the menu of a program: doors, keys, answers |
| SBOM | the list of ingredients of a piece of software |

## 🩺 Common errors and their fixes

| You see | Why | Fix |
|---|---|---|
| `Wazuh didn't let us in` | Wazuh is asleep, or it isn't quite awake yet | `docker compose --profile wazuh up -d --wait` (Lab 74) |
| `make detect` stays red after a repair | the detective still has the old rules in its head | `bash tools/fresh-start.sh` (Lab 80) |
| after `restore`, the address answers with 404 | n8n hasn't opened the door yet | Wait half a minute, or press **Publish** in the editor (Lab 76) |
| a red test says `run tools/parts.sh` | a package has changed, and the label is old | `bash tools/parts.sh`, then commit both together (Lab 79) |

## 💼 Interview questions

1. **"All your tests are green. How do you know that your detections still work?"** "I don't, not from the tests alone. They read files. So I also keep small stories that go to the real Wazuh: smoke has to ring, toast mustn't. Once, a single digit silenced a whole chain, and 327 green tests didn't notice. The stories did." (Lab 80)
2. **"You find a password in an old commit. What do you do?"** "I change the password first. As long as it works, everything else is cosmetics, because anybody may have a copy. Then I check who used it, and only then I think about tidying up the history." (Lab 79)
3. **"What do you look for when you review a detection rule?"** "The most important question is what we'll no longer see. I go through every new exception and ask who could stand behind it. And I never review my own change." (Lab 75)

## 🍳 What you built, lab by lab

| Lab | What you added |
|---|---|
| 71 | A map, owners, branches and buttons for the project |
| 72 | Hooks that check every commit |
| 73 | Good and spoilt samples for every contract |
| 74 | Stories that make each detection ring |
| 75 | Nine questions, and a second pair of eyes |
| 76 | Workflows compared and restored from Git |
| 77 | A playbook in CACAO, with two gates |
| 78 | One menu for ten doors, checked against the code |
| 79 | Lists of ingredients, and a scan of the whole history |
| 80 | Milestone: a silent change that wasn't silent |

## 📁 Your project folder

| Folder | What is in it |
|---|---|
| `Makefile, OWNERS` | the buttons, and who gets asked |
| `.pre-commit-config.yaml` | what's checked at each commit |
| `tests/contracts/` | good and spoilt samples |
| `detections/tests/` | the stories for the detective |
| `docs/reviews/` | what was decided about a rule, and why |
| `playbooks/` | what we do when something happens |
| `docs/openapi/` | the menu of our doors |
| `reports/parts/` | what's in our images |

Fell behind, or something got tangled? No stress: [snapshot lab-80 on GitHub](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-80).

## 👉 Next: Module 9, Security Hardening, Governance, Reliability, and Observability

Now that the kitchen is in order: who has a key to it? Module 9 is about keys, locks, smoke detectors and spare keys.
