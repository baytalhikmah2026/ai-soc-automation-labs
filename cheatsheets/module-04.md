# Module 4 Cheat Sheet: TheHive Case Management and Analyst Workflow

[![A case desk in front of a wall shaped like a honeycomb, with files in most cells. On the left a board with five badges, a small table with printed forms, a courier who holds up a brass key, and a telephone on a stand. In the middle an analyst at a desk with an open case file, three labels, a yellow note and a stamp. In front of it a board with three boxes and a barrier. On the right a notebook with the question Same story, and a side table with a checklist and a report.](maps/module-04.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-04.html)

Four hundred alerts, and somewhere among them one break-in. 🐝 Alerts only say "I saw something". Here you build the desk where people find out what happened. Every lab brings one piece, and you decide which.

[← Module 3](module-03.md) · [Interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-04.html) · [PDF](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/Module%204%20Cheat%20Sheet.pdf) · [All modules](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/index.html) · [Module 5 →](module-05.md)

## 🧱 How we built it

The labs come first: this part gives away what happens in them. It's still here after Lab 40.

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The honeycomb wall | TheHive | Keeps every case. Behind it work Cassandra (the store) and Elasticsearch (the search), on a network of their own. | Lab 31 |
| 2 | The badge board | Accounts | Maja `org-admin`, Tomas `analyst`, Priya and Elin `read-only`. n8n, the program that carries the alerts, has its own. Everybody gets the smallest profile that works. | Lab 32 |
| 3 | The printed forms | Template | `credential-attack` (guessed passwords) brings six tasks, a severity and two labels. One task has to be done before the case can close: the decision. | Lab 33 |
| 4 | The board with the barrier | Three boxes | Case number, members' data, DORA class (major or not?). While the last box is empty, the case doesn't get out. | Lab 34 |
| 5 | The file on the desk | Open case | Worked by hand once, from the first fact to the signature. Since then we know which half is copying and which half is deciding. | Lab 35 |
| 6 | The courier with the key | n8n's key | One API key, only for n8n, only for the host `thehive`. A new key makes the old one useless at once. | Lab 36 |
| 7 | The telephone | Look first | `Look for the case` asks before `Open the case` orders. So one alert never gets two cases, even when an answer is lost. | Lab 37 |
| 8 | The tags on the facts | Labels | Machine and address: `AMBER`, with care. A member's number: `AMBER+STRICT`, only we see it, and `RED`, look here and send nowhere. | Lab 38 |
| 9 | The notebook of stories | Case key | Rule + machine + source, without the time. The same key in an open case means: a note, not a new file. | Lab 39 |
| 10 | Checklist and report | Report | Seven questions before closing. Then `casereport.py` writes the report, and leaves protected facts out. | Lab 40 |

### Lab 31: Made of cardboard

**The problem:** In one night, 76 of 400 alerts were worth a letter to the case desk. It's made of cardboard: it says "created" and forgets each letter in the same second. In the morning, nobody can say who looked at what, or what was decided.

**What does a real case desk need?** The answer: One file for each incident.

- **What we do:** Set up TheHive as the case desk. Put its two databases into a basement that only TheHive can reach.
- **Sounds right, but:** "It's all on our own computer, so everything can share one network." Then `payout-01`, the machine that gets attacked in our exercises, could knock at the shelves where every case lies. And those shelves have no password here.
- **Why:** An alert says "I saw something". A case says what happened, what we did and who decided. Whatever holds all your cases should be reachable by one service, and by nobody else.
- **How:** (1) One command wakes three services: first Cassandra, which keeps the files, and Elasticsearch, which finds them. Then TheHive, which shows them. (2) The databases get a network of their own, `case-db`, with no way in from outside. Only TheHive stands in both networks. (3) Change the factory password at once. It's `secret`, and it's printed in the manual.
- **How you know it works:** Knock from the normal network: both databases `closed`. From the basement: `open`. And whoever tries the factory password gets a `401`, "I don't know you".

```text
networks: [soc, case-db]
```

### Lab 32: Four people, two seats

**The problem:** Maja leads the team, Tomas works on cases all day, Priya watches at night, and Elin is responsible for security at the whole fund. Our licence has two seats: only two of them may **change** cases. Reading is free.

**Who gets the two seats?** The answer: Maja and Tomas.

- **What we do:** Write down what each person needs for their work. Then give out the smallest profile that covers it.
- **Sounds right, but:** "Tomas is reliable, so a few more rights do no harm." It isn't about trust. If somebody steals his password, they have every right that he has. A small badge makes a lost badge a nuisance, and not a disaster.
- **Why:** The other way round, rights pile up for years, and in the end nobody knows why somebody has them. With a table first, every badge has a reason.
- **How:** (1) Fill in the table in `docs/roles.md`: who, which profile, what they may and may not do. (2) Three profiles do the job: `org-admin` for Maja, `analyst` for Tomas, `read-only` for Priya and Elin. (3) n8n, the program that carries the alerts, gets an account of its own, type Service. It has no password and takes no seat.
- **How you know it works:** Tomas tries to create an account and gets a `403`. The message even names the missing right: `manageUser`.

```text
bash tools/hive-people.sh
```

### Lab 33: A good plan in a folder

**The problem:** Somebody is guessing passwords. You wrote a good runbook for that in Module 2, a plan for exactly this alert. It's in a folder, it's the middle of the night, and Priya has to remember that it exists.

**How does the right first question reach her?** The answer: As a form that's already in the case.

- **What we do:** Turn the runbook into a case template: six tasks, a severity, and labels that say how to treat the case.
- **Sounds right, but:** "If the tasks are good, make all six of them mandatory." Then people tick boxes just to get the case closed, and the list is worth nothing. Only one thing may never be missing: the decision.
- **Why:** The runbook explains why. The form makes sure that it happens, and that two people on two nights do the same.
- **How:** (1) Keep only tasks about which somebody can say "done". "Be careful" isn't a task. (2) Save the form as a file in Git, `credential-attack.json`, and load it with a script. (3) Its name is a promise. A program asks for the form by that name, and with one letter wrong it gets no case at all.
- **How you know it works:** Open a practice case, and six tasks are waiting. A red star marks the one with the decision.

```text
"mandatory": true
```

### Lab 34: Five to six

**The problem:** A law called DORA asks pension funds to report **major** incidents, quickly. So in every case somebody has to decide: major or not? It's five to six, the shift is nearly over, and there's one case left to close.

**How do you make sure that this question isn't forgotten?** The answer: The box stays empty, and an empty box keeps the case open.

- **What we do:** Give three questions a box of their own on every case, and make one of them mandatory.
- **Sounds right, but:** "People should answer in their own words." Soon you'd have "Major", "MAJOR", "major?" and "ask Elin", and nobody could count them. With a fixed list, TheHive refuses anything else.
- **Why:** If something mustn't be forgotten, don't remind people. Make the right way the only way out. And be sparing: with fifteen such boxes, people write "x".
- **How:** (1) Three boxes: the case number, whether members' data is involved, and the DORA class. (2) Behind each box stands what to do next, for example: "Major: tell Elin Strand at once." (3) Only the DORA class is mandatory, and it has two allowed answers.
- **How you know it works:** Try to close a case without it, and TheHive says: `Some mandatory custom fields are not set: dora-class`.

```text
"options": ["not major", "major"]
```

### Lab 35: Once by hand

**The problem:** Nine wrong passwords on the payout server. Soon a program should open cases like this one. But which part of the work may it have? You take the case yourself, from the first note to the signature, and watch what your hands do.

**Which of these steps could a program take over? Pick all.** The answer: Copy the title and the time; Enter machine, address and account.

- **What we do:** Work through one case by hand, and ask at every step: am I copying, or am I deciding?
- **Sounds right, but:** "Nobody got in, so I'll close it as a false positive." But the alert was right: somebody did try nine passwords. Close it like that, and your numbers will say that the rule cries wolf. One day somebody switches it off.
- **Why:** Teams that skip this often automate the wrong half. They get a robot that decides, and people who copy addresses.
- **How:** (1) Tomas takes the case. The attacked account is Maja's, and nobody investigates their own. (2) Enter each fact by itself, as an observable. A sentence can only be read, but an observable can be compared with other cases. (3) Leave a note in every task, even if it says "not needed". Then close with two separate answers: was the alert right, and was there any harm?
- **How you know it works:** The case is closed with a verdict, and in your report there's a line between what you copied and what you thought.

```text
Status: True positive   Impact: No
```

### Lab 36: n8n at the door

**The problem:** n8n, the messenger from Module 3, stands at the door of the case desk. It has an account, but no password. You could lend it Tomas's in ten seconds, and it would work.

**What do you give it?** The answer: A key of its own, for its own account.

- **What we do:** Make a key for n8n's account, tie it to one machine, and practise replacing it.
- **Sounds right, but:** "The key is safe inside n8n, so it may work for every address." Then one wrong address in one box is enough, and n8n shows your key to a stranger. With `allowedDomains`, there's a single door where it may be used.
- **Why:** Keys grow old because nobody dares to change them. If it takes ten seconds, you do it as soon as you have a doubt.
- **How:** (1) `thehive-key.sh` makes the key and puts it into `.env`. It never shows up on the screen, so it's in no screenshot either. The old key dies in the same second. (2) `n8n-secrets.sh` hands it to n8n, which may show it to the machine `thehive` and to no other. (3) Learn two numbers. `401`: I don't know you, so look at the key. `403`: I know you, but you may not, so look at the profile.
- **How you know it works:** TheHive says `hello, n8n@lindqvist.test, analyst`. Point the same key at another machine, and n8n says `Domain not allowed`.

```text
allowedDomains: "thehive"
```

### Lab 37: No answer

**The problem:** An alert comes in, and n8n tells TheHive to open a case. At this very moment the line goes dead. No answer. It's like ordering a pizza when the call breaks off in the middle: did they get it?

**What should n8n do now?** The answer: Look for the case first, then decide.

- **What we do:** Look first, then create. After any trouble on the line, start again with looking.
- **Sounds right, but:** "The answer has no case in it, so there's no case." Only if TheHive really answered. If it's asleep, you have no case in your hands either. "I don't know" isn't the same as "no".
- **Why:** Networks lose answers, and it always happens on a bad day. A program that recognises its own work may try as often as it likes.
- **How:** (1) Fill in the form from the alert, and give the case a tag with the alert's own number, `lq:…`. (2) Search for that tag. Open a case only if TheHive answered with `200` **and** the list is empty. (3) Bring the box for the DORA class along, and leave it empty: `"dora-class": null`.
- **How you know it works:** Deliver the same alert twice and count the cases. The answer is `1`.

```text
$json.statusCode === 200 && $json.body.length === 0
```

### Lab 38: A number that stays in the house

**The problem:** The facts from the alert belong in the case. But they aren't all alike. The name of a server is one thing. The number of a pension member is a real person. And soon helpers will move in that ask outside services about whatever they find in a case.

**Where do you write down that the member's number stays in the house?** The answer: On the number itself.

- **What we do:** Write every fact into the case by itself. Attach a label that says who may see it, and what may be done with it.
- **Sounds right, but:** "The first answer says `201`, so the facts are in." Three facts, three answers. Two may be fine and the third refused, and the case has a hole that nobody sees until the day it matters. So the worst answer counts.
- **Why:** A rule that isn't attached to the thing gets lost on the way. The best moment for the label is when the fact is written down. Nobody goes back and labels two thousand old ones.
- **How:** (1) TheHive has no type for accounts, so they become `other`, with the tag `account`. (2) TLP (Traffic Light Protocol) says who may **see** it: `AMBER` stays with us and those who need it, `AMBER+STRICT` stays inside our own house. PAP (Permissible Actions Protocol) says what you may **do**: `AMBER` allows careful checks, `RED` means look here, send nowhere. (3) A member's number gets `AMBER+STRICT` and `RED` (3 in the code), everything else `AMBER` twice (2 in the code). (4) If the case is there already, write them all the same: the first delivery may have broken off. TheHive refuses doubles.
- **How you know it works:** In the case about the member portal, three facts carry labels, and you notice the red one at once.

```text
pap: member ? 3 : 2,
```

### Lab 39: What belongs together?

**The problem:** You know this one from Lab 8: a report program with an old password. It knocks at the payout server all night. The post room lets one of these alerts through per hour, and each opens a case. Every case is correct, and nobody sees that they're all one.

**When does a new alert belong in a case that's already there?** The answer: When rule, machine and source match.

- **What we do:** Give every story a key. If an open case has the same key, add a note to it and leave everything else alone.
- **Sounds right, but:** "The repeat is more severe, so the program should raise the severity of the case." Perhaps an analyst has set it on purpose, and is writing in that case right now. The note says how severe the repeat was. What follows from it, a person decides.
- **Why:** A key is a decision about what belongs together. One ingredient too many, and the story falls to pieces. One too few, and two stories lie in one file.
- **How:** (1) Mix the key from rule, machine and source address. Whoever guesses tries many names, and it's still one story. Only if there's no address, take the account. (2) Look for an open case with this key. The repeat becomes a note, `Again: …`. If the case is closed, a new one opens, and a person decides again. (3) Two alerts of one story in the same second? The first one in the book (the post room's list of every alert it has seen) opens the case. The others look again every two seconds, until the first one is finished. If it was cut off, they wait in vain: after five tries they lie in the tray, where undelivered letters wait.
- **How you know it works:** We send only the failed logins on the payout server and the file updates. 59 get past the front door, and they become four cases. One has a note for one o'clock, two o'clock, three o'clock, always five seconds after the hour. That isn't a person.

```text
[alert.rule.id, alert.asset.name, who?.value ?? "nobody"].join("|")
```

### Lab 40: Nine files on the desk

**The problem:** Good morning! 76 of the 400 alerts were worth a letter, and they became nine cases. You start with the most serious one: at 02:29, the account `svc-payout` changed the payout file on `payout-01`. The program couldn't see that other cases belong to it, because they came from other rules.

**Which of these belong to the same story? Pick all.** The answer: 02:17, svc-payout on payout-01: wrong passwords; 02:20, svc-payout on payout-01: a login from an unknown address; 02:23, svc-payout on payout-01: administrator commands.

- **What we do:** Begin with the most serious case. Tie together what belongs together, decide, and let a tool write the report from the case.
- **Sounds right, but:** "I'll begin with the case that has 29 notes. That's where the most is going on." Loud isn't serious. Those were planned file updates. The changed payout file has no note at all, and it's the one that can't wait.
- **Why:** The program writes everything down and never gets tired. What's left for you is the part that needs a person: see that four are one, call somebody, and sign.
- **How:** (1) Open **Similar cases**. One shared fact is only the machine. Two are the machine **and** the account. (2) Link the cases by hand, and write down what you saw. Then call the people who have to know: Elin decides about the DORA class, and Jonas Lund looks after members' data. (3) Go through seven questions before you close. Then print the report, with your own case number instead of 85.
- **How you know it works:** The report tells twelve minutes of the night in four lines. Where a member's number would stand, it says `(protected, only visible in the case)`.

```text
uv run tools/casereport.py 85 --out reports/04-payout-break-in.md
```

## 🔌 One change

| What somebody does | What happens |
|---|---|
| **The line goes dead.** TheHive opens the case, but its answer gets lost. n8n doesn't know whether it worked. | **One story, one case.** No answer means "try again", and trying again begins with the question. This time the case is there, so nobody orders a second one. **What you see:** `200, and the list isn't empty` (Lab 37) |
| **The hour in the key.** A colleague adds the hour to the case key. "It worked so well at the front door!" The old password knocks all night. | **One story in several cases.** Every hour makes a new key. No error, nothing red, every single case correct. Only the rhythm is gone, and that was what gave the program away. **What you see:** `seven new cases, one title` (Lab 39) |
| **Only the first answer.** The delivery looks only at the first answer again. Now TheHive takes two facts and refuses the third. | **A case with a silent hole.** The first answer was fine, so the delivery is happy. With the worst answer, the letter would lie in the tray, and somebody would look. **What you see:** `201, and the account is missing` (Lab 38) |
| **One letter in a name.** The program asks for the form `credential-atack`, with one t too few. | **No case. It waits in the tray.** TheHive doesn't open the case without a form, it opens none at all. The tray from Module 3 keeps the alert, with the reason on it. **What you see:** `404  CaseTemplate not found` (Labs 33 and 37) |
| **Who was first?** The queue, one after the other, is gone. Two alerts of one new story arrive in the same second. | **One story in several cases.** Both look, both find nothing, and both open a case. TheHive doesn't merge them by itself. **What you see:** `two cases, the same lq-key` (Lab 39) |
| **A new key, and no word.** On Monday somebody renews n8n's key directly in TheHive, and tells nobody. An alert comes in. | **No case. It waits in the tray.** The old key died at once. Waiting doesn't help against a `401`, so the letter goes into the tray. Make the key, hand it out, send the tray again. **What you see:** `401  Authentication failure` (Labs 36 and 37) |
| **The empty box.** The program no longer brings `"dora-class": null` along. A case without a form opens, and somebody closes it at five to six. | **A case with a silent hole.** A box that isn't on the case can't stop anybody. Nobody was asked, so nobody notices. An empty box is a question. A missing box is silence. **What you see:** `closed, and no DORA class` (Labs 34 and 37) |

## 🧩 Your turn: at the desk

1. **Right in the middle.** You're working on the break-in: `svc-payout`, `payout-01`, from 02:17 to 02:29. A colleague finds one more wrong password on `payout-01`, at 02:24. "That's **in the middle** of it. It must belong to the break-in!" **What do you look at first?**

<details><summary>One way to answer</summary>

Which facts they share. You find: The account is `svc-report`, and the address is `192.0.2.30`, one of our own. There's an open case with this key, and it has notes from every hour of the night. *What do you do with it?* Leave it alone, and write down why. "At the same time" isn't yet "together". Keeping two stories apart is as much work as joining them. (Labs 39 and 40)

</details>

2. **"The rest is clear".** Tomas goes home in the evening, and Maja takes over an open case. In the task he has left one sentence: "Had a look, seems odd, asked the payout team. The rest is clear." **What can Maja not find anywhere in the case?**

<details><summary>One way to answer</summary>

What Tomas saw, and what's still open. You find: Maja calls him. He saw two administrator commands, at 02:23 and at 02:24, and asked whether they were planned. Nobody has answered so far. *How should it have been written, so that she needn't call?* "02:23 and 02:24: two administrator commands. Asked the payout team. No answer yet". The program hands over the facts. A person hands over what they saw, what they did and what's still open. (Labs 35 and 40)

</details>

3. **Only one story is stuck.** Since half past three, every alert about the file updates on `files-01` ends up in the tray after five tries. Alerts about other stories become cases as always. **Where do you look?**

<details><summary>One way to answer</summary>

In the book: who's ahead of them? You find: In `lq_seen`, the oldest line with the same `case_key` still says `accepted`. It's from 03:28. At 03:28 somebody restarted n8n. *What happened, and what helps?* The first one was cut off, and the others wait for it. Set it to `dead`. First ask who's affected and who isn't. That often tells you where the fault can't be. (Lab 39)

</details>

4. **Seven alerts too few?** Priya compares. Wazuh, the detective, wrote down **eight** wrong passwords from `203.0.113.45`, all between 02:17 and 02:20. Your case about them has **no** note. "Did we lose seven alerts?" For this one you need something from Module 3. **Where do you find the answer?**

<details><summary>One way to answer</summary>

In the book of the post room. You find: The book has one line for these alerts. It says `delivered`, and `seen_count` is `8`. *Who dealt with the seven others?* The front door. It lets one through per hour. The number eight isn't lost, it's just in another place. Good that you looked before you wrote it into a report. (Labs 27 and 39)

</details>

5. **Monday morning at the help desk.** This one isn't from any lab. You're helping out at the help desk of a school, and by nine o'clock there are **five messages**: ① 08:05, room 12: the printer doesn't print. ② 08:15, the office: the printer doesn't print. ③ 08:20, a teacher got a mail: "Your mailbox is full, sign in here". ④ 08:40, a teacher can't sign in, the password is suddenly wrong. ⑤ 08:50, a parent: the school's website is slow. **How many stories are these? For each pair you'd join: which one question do you ask before you do it? And what do you write for the colleague who takes over at ten?**

<details><summary>One way to answer</summary>

**① and ②, perhaps one story.** The question: is it the same printer? "Doesn't print" is only the same complaint. The same printer would be a shared fact. **③ and ④, perhaps one story, and the most serious one.** The question: is it the same teacher, and did they sign in there? If so, somebody else may have the password now. **⑤ stays alone for now.** The same morning isn't a shared fact. **For the colleague:** "Teacher from ④ called at 08:45, no answer yet. Please ask about the mail **before** you set a new password. Printer: waiting for the room number. Website: not looked at." **The price:** join too early, and you overlook something. Join too late, and two people do the same work.

</details>

## 💬 Three people have a question

6. **Jonas Lund, data protection:** Your program writes the number of a member into a case. How do I know that it doesn't turn up in some report?

<details><summary>One way to answer</summary>

The number gets its label at the moment it's written down: only our own people may see it, and nobody may send it anywhere. The report tool reads that label and writes "protected" instead. If somebody types such a number into a note, a second net covers it. It only knows the shape of our numbers, though. A name would get through, so a person reads every report before it goes out. (Labs 38 and 40)

</details>

7. **Elin, security at the whole fund:** I see four cases with the class "major". Did we have four major incidents last night?

<details><summary>One way to answer</summary>

One. It was one break-in, and it set off four different rules, so four cases opened. A person saw that they share the machine and the account, and linked them. The damage and the report are in the main case, and the other three say that they're part of it. So we report one. (Lab 40)

</details>

8. **Maja, who leads the team:** The program knows so much by now. Why doesn't it close the harmless cases by itself?

<details><summary>One way to answer</summary>

Because closing is a decision, and a decision needs a name. The program copies the facts, brings repeats together and leaves the verdict open. Harmless is something you only know when you've looked: the nine wrong passwords looked like an attack, and they were our own exercise. (Labs 35, 37 and 40)

</details>

## ⌨️ Commands you used

Always from `~/lindqvist-soc`.

| Command | What it does |
|---|---|
| `docker compose --profile case --profile soar up -d --wait` | Opens the case desk and the post room; TheHive needs about two minutes |
| `bash tools/hive-people.sh` | Creates the accounts of Tomas, Priya, Elin and n8n, and sets the four people's passwords from `.env` again. The organisation and Maja come first, by hand |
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
| TLP, PAP | Two traffic lights: who may see a fact, and what may be done with it |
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

1. **"How do you keep one incident from becoming fifty tickets?"** "With a key that describes the story: rule, machine, source, no time. Repeats become notes in the open case. In my test night, 76 of 400 alerts were worth a letter to the case desk, and they became nine cases." (Labs 39, 40)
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
