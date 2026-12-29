# Module 1 Cheat Sheet: Foundations, Local Environment, and Initial Success

[![A small security office at night. In front on the right a desk with six labelled drawers, a lamp and a red chair, and on it a case file. Next to it two lunch boxes on a bench, one closed and one open, and a rack with a tool belt. On the left a smoke machine that makes practice alerts, behind it a switchboard with a phone, and above that a key cabinet. In the middle an easel with the alert form, and a clerk at the front desk with a red and a green tray. At the back a logbook on a stand, and a scoreboard on the wall.](maps/module-01.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-01.html)

It starts with a free chair, an empty folder and a list of alerts that never ends. 🪑 It ends with a small SOC that gets through a night of 400 alerts and leaves the last word to you. In between are ten questions. Guess as much as you like: a wrong choice costs nothing here, and you'll see why the idea sounded good.

[Interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-01.html) · [PDF](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/Module%201%20Cheat%20Sheet.pdf) · [All modules](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/index.html) · [Module 2 →](module-02.md)

## 🧱 How we built it

It gives away what the labs are about to show you, so it's best after Lab 10.

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The desk with labelled drawers | The project | `~/lindqvist-soc`: six folders with one job each, the house rules in `README.md`, and Git, which remembers every saved state. | Lab 1 |
| 2 | The tool belt | The toolkit | `jq` and `yq` pick single values out of files, `uv` runs our Python programs. One script looks whether they're all there, and new enough. | Lab 2 |
| 3 | The lunch boxes | Docker | The closed box is an image. The open one is a container, with everything inside that its program needs. | Lab 3 |
| 4 | The switchboard | lq-soc | The private line between our containers. They call each other by name, and nobody outside gets through. | Lab 4 |
| 5 | The key cabinet | .env | Your real passwords, only on your computer. Git gets the list of names, `.env.example`. | Lab 5 |
| 6 | The logbook | Decision records | `docs/adr/`: why we use containers, one contract, and a human who approves every response. Pages are added, never rewritten. | Lab 6 |
| 7 | The form | The contract | `schemas/alert.schema.json`: twelve fields every alert must have, always in the same place, with the time in UTC. | Lab 7 |
| 8 | The smoke machine | alertgen.py | Invents a whole night of 400 alerts with a real break-in hidden inside. Seed 101 always gives the same night. | Lab 8 |
| 9 | The front desk | validate.py | Reads every form and hands back the bad ones with a reason. Exit code `0` means all fit. | Lab 9 |
| 10 | The case file and the board | casestub.py | One page per case: what was seen, what to do, the original log line and its fingerprint. The decision stays empty for a person. The board on the wall counts what came in, and what nobody has measured isn't called zero. | Lab 10 |

### Lab 1: Your first morning

**The problem:** It's your first morning at Lindqvist. One chair is free, and it's yours. In front of it lies an empty folder, and next to it the list that Priya works through by hand: hundreds of alerts on a busy night. Your fingers want to start typing.

**What comes first?** The answer: Labelled drawers, house rules and a memory.

- **What we do:** Make one project folder with a fixed place for everything, and let Git remember every state you save.
- **Sounds right, but:** "The drawer is there. I can see it on my screen." On yours, yes. Git remembers files, not folders. An empty drawer is missing in your colleague's copy, and nobody gets a message about it.
- **Why:** A team can only repeat what it can find. And whoever can go back in time is braver when they try something.
- **How:** (1) `git init` gives the folder a memory. (2) Six drawers get one job each, and a small `README.md` as a label. Because of that file, the drawer travels along. (3) `.gitignore` names what must never be saved, long before the first password exists. Then save, and pin a bookmark on it.
- **How you know it works:** `git status` says `working tree clean`, and `git describe --tags` answers `lab-01`.

```text
git tag lab-01
```

### Lab 2: A stranger from the internet

**The problem:** An alert is three screens long. Priya wants to know one thing: which computer is it about? There are small programs that answer that in one line. They come from the internet.

**You've just downloaded one. What now?** The answer: Compare its fingerprint, then use it.

- **What we do:** Put the small tools on your belt, check what you download, and let a script look whether everything is there.
- **Sounds right, but:** "Only one character is different. That's close enough." Change one letter in a file, and its whole fingerprint changes. So any difference means: this isn't the same file. Delete it, and fetch it again from the official page.
- **Why:** A tool you can't identify is a risk. And a tool that's different on every computer gives you different results, which is hard to find later.
- **How:** (1) A file's fingerprint is a long number, calculated from its content. `sha256sum -c` calculates the one of your download and compares it with the official one. (2) In `pyproject.toml`, the project itself says which Python and which `uv` it wants. (3) `check-toolkit.sh` asks each tool for its version and says `ok`, `OLD` or `MISSING`.
- **How you know it works:** The last line says `Toolkit ready.` And `jq` pulls `payout-01` out of an alert in one line.

```text
bash tools/check-toolkit.sh
```

### Lab 3: Five big guests, one laptop

**The problem:** Tomas remembers how the last case manager was installed. Three days! It wanted one version of Java, the detection system wanted another, and when they removed it, half of it stayed behind. You want five such services on one laptop.

**Where do they go?** The answer: Each one into a closed box, with all it needs inside.

- **What we do:** Run every service in a container.
- **Sounds right, but:** "I ask for the box by its name, so I know what's in it." The same name can stand on a different box tomorrow. The digest, that long number after `sha256:`, is calculated from the content. It always means the same box.
- **Why:** What a program needs travels with it. So it behaves the same on every laptop, and it disturbs nobody.
- **How:** (1) Install Docker, the program that runs such boxes, and allow it enough memory: 12 GB on Windows and macOS. (2) The image is the packed box on the shelf. A container is a box that you've opened. One image, as many containers as you like. (3) Teach the toolkit check to ask for Docker, too.
- **How you know it works:** Run it twice, and you get two different names. After that, `docker ps -a` shows an empty table: no leftovers.

```text
docker run --rm ubuntu:24.04 hostname
```

### Lab 4: Hello, who's there?

**The problem:** One day Wazuh (it spots attacks) has to send an alert to n8n (it carries alerts around). But your container is called something like `8067f2f1ab98`. Tomorrow it gets replaced, and the new one has another name.

**How do the two find each other?** The answer: Over a private line, where each one has a fixed name.

- **What we do:** Write one plan for all services, with a private network where each of them has a name.
- **Sounds right, but:** "I left out `127.0.0.1`, and Wazuh's dashboard still opens. So it wasn't needed." `127.0.0.1` means "this computer, and nobody else". Without it, the page opens for you, and for the whole network, too. "It works" and "it's safe" are two questions.
- **Why:** Addresses change, names stay. And a line that belongs only to us needs no guard at every phone.
- **How:** (1) `compose/compose.yaml` describes the services and their network, `lq-soc`. Compose, a part of Docker, reads it and builds what's written there. (2) Every service belongs to a group, a profile. So your laptop only wakes the ones you need. (3) `docs/ports.md` gives each big service its door numbers, once. In `127.0.0.1:8443:5601`, the first part says who may knock, 8443 is the door on your laptop, and 5601 the door inside the container.
- **How you know it works:** On the line, the name `toolbox` gets an address. From outside, you get no answer at all.

```text
"127.0.0.1:8443:5601"
```

### Lab 5: What may everybody read?

**The problem:** Your services need settings. Some of them are harmless, and some open something. The project is shared, so everybody can read what's in it.

**Which lines may stand in the shared list, with their value? Tick them.** The answer: The time zone: Europe/Stockholm; The version of Wazuh: 4.14.11; The door number of n8n: 5678.

- **What we do:** Keep a public list of all settings in `.env.example`, and your real values in a private `.env`.
- **Sounds right, but:** "I saved the password in Git by mistake, but I've already deleted the file." The old version stays in the history. Treat the password as known, and make a new one. Everything else only looks like a repair.
- **Why:** Say openly what's needed, and keep to yourself what it is. A new colleague sees which keys there are, and makes their own.
- **How:** (1) In the list, a secret only has a note such as `generate-password`. (2) `sync-env.sh` makes up a long random password for each secret that's missing. It never touches a value you already have, or you'd be locked out of a running service. (3) The plan asks for its settings with a message, `${TZ:?run bash tools/sync-env.sh}`. If one is missing, nothing starts, and you read what to do.
- **How you know it works:** `git status` shows `.env.example`, but not `.env`. Run the script again, and it only says `Your .env is up to date.`

```text
bash tools/sync-env.sh
```

### Lab 6: The rule nobody dares to touch

**The problem:** There's an old rule for the payout server. It ignores one address. Nobody knows who added it, or why, and so everybody is afraid to delete it. One day your platform will be old, too.

**What do you leave for the people after you?** The answer: One page per big decision, with the reason.

- **What we do:** Write a short record for every decision that would be expensive to change.
- **Sounds right, but:** "We've changed our mind, so I'll correct the old page." Now the page has a new decision and the old reasons, and it argues against itself. Write a new page instead, and mark the old one as `superseded`, which means replaced.
- **Why:** If nobody knows the reason, a decision is either never questioned or simply thrown away. Both are expensive.
- **How:** (1) A template asks the same four things: situation, decision, other options, consequences. (2) Three records to begin with: containers, one form for all alerts, and a person who approves every response. (3) Each one has to name at least one disadvantage. Every real decision has one.
- **How you know it works:** `grep -c "^- Bad"` counts the disadvantages in each record. There's no zero.

```text
- Bad: at night a response waits until the person on duty has looked at it.
```

### Lab 7: One form for every alert

**The problem:** "One tool calls it `srcip`, the next one `source_address`, and the third writes the time in its own way," says Priya. "I translate all night long." A person can do that. A program stops, or it guesses.

**You design the form. What has to be filled in every single time? Tick it.** The answer: When it happened, on one common clock; How bad it is, in one of four words; Which machine it's about.

- **What we do:** Describe the shape of an alert once, in a file that a computer can check.
- **Sounds right, but:** "The brackets are all right, so my form is all right." Write `intger` instead of `integer`, and it's still good JSON (a way to write data so that programs can read it). Only a tool that knows the language of such forms notices it. So first check the form, then the alerts.
- **Why:** Every tool behind it has to know one shape only. And what nobody has agreed on stays outside.
- **How:** (1) Twelve fields are required. They have the same names and places in every alert. (2) Severity has four fixed words, or the queue couldn't be sorted. The source is free, because new ones will come. (3) One line refuses every extra field, so nothing personal slips in.
- **How you know it works:** Your first alert, written by hand: `ok -- validation done`. With a member's name in it, it's refused.

```text
"additionalProperties": false
```

### Lab 8: A whole night, please

**The problem:** To practise, you need a whole night of alerts: hundreds of harmless ones, and one real break-in somewhere in between.

**Where do you get that night?** The answer: You invent it, and hide the break-in yourself.

- **What we do:** Write a small program that invents a whole night, always the same one.
- **Sounds right, but:** "It's only practice, so the attacker can have any address." One day your platform will be able to block addresses. `192.168.1.1` may be your own router, and a random one may belong to a hospital. That's why the generator only takes addresses reserved for examples.
- **Why:** If you know the truth, you can measure. You can only say "we found 12 of 12" if somebody hid 12.
- **How:** (1) First the noise: mistyped passwords, USB sticks, updates, and a report job that knocks every 12 minutes. (2) Then the needle: eight guesses, one login, two commands, one changed payout file. That makes 12 alerts. (3) A fixed seed, the number the random generator starts from, gives everybody the same night. The packing list, `manifest.json`, says what's hidden in it.
- **How you know it works:** 400 alerts, and a fingerprint that matches the one in the lab, down to the last letter.

```text
uv run tools/alertgen.py night
```

### Lab 9: The alert from nowhere

**The problem:** Priya remembers one alert with `N/A` in the address field. The script looked up `N/A`, found nothing suspicious and closed the alert. It was a real one.

**What should happen to such a sheet?** The answer: Give it back at the door, and say why.

- **What we do:** Check every alert against the contract before anything else happens. And let tests check the checker.
- **Sounds right, but:** "The contract asks for a real date, so a wrong one is refused." Only if somebody has switched on the format checker, the part that knows which dates exist. Without it, 31 November at 25 o'clock gets `1 valid, 0 rejected`, and nothing tells you that half the check is off.
- **Why:** A bad alert rarely makes any noise later. It turns into a wrong answer that looks like a right one.
- **How:** (1) `validate.py` compares every field with the contract and collects all the reasons, so nobody has to send a form back three times. (2) Refused alerts go into a file with their reasons. For other programs there's the exit code: `0` is fine, `1` means look here. (3) Five tests send in good sheets and bad ones. If the desk ever stops saying no, they fail.
- **How you know it works:** The whole night: `394 valid, 6 rejected`. Exactly the six you had damaged yourself.

```text
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=CHECKER)
```

### Lab 10: Nice checks. And now?

**The problem:** An alert has passed the front desk. It's polite, complete and correct, and there it lies. "Nice checks," says Tomas. "And who does something about it?"

**What does Priya need in front of her now?** The answer: One page: what we saw, what to do, the proof.

- **What we do:** Turn a good alert into the first page of a case, and leave the decision empty.
- **Sounds right, but:** "This one's urgent. It can skip the front desk, just this once." The bad alert had the same number as a good one, so its page replaced the good page. No error, only a friendly `case stub written`.
- **Why:** An alert isn't finished until somebody can act on it. The machine prepares, a person decides and signs.
- **How:** (1) First a runbook, instructions for a tired person: look, decide, never, close. (2) `casestub.py` asks the front desk first. Then it fills in the page, with the original log line and a fingerprint. (3) `replay.py` sends the whole night through, opens a case for each alert marked `high` or `critical`, and writes one row on the scoreboard. In the break-in, two of the 12 alerts are that serious.
- **How you know it works:** `400 in, 394 valid, 2 cases`. What nobody has counted yet says `not measured yet`, not zero.

```text
uv run tools/casestub.py data/samples/payout-test.json
```

## 🔌 Take one away

| What somebody does | What happens |
|---|---|
| **The label in a drawer.** You make a new drawer, `evidence`, and forget the small `README.md` in it. A colleague copies the project. | **It carries on, and nobody tells you.** You see the drawer, your colleague doesn't, and Git has nothing to say about it. It remembers files, and there wasn't one. **What you see:** `git status --short   (no output)` (Lab 1) |
| **One line in the cabinet.** The line `TZ=…` is missing in your `.env`. You start the toolbox. | **It stops, and tells you why.** Nothing starts, and the message even says what to do. You wrote that second half yourself, for exactly this day. **What you see:** `required variable TZ is missing a value: run bash tools/sync-env.sh` (Lab 5) |
| **The first part of a door number.** Somebody writes `"8443:5601"` in the plan. The part in front, `127.0.0.1` (only this computer), is missing. | **It carries on, and nobody tells you.** And it opens for every other computer on the network, too. Compose, the part of Docker that reads your plan, doesn't warn you. The only thing that helps is the rule in your port plan. **What you see:** `The dashboard opens, as always` (Lab 4) |
| **The name of the group.** You start the platform and leave out `--profile core`. | **It stops, and tells you why.** Every service belongs to a group, and you didn't name one. So nothing starts. When you read this line, ask yourself: which group did I want? **What you see:** `no service selected` (Lab 4) |
| **The line with the version.** In `pyproject.toml`, somebody deletes the line that says which `uv` the project wants. A colleague comes along with a different one. | **It carries on, and nobody tells you.** The other `uv` just works along, perhaps with slightly different results. Those are the hardest problems to find. With the line, it would have stopped and named both versions. **What you see:** `Python 3.14, as always` (Lab 2) |
| **The practice address.** The intruder in your invented night gets the address `192.168.1.1`, which many routers at home have. | **It stops, and tells you why.** The generator stops before it writes a single line. One day, a tired click on "block" could have cut off your own internet. **What you see:** `192.168.1.1 is not an example address.` (Lab 8) |
| **The front desk's "no".** In `casestub.py`, the bad news from the front desk is ignored. A sheet with a broken address comes in. | **It carries on, and nobody tells you.** It has the same number as your first case, so its page replaces the good one. Only the original log line at the bottom still knows the real address. **What you see:** `case stub written` (Lab 10) |

## 🧩 Your turn: four people at your door

1. **"I've already deleted it!"** A colleague is out of breath. A password went into Git this morning. Ten minutes later the file was deleted, and the project was saved again. **What do you say?**

<details><summary>One way to answer</summary>

"Make a new password, now." You find: The version from this morning is still in the history. Anybody with a copy of the project can go back to it. *And what would have prevented it?* A `.gitignore` before the first password exists. Lock the cabinet before you hang up the first key. (Labs 1 and 5)

</details>

2. **A knock every twelve minutes.** Priya shows you the night. The payout server reports a failed login. Twelve minutes later another one, then another, until morning. It's always the account `svc-report`, and always the address `192.0.2.30`. **What do you do first?**

<details><summary>One way to answer</summary>

Look up whose address that is. You find: `192.0.2.30` is `files-01`, one of the fund's own servers. And there was never a successful login. *Your runbook from Lab 10 was written for a very similar alert. What does it say to that?* Most likely an outdated password. Tell the owner. Look, then decide. Many alerts don't mean an attack. (Labs 8 and 10)

</details>

3. **The runbook that nobody finds.** Tomas wrote a runbook for the rule `payout-login-ok`. But the case page still says: `No runbook for this rule yet. Ask Tier 2.` Tier 2 is Tomas. **Where do you look?**

<details><summary>One way to answer</summary>

At the file's name, letter by letter. You find: The folder `docs/runbooks/` holds a file called `payout-login-ok.md`. The one for your first case is called `payout-test-alert.md`. *So what's missing?* The end of the name: `-alert.md`. When a program can't find something, compare the names before you suspect anything else. (Lab 10)

</details>

4. **The caretaker's pinboard.** This one isn't in any lab, and it has nothing to do with computers. The caretaker of the building has a pinboard full of notes. "Lift stuck AGAIN." "3rd floor, light." "Door is strange, ask Nils." About thirty a week, and last week an urgent one hung under a menu for two days. "You did that with your alerts," says the caretaker. "Where do I start?" **What would you do first, second and third? And what does it cost the people who write the notes?**

<details><summary>One way to answer</summary>

**First a form.** Where, what, since when, and how urgent, with a few fixed words for that last one. A note without a place can't be used by anybody. **Then practise with invented notes,** and slip in two or three bad ones. Would somebody notice the one without a floor? **A place for notes that don't fit,** with a question back to whoever wrote them. Don't throw them away: the lift is really stuck. **And a person decides** what gets repaired first. The form only makes sure that they can see it. **The price:** everybody needs a minute longer than with a scrap of paper. If the form has twenty fields, they'll go back to the scraps.

</details>

## 💬 Explain it to a colleague

5. **Maja, who hired you:** All this work, and there isn't one real alert in it. What have we got?

<details><summary>One way to answer</summary>

A platform that somebody else could take over. We've agreed what an alert looks like, bad ones are stopped at the door, and a good one becomes a case with evidence. And because I invented the night, I know what's hidden in it. So I can show what we find, and also what we don't find yet. (Labs 7 to 10)

</details>

6. **Tomas, who lost three days:** The last installation left half of itself behind. Why should yours be any better?

<details><summary>One way to answer</summary>

Every service comes in its own box, with everything it needs inside, so two of them can't fight over the same Java. If we throw a box away, the laptop is clean again. The price is memory: a laptop needs 16 GB, and we only start what we need. (Labs 3 and 6)

</details>

7. **Jonas, who protects the members' data:** How do you make sure that no member's name ends up in five different tools?

<details><summary>One way to answer</summary>

The form only allows fields that we've agreed on. If somebody adds a name, the front desk refuses the alert. There's a yes-or-no field that says whether an alert may contain member data. And we practise with invented people only. (Labs 7 to 9)

</details>

## ⌨️ Commands you used

Always from `~/lindqvist-soc`. Where you see a gap, such as `"..."`, fill it in yourself.

| Command | What it does |
|---|---|
| `bash tools/check-toolkit.sh` | Is everything installed, and does Docker have enough memory? |
| `bash tools/sync-env.sh` | Adds what's missing in `.env`, changes nothing else |
| `docker compose --profile core up -d` | Starts the toolbox container (`stop` puts it to sleep, `down` removes it) |
| `uv run tools/validate.py data/alert-day/alert-day-v1.jsonl` | Checks all 400 alerts: 394 valid, 6 rejected |
| `uv run tools/casestub.py data/samples/payout-test.json` | Turns one good alert into a case stub in `reports/` |
| `uv run pytest -q` | Five tests that watch over the front desk |
| `git add -A` then `git commit -m "..."` then `git tag lab-NN` | Saves a checkpoint you can always return to |
| `git restore .` then `git clean -nd` then `git clean -fd` | The panic button before saving. Line 3 deletes what line 2 shows |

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
| `no service selected` | Compose was started without a profile | Add `--profile core` (Lab 4) |
| A variable is missing, with `run bash tools/sync-env.sh` | Your `.env` lacks a setting a newer lab added | Run it; your old passwords stay (Lab 5) |
| `OLD yq 3.1.0` | That's Ubuntu's own `yq`, a different program | `sudo apt remove -y yq`, then repeat step 2 (Lab 2) |
| `No module named 'validate'` or a file is not found | Pytest can't find `tools`, or wrong folder | `cd ~/lindqvist-soc`, and check the last three lines of `pyproject.toml` (Lab 9) |

## 💼 Interview questions

1. **"How do you integrate a new log source?"** "I start with the contract: which fields must be there, and in what form. Then I translate the source at the entrance, and everything behind it stays as it is." (Lab 7)
2. **"How do you test detections without real data?"** "I generate a synthetic night with a fixed seed and a hidden attack, using documentation addresses only. Because I know the truth, I can measure what was found." (Lab 8)
3. **"What do you do with an alert that doesn't fit?"** "I refuse it at the entrance, with the reason, and keep it for a person. A script that guesses gives wrong answers that look right." (Lab 9)

## 🌙 What you built, lab by lab

| Lab | What you added |
|---|---|
| 1 | The repo, the house rules, the first checkpoint |
| 2 | The tool belt, Python 3.14 and a check script |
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
