# Module 8 Cheat Sheet: Detection-as-Code, Playbook-as-Code, and Secure Engineering

[![A bright restaurant kitchen. At the back, from left to right: a door, a sink with the sign WASH HANDS, a stove with a pot and a recipe on the wall above it, a toaster under a smoke detector, an inspector with a hat and a notebook, and a shelf full of labelled jars. In front: a tasting counter with a good and a bad bowl, a table where two cooks look at a dish and a checklist, a big jar with the label 110 PARTS, a counter with a card for three in the morning, and a counter with a menu.](maps/module-08.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-08.html)

Your SOC works like a good restaurant kitchen now. 🍳 Every shelf has a label, everybody washes their hands at the door, and no dish goes out that nobody has tasted. The smoke detector is tried out with real smoke and with a piece of toast. A second cook looks over your shoulder, and the recipes hang on the wall. So somebody may change a digit while you're on holiday. If it's the wrong one, a bell rings.

[← Module 7](module-07.md) · [Interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-08.html) · [PDF](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/Module%208%20Cheat%20Sheet.pdf) · [All modules](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/index.html) · [Module 9 →](module-09.md)

## 🧱 How we built it

It tells you how Labs 71 to 80 turn out, so the labs come first.

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The shelf with labels | Repository | The project folder. Its README says what's in each folder, and the file `OWNERS` says who gets asked before something changes. | Lab 71 |
| 2 | The hand-wash station | Commit hooks | Eleven small checks that Git starts by itself before it saves: broken files, wrong form, forgotten passwords. | Lab 72 |
| 3 | The tasting spoon | Samples | For every contract, the form that our data has to fit, there's a good sample and several spoilt ones. Those must be refused. | Lab 73 |
| 4 | The smoke detector's button | Detection tests | 25 little stories for Wazuh, the program that watches our servers. Smoke has to ring, toast mustn't. | Lab 74 |
| 5 | The second cook | Review | Nine questions about every change to a rule. And nobody checks their own dish. | Lab 75 |
| 6 | The recipe on the wall | Workflows | n8n, the program that carries our alerts, works by recipes. Each is on the wall (Git), in the drawer (saved) and in the pot (running). | Lab 76 |
| 7 | The card for three in the morning | Playbook | Who does what after a break-in, step by step, in the open standard CACAO. No arrow on it leads past a person's yes. | Lab 77 |
| 8 | The menu | OpenAPI | Ten doors through which our programs talk to each other: what you may ask there, and what comes back. A test orders in the real kitchen and compares. | Lab 78 |
| 9 | The jar with its list of ingredients | SBOM | What's inside the front desk, the payout server and the project. We ordered one thing for the front desk, and 110 parts came. | Lab 79 |
| 10 | The inspector | make inspect | Three buttons, one after the other: files, detections, workflows. If somebody couldn't look, the inspector stops. | Lab 80 |

### Lab 71: Where's the paprika?

**The problem:** "Quick question," says Priya from the night shift. "Where's the thing that decides which alerts wake somebody up?" You know it at once. She'd looked for twenty minutes. The README, the front page of your project, has a map from Lab 1 with six folders. Today there are fifteen.

**You draw a new map. How does it stay true for the next half year?** The answer: A test compares the map with the real folders, and turns red when the two differ.

- **What we do:** Write down what lives where, who's asked before a file changes, and which button to press. And try every change out on a branch first, a second road next to `main`.
- **Sounds right, but:** "The folder `ai/` belongs to you, so you're the one to ask about everything in it." The file `ai/boundary.json` is in there too, and it decides what the AI may see. That's a matter for Jonas, who protects the members' data, and for Maja, who leads the team. The special case has its own line.
- **Why:** If only one person knows the way, work stops when they're away. And as long as something half-finished stands on a branch, `main` still works, and you can throw the branch away.
- **How:** (1) In the README, one row for each folder, and what a newcomer needs in the first hour. (2) In the file `OWNERS`, one line for each place. A small tool reads it from top to bottom, and the lowest line that fits decides. (3) In the `Makefile`, short names for long commands. `make check` runs all the tests. Is it green? Then `git merge --no-ff` brings the branch into `main` and leaves a visible knot in the history.
- **How you know it works:** The test looks in both directions: a folder without a row turns it red, and so does a row without a folder. On your real map, everything's green.

```text
assert on_the_map == in_the_house
```

### Lab 72: Only for a second

**The problem:** Late in the afternoon, somebody copies a password into a note, "only for a second", and saves the project in Git. A broken file can be repaired tomorrow. But Git never forgets a version. That's its job, and so the password stays.

**Where do you put the check?** The answer: Right before Git saves, so that nobody has to think of it.

- **What we do:** Put eleven small checks in front of every commit. This is called a hook. One of the checks looks for passwords.
- **Sounds right, but:** "The scanner says it found nothing. So there's nothing there." It says the very same thing if it couldn't open the folder at all. So our script reads the scanner's diary as well. If there's an error in it, the answer is: `The scan did not work, so nobody knows.`
- **Why:** It's like a sink that you have to pass on your way to the stove. It takes ten seconds, and nobody has to be told off. It isn't a lock, though: `--no-verify` gets you past it. It's for honest people who are tired.
- **How:** (1) List the checks in one file, and pin each tool to a long number, the fingerprint of its content. A version name could be moved to something else overnight. (2) Teach the scanner your own passwords. Your set-up script has put `Lq1-` in front of each one it makes up since Lab 5, so they're easy to recognise. (3) Build it into Git with one command. If the scanner can't look, the commit is refused, too.
- **How you know it works:** You put a made-up password into `notes.txt`. The check says `Failed` and names the file and the line, but not the password. And in the history, the commit doesn't exist.

```text
uv run pre-commit install
```

### Lab 73: A little friendlier

**The problem:** Your contracts are forms. They say what an alert has to look like, and what the AI may answer. Somebody finds one of them too strict ("it refuses my alert because of one extra field!") and deletes a line. The file is still perfectly written. All hooks are green, and your good alert still fits. But from now on, any alert may bring along a field called `member_name`.

**How would you notice that a form lets too much through?** The answer: Hand in a spoilt alert that it has to refuse, and see whether it really says no.

- **What we do:** Give every contract a good sample and a few spoilt ones. Each spoilt one has exactly one mistake, and names the place where the form has to say no.
- **Sounds right, but:** "The spoilt sample was refused, so it does its job." In the sample with the wrong time zone, write `time` instead of `timestamp` by mistake. It's still refused, but only because there's no field called `time`. From then on, nobody checks the time zone. So every sample also says where the form has to complain.
- **Why:** You can only trust a check that you've heard say no. And with two mistakes in one sample, one of the two rules could disappear, and the sample would still be refused.
- **How:** (1) Take a good alert and change one thing, for example the severity to `urgent`. (2) Write down three things: why it's spoilt, what you've changed, and which place breaks. (3) Let one test go through all the samples. The only complaint has to be at the place you wrote down.
- **How you know it works:** Delete that one line in the contract, and a test turns red. Its name is a sentence: `a member's name in a field of its own`.

```text
assert refused_at(name, spoil(good(name)[0], bad["change"])) == {bad["breaks"]}
```

### Lab 74: Can they still hear?

**The problem:** In Module 2 you wrote rules for Wazuh, the detective who watches your servers. There are fourteen by now. Since then, you've added watchlists, changed servers and tidied up twice. Would the rule for the payout server still ring tonight?

**Before you look down, say it in your own words: what would you play to a rule to find out? Then choose.** The answer: One line where it has to ring, and one where it has to keep quiet.

- **What we do:** Write little stories for the rules. In some of them a rule has to ring, in others it has to stay silent. The button tells them all to the real Wazuh.
- **Sounds right, but:** "Five samples where it has to stay quiet, five times `ok`. What a precise rule!" Or a dead one. A smoke detector without a battery never beeps at toast, either. Only the fire tells the two apart.
- **Why:** Whether a rule is written neatly, any test can see. Whether it rings, only Wazuh knows. It has a quiz mode for that: you hand it a line, it tells you which rule would ring, and no alert is made.
- **How:** (1) Write what you expect in front of each log line: which rule, how loud, which address. `100101:7` means rule 100101 with level 7. (2) Give every story a memory of its own. Some rules count to five, and four guesses from one story plus one from the next make five. (3) Be honest about gaps. A rule that can't be asked this way gets a reason. If a list is missing, it says `skipped`, and not `ok`.
- **How you know it works:** `23 cases: 23 ok, 0 wrong, 0 skipped`, in about a minute. And another test finds every rule that has no story.

```text
100101:7 srcip=203.0.113.45 | … Failed password for svc-payout from 203.0.113.45 …
```

### Lab 75: One sensible line

**The problem:** The backup server mistypes its password every night, and rule 100101 reports it. Tomas has to click it away each morning. So he changes one line: the rule now ignores our own network. "They're all our own computers," he says. All the stories are green. He puts it on your desk and goes to lunch.

**You may ask one question. Which one finds the danger?** The answer: What will we no longer see once this line is in?

- **What we do:** Let a second person read every change to a rule. They go through nine questions and write down the answers.
- **Sounds right, but:** "It's his rule, and he knows it best. He can check it himself." Whoever has stood over the soup for two hours can't taste the salt any more. It has nothing to do with talent. It's the same with a rule: what he didn't think of when he wrote it, he won't think of when he checks it.
- **Why:** Behind "our own computers" there's also the laptop of Lena, a colleague. Somebody clicked on a fake link on it last month. Attackers like to take over a harmless computer first and go on from there. No program had thought of that guest.
- **How:** (1) Look up who builds on this rule. A small tool shows it: 100130 counts what 100101 reports, and 100133, the loudest one, rings when a login follows the guessing. (2) Turn your worry into a story: somebody guesses a password from the laptop. It's red now, so nobody has to argue. (3) Make the exception as narrow as you can: the one address of the backup server, and not the whole network.
- **How you know it works:** With the whole network as an exception, the laptop's story is `WRONG`. With one address, all six stories about the payout server are `ok`. Tomas has his quiet mornings, and the laptop still rings.

```text
uv run python tools/rule_family.py 100101
```

### Lab 76: The phone rings

**The problem:** n8n carries your alerts from box to box, and you draw its workflows in the browser. Priya only wants to look at `lq-book`, which gives out the list of all alerts. The phone rings, a finger lands on the key `D`, and one box is switched off. n8n saves that by itself. The next day, Tomas sees that something hasn't been published and helpfully presses the button. The address still answers with a cheerful 200, the number for "all fine". But the list has one entry instead of 309.

**Priya's finger and Tomas's click: what do you have to compare to find both? Tick everything you need.** The answer: The file in Git; What's saved in n8n; What's published in n8n, so what's really running.

- **What we do:** Compare all three versions of each workflow, and say which box is different. If they disagree, the one in Git counts.
- **Sounds right, but:** "I've put the version from Git back into n8n, so it works again." Not yet. When n8n takes in a workflow, it switches it off, so that nothing runs that nobody has looked at. The drawing is right, and nobody can knock there. Our `restore` does the second step as well: it publishes.
- **Why:** What runs drifts away from what's written down, one small click at a time, and nobody ever decides it. Git is the one place that also knows who changed something, and why.
- **How:** (1) `make workflows` asks n8n twice: what have you saved, and what's really running? Git's version goes next to both. (2) Leave out what changes nothing, such as the place of a box on the screen. Otherwise it rings all day. (3) If something's wrong, `restore` takes the file from Git, puts it into n8n and publishes it.
- **How you know it works:** 309 entries again. And the tool says: `6 workflows, and all three places tell the same story.`

```text
uv run python tools/workflows.py restore lq-book
```

### Lab 77: And then?

**The problem:** Priya is alone, and somebody has got in. Her to-do list says "Attack, mistake or our own fault?", but not what comes next after which answer. So you write a playbook, a card with steps, questions and arrows. One of its steps blocks an address, and at Lindqvist, a person has to say yes before that. That's been the rule since Lab 6.

**How do you make sure that no arrow leads past that yes?** The answer: A program walks along every arrow and keeps its eyes open.

- **What we do:** Write down who does what and where to go next, in CACAO, an open standard for playbooks. Then let a program walk every way through it.
- **Sounds right, but:** "They get in, Maja says yes, we block the address. Done." And if Maja says no? A card that only knows the good ending leaves Priya standing there at the worst moment. Every question needs two arrows, and both have to lead somewhere.
- **Why:** In the open form, another pension fund can use the card as well. And the rule from Lab 6 used to be a sentence that everybody nodded at. Now it's something that turns red.
- **How:** (1) Draw it on paper first: the steps, the three questions, and where each no leads. (2) Write it down with roles, such as "SOC, Tier 2", and not with names. Tomorrow, somebody else is on duty. (3) The program carries a note in its pocket: has somebody said yes on this way? If it gets to the blocking step without one, it complains.
- **How you know it works:** Bend one arrow from `Call Tier 2` straight to the block. The answer: `'Block the address' can be reached without a yes`.

```text
if restricts(step) and not approved:
```

### Lab 78: Which door, please?

**The problem:** A colleague from Nordvik, a fund you work with, asks: "Where do I send my alerts? And what do I get back if something's wrong?" You open five files and start searching. So you write a description of all ten doors, in the standard form OpenAPI. The official check says `OK`.

**When would you give it to Nordvik with a good feeling?** The answer: When a test has placed real orders and compared the answers with the menu.

- **What we do:** Describe every door once: what you may ask, whether you need a key, and every possible answer. Then let a test compare the menu with the real programs.
- **Sounds right, but:** "I'll copy the fields of an alert into the menu. Then everything's in one place." Then it's in two places. The contract for alerts has existed since Lab 7. Next year somebody changes one of the two copies, and which one is right then?
- **Why:** You know those menus in cafés with stickers all over them. A description that nobody compares is out of date after three months, and you only notice when somebody relies on it.
- **How:** (1) Write down each door with its answers and their numbers: 202 means taken, 403 no key, 422 doesn't fit, and here's where. (2) Point to the alert contract instead of copying it. If the contract changes, the menu is right all by itself. (3) The test opens two of the programs for a moment and places eleven orders, good and bad ones. n8n may stay asleep: there, the test follows the arrows in the drawing to every box that answers.
- **How you know it works:** 16 tests, all green. Then you order at the real n8n yourself: without a key you get a 403, and with an impossible date a 422. Just as it says.

```text
schema: {$ref: "../../schemas/alert.schema.json"}
```

### Lab 79: "Do we have that?"

**The problem:** Friday, four o'clock. The radio says: "A dangerous hole has been found in OpenSSL." Elin, who's responsible for security, stands in your doorway. Your front desk, the program that checks every alert, was built with a single line: `pip install jsonschema`.

**What do you need, to answer her in three seconds?** The answer: A finished list of everything inside.

- **What we do:** Make a list of ingredients for the front desk, one for the payout server and one for the project. It's called an SBOM. And search the whole history once for passwords.
- **Sounds right, but:** "OpenSSL 3.0.13 is on the list. So we've got the hole." Perhaps. The list says what's inside, and not whether it's gone off. For that, you read the maker's message: which versions are affected? But without the list, you wouldn't even know that you have to ask.
- **Why:** The hook from Lab 72 only sees what's coming in now. The list and the scan look at what's been there for a long time. An old list would be worse than none, because people would rely on it.
- **How:** (1) A tool called syft reads the label. It gets each image, the packed form of a program, as a file, and never the key to Docker itself. (2) The short list goes into Git, sorted, so it only changes when an ingredient changes. If you order a new version, a test reminds you to read the label again. (3) The scan goes through every commit there's ever been. If it finds a password, change that first. Deleting the file doesn't take it out of the history.
- **How you know it works:** Two hits: version 3.5.10 at the front desk, 3.0.13 on the payout server. And from the history: `78 commits scanned`, `0 findings`.

```text
grep -H "  openssl  " reports/parts/*.txt
```

### Lab 80: One digit

**The problem:** Tomas is right: a single failed login on the payout server says nothing. It only gets interesting with five. So he sets rule 100101 from level 7 to level 0. The level says how loud an alert is. Then he presses `make check`, as he's learned: `327 passed`.

**What do you know now? Say it in your own words first, then compare.** The answer: The files are in order.

- **What we do:** Press the second button as well, `make detect`. Play the break-in once more, with his digit and with yours. Then write down the no.
- **Sounds right, but:** "It was a bad idea, so I tell him no." His problem was real: too much to read every morning. With a bare no, he still has it. The better way has been there since Lab 39: in the case desk, repeats are already notes in one case. So the no comes with a reason and with that.
- **Why:** Rule 100130 counts what 100101 reports, and 100133 waits for 100130. One digit, and three rules fall like dominoes. Each guard only sees its own part, so you need different ones, and you have to know who sees what.
- **How:** (1) Tell the stories to Wazuh, 25 of them since the review. Six are wrong now, and the worst one is the break-in. (2) Play the four minutes of the break-in at their real speed, once with level 0 and once with level 7. Count the lines that the detective writes down. (3) Give the inspector a button of their own: files, detections, workflows, one after the other. If Wazuh is asleep, they stop and say that nobody knows.
- **How you know it works:** With level 0, the detective sees 1 of the 12 lines of the break-in, and only because a partner had told you about the address. With level 7, it's 9 of 12. The other three, two commands and the changed file, come later in the night, after these four minutes.

```text
make inspect
```

## 🔌 All green. Really?

| What somebody does | What happens |
|---|---|
| **Up to date.** In the project folder, there's an empty file called `test`. The line `.PHONY`, which says "these names are buttons, not files", is missing. Somebody presses `make test`. | **Nobody looked.** `make` was invented for building files. It saw one called `test`, thought "that's there already", and went home. Not a single test ran. **What you see:** `make: 'test' is up to date.` (Lab 71) |
| **78 commits.** You search the whole history for passwords. The scanner could open the folder, its diary holds no error, and you've heard it ring at a made-up password before. | **It looked, and it's really fine.** It says how much it has looked at, and you know that it can say no. That's what a good green looks like. It still can't see passwords that look like ordinary words, and your report says so. **What you see:** `78 commits scanned / 0 findings` (Labs 72 and 79) |
| **Only for today.** The password alarm kept ringing. So somebody has added an exception for `.*`, which means "any text at all". Now a note with a password goes in. | **It can't say no any more.** The detector is still hanging there, and its little lamp is on. But with a plastic bag over it, it'll never ring again. That's worse than having none, because everybody feels safe. **What you see:** `no passwords, no keys … Passed` (Lab 72) |
| **An arrow to a file.** In the description of your doors, one pointer has a typing mistake: `alarm.schema.json`. There's no such file. You run the official check. | **It looked, but at something else.** The form is right, and that's all it has checked. It doesn't follow pointers into other files. Your own test does, and it turns red. **What you see:** `docs/openapi/soc-api.yaml: OK` (Lab 78) |
| **No line is red.** A colleague has a new computer. The watchlists come from MISP, your noticeboard from Module 6, and they aren't there yet. The five stories that need them are told anyway. | **Nobody looked.** "0 wrong" sounds good, but nobody has asked. At least the tool says so. An `ok` in this place would be a claim without proof. **What you see:** `5 cases: 0 ok, 0 wrong, 5 skipped` (Lab 74) |
| **A tidier drawing.** Priya has moved a box up a little in n8n, because the arrows crossed. Then you compare n8n with Git. | **It looked, and it's really fine.** The place of a box changes nothing about what the workflow does. The tool knows that and leaves it out on purpose. A good check also knows when to keep quiet. **What you see:** `6 workflows, and all three places tell the same story.` (Lab 76) |
| **Two names on paper.** It's late, and nobody's around. Tomas reviews his own change and types your name under "Reviewer". | **It looked, but at something else.** The test reads what's on the paper: two different names, nine answers. Who was sitting at the keyboard, it can't see. For that, everybody would need an account of their own. **What you see:** `1 passed` (Lab 75) |

## 🧩 Your turn: how would we notice?

1. **Four guesses, five lines.** A colleague has tidied up a file with stories for Wazuh, "only a few empty lines and headings". Nobody has touched a rule. Now there's a red one: `WRONG four guesses aren't five`, and below it `line 5: rule should be 100101, but it's 100130`. Rule 100130 rings at the fifth guess. **Something in this message doesn't fit together. What is it?**

<details><summary>One way to answer</summary>

A story about four guesses has a line 5. You find: In the file, the heading of the next story is gone: `== five guesses, but from five addresses`. *So who's right?* Wazuh. Two stories have become one, and four and one make five. Red doesn't always mean that the thing is broken. Sometimes it's the test. The message tells you, if you read it slowly. (Lab 74)

</details>

2. **Monday morning's surprise.** You compare the workflows, and there's one line: `lq-deliver: changed in n8n, but not in Git (box What now?)`. There's no second line that says "not published". `lq-deliver` is the messenger who brings the alerts to the case desk. For this one, you need something from Module 3. **What do you know for certain?**

<details><summary>One way to answer</summary>

Since that change, the messenger has been working by the new recipe. You find: The box decides whether the messenger knocks again. On its list of answers that are worth another try, there's a new one: `400`. *Was that a good repair?* No. 400 means "not this letter", so he knocks five times for nothing. Git counts. But look at a difference before you overwrite it: it may be a mistake, or a repair that somebody forgot to save. (Labs 28 and 76)

</details>

3. **One button for everything?** "People forget `make detect`," says Maja. "Let's put it into `make check`. Then nobody can forget it." She has a point. And leaving it out is defensible, too. `make check` only reads files and works on any computer. `make detect` needs Wazuh awake. **What would you pay for Maja's way?**

<details><summary>One way to answer</summary>

Without Wazuh, nobody can finish a check any more. You find: They try it. After two weeks, Priya says: "My laptop is too small for Wazuh. So I don't press the button any more." *What do you suggest now?* Two buttons, and a rule: whoever touches a detection presses both. A check that's too heavy gets skipped, and one that's too light misses something. Choose, and say aloud what you're paying. (Labs 74 and 80)

</details>

4. **Nothing found, so nothing there?** The radio again, a few weeks later. This time the hole is in a different program part. A colleague searches the three lists in `reports/parts/` and comes back quickly: "No hits. We don't have it!" **Which question do you ask before you call Elin?**

<details><summary>One way to answer</summary>

Which jars do these lists belong to? You find: One list is for the front desk, one for the payout server, and one for the project itself. The little helpers from Module 5 are ours, too, and they have none. *What do you tell Elin?* "Not in these three. The others come next." "Nothing found" needs a second half: where did you look? (Lab 79)

</details>

5. **Lamp 14 goes on.** This one isn't from any lab. You run the lights in a small theatre. In the second act, all the lamps go out at number 14 on your list, and an actor walks off in the dark. Last night, he stumbled. He asks you: "Just leave one lamp on at 14, very dim. It's only one line in your list!" The curtain goes up in two hours. **Do you change it? Before you decide: where could you try it out? Who else might be waiting for the dark? How would you notice that it's gone wrong? What's your way back? And what do you do about tonight?**

<details><summary>One way to answer</summary>

**Try it out** at tomorrow's rehearsal, on a copy of the list. Not in front of 200 people. **Who's waiting for the dark?** Ask the others behind the stage: "What do you do at 14?" Perhaps two people carry a sofa on then, and nobody's supposed to see them. You can't know that from your list. **How would you notice?** Somebody sits in the front row and says what they see. You're behind the lamps, so you'd be the last to know. And look at two things: can the actor see the step, and does the audience still see nothing? **The way back:** the old list stays in the folder, with a date. On the new one, you write why 14 has changed. **And tonight?** Stick a strip of glowing tape on the step. **The price:** it's a makeshift, and somebody has to put it there. But he won't stumble, and nothing else changes.

</details>

## 💬 Three people at your kitchen table

6. **A new colleague, on the first day:** I don't dare to touch anything here. What if I break something?

<details><summary>One way to answer</summary>

Then you break it on a branch, and `main` doesn't notice. You press two buttons, and they tell you more than I could. A second person reads your change before it comes in. And if something still slips through, that isn't your fault: then our net has a hole, and we add a test. Start with something small, today. (Labs 71, 75 and 80)

</details>

7. **Maja, who leads the team:** All these gates for one changed word. Doesn't that make us slow?

<details><summary>One way to answer</summary>

The hooks take about ten seconds, and the stories about a minute. The slow part is the second person, that's true. But without them, Tomas's network exception would have gone in with every light on green, and we'd have gone looking for the reason after a break-in. I'd rather be ten minutes slower on a Tuesday. (Labs 72, 74 and 75)

</details>

8. **Tomas, whose idea was turned down:** So should I keep my ideas to myself from now on?

<details><summary>One way to answer</summary>

Please don't. You were right that there's too much to read. We only found out what the rule is holding up because you tried it on a branch. It's written down now, so nobody has to find it out again. And in the case desk, the repeats are already bundled for you. (Lab 80)

</details>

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
| Repository, commit | the project folder with all its history / one saved step in it, which Git, the program behind it, keeps for good |
| Branch, merge | a side road for a change / bringing it back into `main`, the main road |
| Hook | a small program that Git starts by itself, for example before each commit |
| Contract test | good samples have to pass, each spoilt one has to be refused, and for the right reason |
| Silent failure | something's broken, and nothing turns red |
| Drift | what's running slowly moves away from what's written down |
| CACAO | an open standard for playbooks: steps, questions, arrows |
| OpenAPI | the standard form for describing the doors of a program: keys, questions, answers |
| SBOM | the list of ingredients of a piece of software |

## 🩺 Common errors and their fixes

| You see | Why | Fix |
|---|---|---|
| `Wazuh didn't let us in` | Wazuh is asleep, or it isn't quite awake yet. So nobody knows whether the rules ring | `docker compose --profile wazuh up -d --wait` (Lab 74) |
| A commit is refused: `The scan did not work, so nobody knows.` | The password scanner runs in Docker, and Docker is asleep | Start Docker, then commit again (Lab 72) |
| A hook says `Failed`, and below it `files were modified by this hook` | It has repaired something small for you, such as a space at the end of a line | Look with `git diff`, then `git add -A`, and commit again (Lab 72) |
| `make detect` is green, but the real Wazuh still behaves the old way | The quiz reads the rules afresh for each story. The detective only reads them when it starts | `bash tools/fresh-start.sh` (Labs 75 and 80) |
| After `restore`, the address answers with `404` | n8n hasn't opened the door yet | Wait half a minute, or press **Publish** in the editor (Lab 76) |
| A red test says `run tools/parts.sh` | A package has changed, and the list of ingredients is old | `bash tools/parts.sh`, then commit both together (Lab 79) |

## 💼 Interview questions

1. **"What does "detection as code" mean to you?"** "My detection rules live in Git, like a program. For each one there's a log line at which it has to ring, and one at which it has to stay quiet. One rule can't be asked this way, and the reason is written next to it. The real Wazuh answers, in about a minute. A change comes in on a branch, and a second person reads it." (Labs 74 and 75)
2. **"You find a password in an old commit. What do you do?"** "I change the password first. As long as it works, everything else is cosmetics, because anybody may have a copy. Then I check who used it and since when. Only after that do I think about tidying up the history." (Lab 79)
3. **"How do you know that your documentation is still true?"** "I let a program compare it. A test checks the list of folders against the real folders. Another one places orders at our services and compares the answers with the description. If somebody opens a new door and doesn't write it down, it turns red." (Labs 71 and 78)

## 🍳 What you built, lab by lab

| Lab | What you added |
|---|---|
| 71 | A map, owners, branches and buttons for the project |
| 72 | Eleven checks that run by themselves at every commit |
| 73 | Good and spoilt samples for every contract |
| 74 | A fire and a piece of toast for the detections |
| 75 | Nine questions, and a second pair of eyes |
| 76 | Workflows compared with Git, and brought back |
| 77 | A playbook that never skips the yes |
| 78 | One menu for ten doors, checked against the kitchen |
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

The kitchen is in order. But who has a key to it, and do four people still share one password? Module 9 is about keys, locks, a front door and a spare copy of everything.
