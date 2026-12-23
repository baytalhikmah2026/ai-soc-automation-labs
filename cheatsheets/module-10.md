# Module 10 Cheat Sheet: Sovereign Deployment, Decentralized Research, Review Board & Capstone

[![A green island in the sea with a stone wall at the back. Along the wall, from left to right: a pantry shelf with best-before dates, a map with three thick arrows leading out, a hatch as the only opening in the wall, and a lighthouse with a sealed envelope in front of it. At the front: an open suitcase with labelled boxes, a table with scales, a folder with tabs on a lectern, and a pier with a barrier and a small boat. Nordvik's small island lies across the water.](maps/module-10.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-10.html)

Your house stands on its own island now. 🏝️ You know every pipe and who looks after every part of it. There's only one hatch in the wall, a packed suitcase by the door, and a folder that Elin has signed. And when a night came that nobody had ever seen, your platform noticed it. You didn't learn a street by heart. You learned to drive. [Open the interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-10.html).

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The pantry with best-before dates | Version matrix | Every part with its licence, its version and the day the repairs end. The red jar is Elasticsearch 8: it ends in January 2027, and Cortex can't take version 9 yet. | Lab 91 |
| 2 | The map with the thick arrows | Data flows | Every way that data takes, with a reason. The thick arrows leave the house, and each of them needs somebody who decided it. | Lab 92 |
| 3 | The only opening in the wall | The hatch | All desks stand in rooms without a way out. People come in here, to one fixed desk each. No desk can ask the hatch to go anywhere. | Lab 94 |
| 4 | The lighthouse and the sealed envelope | The last night | Another day, hour, account and address. The rules describe how a break-in runs, not who's behind it. So they find it: 12 of 12 lines. | Labs 98, 100 |
| 5 | The suitcase by the door | Offline manifest | What you need to build the house again without the internet: images with fingerprints, the project, packages, checks, the AI model. Never a key. | Lab 93 |
| 6 | The scales for tips from outside | Research intake | A letter for the source and a number for the information, always apart. Three reports from one origin are one source, not three. | Lab 95 |
| 7 | The folder with tabs | Evidence pack | 16 rules: 7 can be shown, 6 partly, 3 are open, and the page says so. Elin signs it, and a fingerprint notices every change after that. | Lab 97 |
| 8 | The barrier at the pier | Sharing gate | Notes for partners are about the attacker, never about us. The gate reads every title, comment and time before Maja can release anything. | Lab 96 |

## ⌨️ Commands you used

Always from `~/lindqvist-soc`.

| Command | What it does |
|---|---|
| `docker compose --profile hatch up -d` | Opens the hatch. Without it, every address with `localhost` is dead |
| `uv run python tools/matrix.py` | What needs a decision within the next 60 days? |
| `uv run python tools/flows.py` | How many ways lead outside, and has somebody decided each one? |
| `uv run python tools/offline.py check` | Is everything in the suitcase still what you packed? |
| `make policy` | Are the house rules right, and does every desk stand in a closed room? |
| `uv run python tools/intake.py` | Which tips are lying on the reception desk? |
| `uv run python tools/shareable.py look EVENT --as nordvik` | Reads a note the way a partner reads it |
| `uv run python tools/compliance.py signed` | Has anything changed since Elin's signature? |
| `uv run tools/replay_dlq.py` | What's waiting in the tray because a desk was asleep? |
| `uv run tools/reconcile.py --since "$(cat tmp/shift-1)"` | Has every alert arrived? |

## 🔑 Key words

| Word | Meaning |
|---|---|
| Sovereignty | you decide where your data goes, not the maker and not chance |
| Telemetry | what a program tells its maker about itself |
| End of maintenance | from this day on, nobody repairs anything, not even security holes |
| Digest | the fingerprint of an image. A version can be moved to something else, a digest can't |
| Air-gapped | a computer without any connection to the internet |
| Egress | the way out |
| Admiralty scale | a letter for the source, a number for the information |
| Pseudonymous | a cover name. With a list or some effort, you get back to the person |
| Accepted risk | we know it, we live with it, and we've said until when |
| Overfitting | something has learned the example by heart instead of understanding it |

## 🩺 Common errors and their fixes

| You see | Why | Fix |
|---|---|---|
| every address with `localhost` is dead | the hatch isn't open | `docker compose --profile hatch up -d`. If you read `Empty reply from server`, it's open and the desk behind it is asleep (Lab 94) |
| everything is green, and not a single case arrives | a messenger between two desks doesn't work | Cash up with `tools/reconcile.py`. If Wazuh's messenger has lost its right to run: `chmod 755 compose/wazuh/integrations/custom-n8n`, and make the container anew (Lab 98) |
| `Not released.` | the note is wider than its label, or it tells something about us | Read the lines with the `!` above it, then use `tools/shareable.py say` or `tidy` (Lab 96) |
| `signed` reports changes | a proof has changed since the signature | Read what's new with `git log -3 --oneline -- FILE`. If it's fine, Elin signs again (Lab 97) |
| `No such image` when you make the packing list | you've tidied up in the meantime | `docker compose --profile '*' pull`, or `docker compose build` for your own two (Lab 93) |

## 💼 Interview questions

1. **"How do you know that your platform doesn't send data out in secret?"** "I've got a list of every way that data takes, with a reason and a name for each one that leads outside. And I don't rely on the list alone: the networks have no way out, and a check turns red as soon as somebody plugs a desk into an open one." (Labs 92, 94)
2. **"Tell me about an incident you've handled."** "In my practice house, I got a night that I didn't know. 400 alerts became nine stories. One looked just like a break-in and was only an old password. The real one was quiet. I tied four cases together, got an approval for the block, and only then compared my answer with the sealed solution." (Lab 100)
3. **"What's weak about your platform?"** "Eight things, and I can show you the page. Each one has a reason, a person and a date. The biggest one is a database whose maintenance ends in January. We've decided to stay until Cortex can move, and we've also decided what happens if it can't." (Lab 99)

## 🏝️ What you built, lab by lab

| Lab | What you added |
|---|---|
| 91 | Every part, its licence and its best-before date |
| 92 | 28 ways on one map, and one that nobody had decided |
| 93 | A suitcase for the day without internet |
| 94 | A wall with one hatch, and a check for it |
| 95 | A reception desk for tips from outside |
| 96 | A gate that keeps our own story at home |
| 97 | 16 rules, honest gaps, and a signature |
| 98 | One night, four shifts, no letter lost |
| 99 | Twenty minutes with the review board |
| 100 | Capstone: a night that nobody knew |

## 📁 Your project folder

| Folder | What is in it |
|---|---|
| `docs/version-matrix.md` | licences, versions, dates |
| `docs/data-flows.md` | the map of all the ways |
| `offline/manifest.json` | the packing list |
| `policies/egress.rego` | nobody stands outside |
| `cti/intake/` | tips, weighed |
| `docs/compliance.md` | what we can show, and what we can't |
| `docs/review-board.md` | the whole house on one page |
| `reports/` | both of your last nights |

Fell behind, or something got tangled? No stress: [snapshot lab-100 on GitHub](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-100).

## 🏁 Finish line

There's no next module. 🎓 A hundred labs lie behind you, and the platform is yours. Roll the dice for a new night whenever you like, keep your eight dates, and show your house to somebody.
