# Module 9 Cheat Sheet: Security Hardening, Governance, Reliability, and Observability

[![The hall of a house. At the back, from left to right: a front door with a porter in a cap, a key cabinet with labelled hooks, a wall with seven smoke detectors, the lowest one with a red telephone below it, and an electricity meter. In front of the meter, an auditor with glasses stands at a lectern with a checklist. Further forward: a referee with a whistle behind a desk with a rule book, a shelf with archive boxes that carry a number of days, and an open parachute above a crate with a stopwatch.](maps/module-09.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-09.html)

Your SOC has moved into a proper house. 🏠 Every key hangs on its own hook, a porter opens the front door, and a referee has the last word before anything gets blocked. Smoke detectors listen at night, the meter in the cellar counts, the archive knows what may go, and the parachute has really been opened. When an auditor rings the bell, you put the kettle on.

[← Module 8](module-08.md) · [Interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-09.html) · [PDF](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/Module%209%20Cheat%20Sheet.pdf) · [All modules](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/index.html) · [Module 10 →](module-10.md)

## 🧱 How we built it

This part gives away what you find out in Labs 81 to 90, so it's nicer afterwards. Your times and numbers will be a little different.

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The porter at the front door | Caddy | People reach n8n, the post room for alerts, through `https://n8n.localhost`. He puts a lock on the line (TLS), renews his ID card by himself, and keeps `/metrics`, n8n's counters, in the house. | Labs 83, 84 |
| 2 | The key cabinet | The keys | One list says who has which key at five desks. A second page knows all 38 secrets: what each opens, who looks after it, and when it's due. Never a value. | Labs 81, 82 |
| 3 | The smoke detectors | Uptime Kuma | Six of them ask, once a minute. The seventh waits for a call from n8n, and rings when it's quiet for three minutes. | Lab 86 |
| 4 | The electricity meter | Prometheus | Reads n8n's counters every 15 seconds. Good for trends, wrong for exact numbers. Always ask how much a counter has grown. | Lab 87 |
| 5 | The referee with the rule book | OPA | Says yes or no to every block. Six things have to be true. No answer counts as a no, and each decision gets a number. | Lab 85 |
| 6 | The archive boxes | Retention | Ten kinds of records, each with a period and a reason. Finished reports get a fingerprint that notices one changed word. | Lab 88 |
| 7 | The parachute | Backup and restore | A cold copy, made while the service sleeps. Unpacked in a house without doors, with one good question and a stopwatch. A copy without its key is worthless. | Lab 89 |
| 8 | The auditor at the lectern | The evidence pack | Eight questions, and an answer to each that anybody can run again. Below them stand five points that aren't good yet. | Lab 90 |

### Lab 81: Oh, a few people

**The problem:** Somebody asks at the door, "Who's got a key to this place?" The cabinet from Module 1 holds your passwords, but nobody has ever written down who may open which desk. There are five: Wazuh, the detective who sends the alerts. n8n, the post room that carries them on. TheHive, where the cases lie. Cortex, the laboratory that looks things up. And MISP, the noticeboard you share with other pension funds. You write a table of who may do what at each one. That takes an hour.

**In a month, the table is wrong. How do you find out?** The answer: A program asks each desk who has a key there, and compares the answers with your table.

- **What we do:** Write down who has which right at each desk, as a list that a program can read. Then ask the desks who really has a key, and put the two next to each other.
- **Sounds right, but:** "One login for the whole team is easier to look after." The whole team used to open the AI's drafts with one password and then pick a name from a list. With one click, Tomas could have been Maja. So nobody could prove who had approved a draft.
- **Why:** A right that nobody remembers is still a right. It opens the door for whoever finds it.
- **How:** (1) `policies/people.json` says for each desk: this login, this person, this right. Machines such as n8n are on it, too. (2) `make rights` asks every desk that's awake for its accounts, and compares them with that list. (3) Each difference becomes one sentence: a key that isn't on the list, a name without a key, or the wrong kind of key. The list changes first, the desk second.
- **How you know it works:** Give somebody a key "just for today", without writing it down. The next run says `helper@lindqvist.test has a key (read-only), but isn't on our list`.

```text
make rights
```

### Lab 82: A copy that might be out there

**The problem:** n8n opens cases at TheHive, the case desk, with a key: a long secret text. Perhaps somebody has copied it, perhaps not. You make a new one, hand it to n8n, and the next alert becomes a case. Everything works.

**What do you still want to see before you tick it off?** The answer: The old key at the same door, and TheHive turning it away.

- **What we do:** Give all secrets one page: what each one opens, who looks after it, how often it changes, and how. Never the secret itself. Then change one of them while everything is running.
- **Sounds right, but:** "I've put the new password into the settings file, so it's changed." With MISP's database, that password only counts on the very first start. You change the file, and the database goes on opening for the old one and refuses the new one.
- **Why:** A secret that nobody can change calmly doesn't get changed. With a page and a script, it's ten quiet minutes.
- **How:** (1) `tools/thehive-key.sh` asks TheHive for a new key. An account there has only one, so the old one dies at that moment. (2) `tools/n8n-secrets.sh` hands the new one to n8n. Alerts that arrive in between fail with `401`, which means "I don't know you", and wait in the tray for stuck letters. (3) `tools/replay_dlq.py --send` sends the letters from the tray once more.
- **How you know it works:** Knock with both keys. The old one gets `401`, the new one `200`, which means "come in".

```text
uv run python tools/inventory.py
```

### Lab 83: Who comes in at the front?

**The problem:** The post room n8n has a web page, opened with plain http. When Maja logs in, a line travels along: `email=maja&password=only-an-example`. Everybody on the way can read it like a postcard. So the house gets a front door with a porter, the program Caddy. He puts a lock on the line, called TLS, and brings each visitor to the right room.

**Whom does the plan send through the front door? Tick them.** The answer: Tomas, who opens n8n in the browser; Maja, who clicks a link in a mail to look at a draft.

- **What we do:** Decide on paper who comes in where, before anything is switched on. People through the front door, programs along the corridor, and some rooms get no door to the street at all.
- **Sounds right, but:** "The porter's program says `Valid configuration`. So the plan is right." Take out the line that shuts `/metrics`, and it still says `Valid configuration`. Valid means: I can read this. It doesn't mean: this is what you wanted.
- **Why:** One door can be guarded. Ten doors can only be hoped for.
- **How:** (1) `docs/front-door.md` lists every door: who knocks, at which address, and whether they go past the porter. (2) The porter gets a sheet of rules, the `Caddyfile`: end the lock here, say `404` (no such page) to `/metrics`, pass everything else on to n8n. (3) A test compares each open door of the project with the list. A door that isn't on it makes the test fail.
- **How you know it works:** Delete the line for `/metrics`. Caddy is happy, and your test is not.

```text
docs/front-door.md
```

### Lab 84: A card from a club nobody knows

**The problem:** The porter is on duty at `https://n8n.localhost`. You knock with `curl`, a small program that opens web addresses, and it refuses: `unable to get local issuer certificate`. The porter has shown a certificate, his ID card. But it was signed by an office, a certificate authority (CA), that your own house founded a minute ago, and your computer has never heard of it.

**What do you do?** The answer: Give `curl` the office's public card for this one call, and leave the office's signing key where it is.

- **What we do:** Start the porter with as few rights as possible, show your computer the public card of your own office, and let the links in the mails point to the new address.
- **Sounds right, but:** "Now there's a safe address, so everybody uses it, the programs too." Inside a container, `localhost` means the container itself. A program that calls `https://n8n.localhost` rings at its own door and hears `Connection refused`.
- **Why:** A lock on the line is worth little if you don't know who's holding the other end.
- **How:** (1) Caddy founds a small office of its own and signs its certificate there. It's valid for 12 hours, and he renews it by himself. (2) You fetch the public card, `caddy-root.crt`, and give it to `curl`. The signing key never leaves its volume, Caddy's own storage. (3) People use `https://n8n.localhost`. Programs in the house go on using n8n's service name.
- **How you know it works:** n8n answers `{"status":"ok"}` through the locked line, and `/metrics` answers `404`.

```text
curl --cacert caddy-root.crt https://n8n.localhost/healthz
```

### Lab 85: Line 21

**The problem:** Your SOC can put an address on a blocklist. (For practice, that's a text file which no firewall reads.) Maja, who leads the team, or Elin, who's responsible for security, has to approve it. That rule is hidden in line 21 of a Python file. Elin can't read Python. So the rules get a book of their own, and a referee who reads it: the program OPA.

**Which sentence should stand at the very top of the book?** The answer: "The answer is no, unless everything below is true."

- **What we do:** Write the house rules in a language of their own, Rego, give them tests, and let the service that keeps the blocklist ask before every single change.
- **Sounds right, but:** "The referee answered and didn't complain. So we go on." Write `responce` instead of `response` in his address. He still answers politely, with nothing but a number for the decision. The question must be "Did he say yes?", not "Did he complain?"
- **Why:** A rule that people can read can be discussed. A rule that has tests can be changed without fear.
- **How:** (1) The service hands over a note: what, which address, which case, who asks, who has approved. (2) The book starts with no. A yes needs six things: a known action, one address from the practice network `203.0.113.0/24`, a case number, an approval from the short list (Maja or Elin), somebody who asks, and two different people for asking and approving. (3) Only a clear `allow: true` counts. A strange answer changes nothing, and neither does silence. You know that from the tray in Module 7: silence is a no. Each decision gets a number, and that number goes into the audit, the diary of all blocks.
- **How you know it works:** Six tests, `PASS: 6/6`. And a request without an approval comes back with a sentence that Elin understands: `nobody from the short list has approved it`.

```text
make policy
```

### Lab 86: A very quiet night

**The problem:** No alerts, no mails, no calls. You know the doubt from Module 2: is the detective quiet, or deaf? This time it's about the whole house. It has more than twenty containers, and each of them can stop without a word.

**n8n is up, but its workflows no longer run. What tells you first?** The answer: A call that a real workflow makes every minute, as soon as it stays away.

- **What we do:** Hang up seven smoke detectors with the program Uptime Kuma. Six of them ask a service every minute. The seventh waits to be called.
- **Sounds right, but:** "Leave the detectors on for desks that are asleep. Red is at least honest." TheHive sleeps on a small computer when nobody needs it. If its detector is red every evening, everybody learns to look away, and one day it's a real fire. Pause it instead.
- **Why:** Six good questions still leave out the one that you didn't think of. A missing sign of life covers causes you've never heard of.
- **How:** (1) Six detectors knock every minute: is n8n ready, does the porter open, does the mailbox answer, and so on. (2) A tiny workflow, `lq-heartbeat`, calls the seventh detector every minute. (3) If that call stays away for 180 seconds, the seventh turns red.
- **How you know it works:** Switch off `lq-heartbeat`. Docker says healthy, n8n says ready, and every other detector that's awake is green. Three minutes later, the seventh says `No heartbeat in the time window`.

```text
docker compose --profile ops up -d --wait
```

### Lab 87: 57 or 53?

**The problem:** The program Prometheus visits n8n every 15 seconds, reads its counters and writes them down, like somebody who reads an electricity meter. For ten busy minutes, it says that 53.03 alerts were accepted. The book, the post room's own list of every alert it has seen, says 57.

**Tomas needs one number for a report. Which one do you give?** The answer: 57, because the book counts and the meter estimates.

- **What we do:** Let Prometheus read the counters that n8n already has, and write down five questions. Next to each one stands what you'd do with the answer. The first: "Is anything coming in at all?" If it's 0 for an hour during the day, you check the messenger who brings the alerts.
- **Sounds right, but:** "The counter says 0. So nothing has come in." A counter lives in n8n's memory. After a restart, it begins at 0 again, however busy the day was. So never read the counter, ask how much it has grown. The meter knows about restarts.
- **Why:** A number that nobody acts on is decoration. And a number that's nearly right does harm where somebody needs an exact one.
- **How:** (1) n8n keeps counters that only go up. Prometheus writes them down every 15 seconds, with the time. (2) `increase` compares the first reading with the last one, and estimates what happened at the edges. That's how 57 becomes 53.03. (3) For exact numbers, count in the book and in the tray. For "more than usual?", ask the meter.
- **How you know it works:** Restart n8n in the middle. The counter is gone (`Empty query result`), but the growth over the last ten minutes is still there, at about 56. That's an estimate again, but it isn't 0.

```text
docs/questions-to-the-meter.md
```

### Lab 88: The shoebox

**The problem:** Everything the SOC has ever written down lies in one big shoebox, and nobody has decided what may go. Tomas, who solves the hard cases, wants to keep everything as long as possible: attackers are often noticed late. Jonas, who looks after data protection, wants to keep everything as short as possible: there are names in it. Both are right, and both wait for you.

**Your plan says: an alert can be searched for 90 days, and a packed copy of it lies in the cellar for 365. Is that a mistake?** The answer: No. One is for searching, the other for proving, so each has its own period.

- **What we do:** Make one plan with ten kinds of records. Each gets a purpose, a period and a reason. For finished reports, take a fingerprint as well.
- **Sounds right, but:** "The rule is set to 90 days. So old alerts disappear from now on." Wazuh puts the alerts of each day on a pile of their own. The new rule only counted for piles that begin tomorrow. The ones that were already there needed a second command, and nobody would have noticed for three months.
- **Why:** "To be on the safe side" isn't a reason. What you've thrown away on time can't be stolen, and what you've kept with a reason can be explained.
- **How:** (1) `policies/retention.json` holds the ten periods, from one day for a draft that nobody has decided about to five years for a case. A test compares them with the settings of the programs. (2) Before you switch a rule on, look at what it would delete. (3) `tools/evidence_index.py` calculates a fingerprint of every finished report: a long number that changes with each letter. It's written down with the date, and later calculated once more.
- **How you know it works:** Change one word in an old report, from No to Yes. The next check says that the report has `changed since` the day of its fingerprint.

```text
uv run python tools/evidence_index.py
```

### Lab 89: A file called backup

**The problem:** Every night, a copy of n8n is made: its workflows, its secrets, its memory. The file is there, it's big, and it has a sensible name. Nobody has ever opened it.

**What do you want to see before you rely on it? Tick it.** The answer: The unpacked copy has the same 8 workflows; The unpacked copy can read one of its own secrets; How long all of it takes, on a stopwatch.

- **What we do:** Put the service to sleep, copy it, wake it up. Then unpack the copy in a house without doors, ask it a few questions, and stop the time.
- **Sounds right, but:** "Put the file with the passwords into the copy, too. Then everything's together." Then whoever finds the copy has the key to it as well. The key for n8n's secrets lies somewhere else, with Elin.
- **Why:** A copy that you've never opened is a hope. Nobody packs a parachute and then says, "It'll be fine."
- **How:** (1) `tools/backup.sh` puts the service to sleep first. A running program still has half of its work in its head. (2) `tools/restore-drill.sh` unpacks the copy into a second house: no ports, no way out, volumes of its own. The key comes from outside. (3) Count what's there, try a secret, and write the time next to the promise: how much we may lose (RPO), and how long until it runs again (RTO).
- **How you know it works:** n8n was running again after 4 minutes and 17 seconds, so one hour is a promise that you can keep, even on a bad day when somebody has to notice it first. In TheHive's copy there were 11 of 12 cases: the twelfth was opened after the copy was made.

```text
bash tools/backup.sh n8n
```

### Lab 90: Somebody who believes nothing

**The problem:** "Good morning, I'm from the audit." An auditor checks for a living whether things really are the way people say. They have a notebook and eight questions. Number four: "Who decides whether an address gets blocked?"

**What do you show them?** The answer: A request without an approval, while they watch.

- **What we do:** Answer eight questions with things that run. Send a busy night of 400 alerts through the new front door. And write down, without being asked, what isn't good yet.
- **Sounds right, but:** "Don't mention the gaps unless they ask." If the seller of a used car tells you about the loose mirror, you believe them about the engine. If you find the mirror yourself, you believe nothing any more.
- **Why:** Evidence is something that others can run again. Everything else is a story about yourself.
- **How:** (1) `reports/09-operations.md` has a line for each question: our proof, and the command to run it again. (2) The night of 400 alerts that you invented in Module 1 comes once more, this time through the porter: 309 accepted, 85 duplicates, 6 refused because their form was wrong. As in the last modules, 9 cases. (3) Five open points stand below.
- **How you know it works:** Somebody secretly stops one service. The detectors told us which one in less than a minute and a half. What the auditor really wanted to hear came after that: what it means for the alerts that are coming in right now.

```text
reports/09-operations.md
```

## 🔌 The worst day

| What somebody does | What happens |
|---|---|
| **The porter is ill.** Caddy, the porter at the front door, has stopped. Nobody can open `https://n8n.localhost`. Alerts are coming in. What happens to **the alerts**? | **The work goes on.** People stand outside and have to wait. But Wazuh's messenger doesn't use the front door, it takes the corridor behind it. So the alerts still become cases. **What you see:** `front door: red, the others: green` (Lab 90) |
| **One key too early.** You've made a new key for TheHive, the case desk. The phone rings, and you forget to hand it to n8n, the post room. Twenty minutes later, an alert arrives. | **Work piles up, but none is lost.** The door of the post room still takes the alert in. Only the way to the case desk is shut, because the old key is dead. So the alert waits in the tray for stuck letters until you hand over the key and send it once more. **What you see:** `[deliver]  the case desk answered 401` (Lab 82) |
| **Friendly, but idle.** The workflow `lq-heartbeat` has been switched off by mistake. n8n itself is running, its page opens, and Docker calls it healthy. | **The telephone rings.** Six detectors ask, and they get friendly answers. The seventh doesn't ask. It waits for a call every minute, and after three minutes without one, it rings. **What you see:** `No heartbeat in the time window` (Lab 86) |
| **No electricity.** Somebody trips over the cable, and the whole computer goes off: n8n, TheHive, the seven detectors, all of it. It's Saturday evening. | **Nobody notices anything.** The detectors hang in the same house as everything they watch. If the house goes dark, they go dark, too. In a real SOC, a second watcher lives somewhere else. It's one of the open points in your report. **What you see:** `nothing at all` (Labs 86, 90) |
| **The disk, at noon.** n8n is copied every night at two. Today at noon, its disk dies. You unpack last night's copy, and it opens without any trouble. | **Something is gone for good.** The parachute opens. But it was packed at two, and what n8n wrote down in the ten hours after that isn't in it. If that's too much, copy more often. Unpacking faster doesn't bring it back. **What you see:** `backup: 02:00, disk: 12:00` (Lab 89) |
| **The missing envelope.** The copy is fresh and complete. Only the envelope from Elin's safe is missing, with n8n's encryption key. So you start the copy with a brand-new key. | **Something is gone for good.** All secrets in the copy were locked with the old key. Without it, nobody can read them, not even you. That's why it lies in another place, and why somebody has to know where. **What you see:** `Mismatching encryption keys` (Labs 82, 89) |

## 🧩 Your turn: how would you know?

1. **The laptop on the train.** A laptop was left on a train yesterday. On it was `MISP_N8N_KEY`, the key with which n8n reads MISP, the noticeboard you share with other funds. MISP allows an account two keys at the same time. A colleague suggests, "First the new key, then hand it over, and then delete the old one. That way, nobody has to wait." **Do you do it like that?**

<details><summary>One way to answer</summary>

No. The old key dies first, even if n8n has to wait for the new one. You find: You delete the old key at 09:10. n8n gets the new one at 09:16. *What's the honest price of your decision?* For six minutes, n8n asked the noticeboard in vain, and we write that down. Overlap is for ordinary days, a clean cut is for bad ones. Both have a price. Choose it, and say it. (Lab 82)

</details>

2. **All green, and yet.** All seven detectors have been green for a whole week. Then Priya, on the night shift, finds an alert in Wazuh, marked `high`, that isn't in any case. It isn't in the tray for stuck letters, either. **Have the detectors failed?**

<details><summary>One way to answer</summary>

No. They were asked about services, and nobody asked about this alert. You find: Back in Module 3, you built a tool for exactly this worry. *What did it do, and why does it find what the detectors can't see?* It counted what Wazuh had written and what the post room had in its book, and compared the two. Ask "Are you working?" and count "Has everything arrived?". You need both, because each of them misses something. (Labs 30, 86)

</details>

3. **A shortcut in the rule book.** Tomas waited eleven minutes for an approval last week. Now there's a suggestion for the house rules: `allow if input.urgent == true`. In this book, every `allow if` is one more way to a yes. **Tomas asks for `192.0.2.30`, one of your own machines, and marks it as urgent. Nobody has approved it. What does the rule book say?**

<details><summary>One way to answer</summary>

Yes, because the new way only asks for one single word. You find: You try it, and the machine isn't blocked after all: `that's one of our own machines`. The service has a small lock of its own, and it checks the address before it opens the book. *"See, nothing can happen", says a colleague. What do you answer?* "Not with this address. Try `203.0.113.45`". A second lock saves you from one kind of mistake. It isn't a reason to make the first one weaker. (Lab 85)

</details>

4. **Elin wants less.** n8n is copied every night at two. Elin, who's responsible for security, reads your report and says, "If the disk dies in the evening, we lose nearly a whole day. That's too much for me." **Which offer really helps with that?**

<details><summary>One way to answer</summary>

Making the next copy sooner, so that less work piles up in between. You find: For each copy, the service has to go to sleep for a moment. With TheHive, three more programs go to sleep with it. *So every copy costs a little sleep. What do you bring to Elin?* Two offers, each with its price: hours that may be lost, minutes of sleep. How much may we lose, and how long may it take? These are two questions with two answers, and neither is a technical one. (Lab 89)

</details>

5. **The rowing club.** A small rowing club. The boathouse has a lock with a number code. It's been the same for four years, and it's easy to remember. Whoever goes out on the lake writes their name and the time in a book by the door. The list of members is on the treasurer's laptop. Every Sunday, they make a copy of it, on a stick that lies in the same bag. The club asks you, "What should we do before the worst day comes?" **Which day would be the worst one, in your opinion? What would you change by Saturday? And how would you prove that it works?**

<details><summary>One way to answer</summary>

**First, the lake.** The worst day is a boat that doesn't come back, and nobody notices. The book only tells you when somebody went out. So whoever comes back signs again, and the last one to leave looks for a line that's still open. Whoever goes out alone tells somebody on land when to expect them. The missing entry is the alarm. To prove it: one evening, somebody leaves their line open on purpose. Does the phone ring? **Then the code.** After four years, former members know it, and so do their friends. Change it, and tell the people who row today. To prove it: type the old number. The door has to stay shut. **Then the stick.** If the bag is gone, both are gone. It belongs in another house, locked away and with a password. To prove it: open it on a second computer of the club's board, look for three names, and leave no copy behind. Did you begin with the code? That's fine, too, if you've said what it costs: until next week, nobody notices a missing boat.

</details>

## 💬 Explain it: three people at the door

6. **Elin, responsible for security:** A colleague's last day was yesterday. Can they still get in anywhere?

<details><summary>One way to answer</summary>

"I've locked their account at each desk where they had one, and then I let the program ask the desks and compare the answers with our list. Nobody's deleted, because their name still stands in old cases. And there's one gap I have to tell you about: at Wazuh, we all still use the same account. So its password gets changed today." (Lab 81)

</details>

7. **A new colleague, in a hurry:** The referee has crashed. Can't we block without him, just this once?

<details><summary>One way to answer</summary>

"No, and that's on purpose. If a crash meant yes, somebody would only have to make him crash. Let's wake him up, that takes a minute. Until then nothing gets blocked and nothing gets unblocked, and an old entry ends by itself after 24 hours." (Lab 85)

</details>

8. **Jonas, data protection:** Why don't you simply keep everything? Disks are cheap.

<details><summary>One way to answer</summary>

"Because there are people in it. Each record stays as long as its purpose needs it, and the reason stands next to the number. Drafts that nobody has decided about go after a day, cases stay for five years. And in the backups, everything lives 30 days longer. That's written down, too." (Lab 88)

</details>

## ⌨️ Commands you used

Always from `~/lindqvist-soc`.

| Command | What it does |
|---|---|
| `docker compose --profile soar --profile ops up -d --wait` | Wakes n8n, the porter, the detectors and the meter |
| `make rights` | Compares the list of keys with every desk that's awake |
| `uv run python tools/inventory.py` | Which secrets are due? |
| `bash tools/thehive-key.sh` | Makes a new key for n8n at TheHive. The old one is dead at once |
| `bash tools/n8n-secrets.sh` | Hands n8n its keys. Always after the line above |
| `uv run tools/replay_dlq.py --send` | Sends letters from the tray once more |
| `make policy` | Checks the house rules and their six tests |
| `uv run python tools/evidence_index.py` | Has anybody changed a report? |
| `bash tools/backup.sh n8n` | A cold copy, made while n8n sleeps for a moment. The same with `thehive` |
| `bash tools/restore-drill.sh backups/NAME` | Tries a copy out in the house without doors |
| `bash tools/restore-drill.sh clean` | Deletes the practice house and its volumes, nothing else |

## 🔑 Key words

| Word | Meaning |
|---|---|
| RBAC | rights belong to a role, and people get the role |
| Rotation | changing a secret regularly, and proving that the old one is dead |
| TLS | the lock on the line: nobody can read along, and you know who's answering |
| Certificate authority (CA) | an office that signs digital ID cards. Your computer has a list of offices it believes |
| Reverse proxy | the porter: takes every visitor and passes them on to the right room |
| Policy as code | house rules that a program can check, with tests |
| Fail closed | when in doubt, the answer is no |
| Dead-man's switch | an alarm that rings when a sign of life stays away |
| Retention | how long something is kept, and why |
| RPO, RTO | how much we may lose, and how long until it's running again |

## 🩺 Common errors and their fixes

| You see | Why | Fix |
|---|---|---|
| alerts in the tray say `the case desk answered 401` | n8n still has the old key | `bash tools/n8n-secrets.sh`, then `uv run tools/replay_dlq.py --send` (Lab 82) |
| every block is refused with `the house rules don't answer` | OPA is asleep | `docker compose --profile enrich up -d --wait` (Lab 85) |
| Uptime Kuma says `getaddrinfo ENOTFOUND` | the service is asleep, or the name is wrong | Start the service, or pause its monitor (Lab 86) |
| `a workflow ran` stays red | `lq-heartbeat` isn't published, or the number is wrong | `uv run python tools/workflows.py restore lq-heartbeat`. Wrong number? Copy it from Kuma into the table `lq_settings` once more (Lab 86) |
| a red test says a report isn't unchanged | somebody has edited a finished report | Look at `git diff reports/` first. If it was on purpose, use `tools/evidence_index.py add` (Lab 88) |

## 💼 Interview questions

1. **"How do you rotate a key while the system is running?"** "I write down who uses it, change it, hand it out, and send whatever got stuck in between once more. Then comes the step that many people forget: I try the old key, and I want to see a 401. Without that, I only know that there's a new one." (Lab 82)
2. **"Your monitoring is all green. What could still be broken?"** "Everything that nobody asks about. A service can be healthy and do nothing. That's why one of my monitors waits for a sign of life from a real workflow. If it's quiet for three minutes, it rings." (Lab 86)
3. **"Do you have backups?"** "I'd rather tell you about the last restore. We unpack the copy in an isolated place, count the workflows, check that it can read its secrets, and stop the clock. And the encryption key lives somewhere else, because a copy without it is worthless." (Lab 89)

## 🔑 What you built, lab by lab

| Lab | What you added |
|---|---|
| 81 | One list of keys for five desks |
| 82 | All secrets on one page, and one of them changed |
| 83 | The plan for one front door |
| 84 | The porter opens, with TLS |
| 85 | House rules in Rego, with six tests |
| 86 | Detectors, and one that rings when it's quiet |
| 87 | A meter, and five good questions |
| 88 | Ten periods with reasons, and fingerprints |
| 89 | Two restore drills with a stopwatch |
| 90 | Milestone: eight questions, eight answers |

## 📁 Your project folder

| Folder | What is in it |
|---|---|
| `policies/` | people, house rules, retention |
| `docs/rbac-matrix.md` | who has which key |
| `docs/secrets-inventory.md` | 38 secrets, and not one value |
| `docs/front-door.md` | who comes in where |
| `docs/monitors.md, restore-drill.md` | the detectors, and the measured times |
| `evidence/index.json` | fingerprints of the reports |
| `compose/restore.yaml` | the house without doors |

Fell behind, or something got tangled? No stress: [snapshot lab-90 on GitHub](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-90).

## 👉 Next: Module 10, Sovereign Deployment, Decentralized Research, Review Board & Capstone

The house stands. But whom does it depend on? Module 10 is about licences, borders and independence, and it ends with your biggest night.
