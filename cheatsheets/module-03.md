# Module 3 Cheat Sheet: n8n SOAR-Style Orchestration and Alert Contracts

[![A post room. On the left a door with a letter slot and a bell. In the middle two desks: a clerk who fills in a form, and a front desk with a stamp and a list of rules. In front an open book on a stand and a tray with dead letters. On the wall a shelf with five pigeonholes and a clock. On the right a messenger with a bag, next to the door of the case desk. In front on the left a safe, its key on a separate hook. On the wall a framed drawing. In front on the right a pair of scales.](maps/module-03.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-03.html)

Ten labs, ten problems, and one idea for each. 📨 The room starts empty. Every time something goes wrong, you decide what to do about it, and that's how the post room grows. You don't need the video for this, and you don't need to remember the labs.

[← Module 2](module-02.md) · [Interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-03.html) · [PDF](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/Module%203%20Cheat%20Sheet.pdf) · [All modules](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/index.html) · [Module 4 →](module-04.md)

## 🧱 How we built it

Haven't done these labs yet? This part gives away the surprises. You can come back to it after Lab 30.

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The safe with the memory | n8n-data | A volume holds everything n8n knows, so a new container picks up where the old one stopped. The key hangs outside the safe. | Lab 21 |
| 2 | The first drawing | lq-hello | Three boxes in a row: a bell, a label, a note. Every workflow in this room grew out of it. | Lab 22 |
| 3 | The door with the bell | Webhook | `lq-intake`. Wazuh's messenger rings at `/webhook/wazuh-alert`, everybody else at `/webhook/alert`. Only the right token opens. | Labs 23 and 25 |
| 4 | The clerk with the form | Normalise | Copies Wazuh's note onto the contract from Lab 7, and gives it a case number that leads back to its run. | Lab 24 |
| 5 | The front desk | lq-checker | Says 200 for a form that fits, and 422 for one that doesn't. n8n passes it on to the sender: 202, 422, or 503 if nobody's at the desk. Then nothing gets in. | Lab 25 |
| 6 | The pigeonholes | How urgent? | Critical, high and medium get a mail draft, low is only noted. The hole with the question mark catches everything else. | Lab 26 |
| 7 | The book | lq_seen | Same rule, machine and observables within the same hour: counted, not reported again. | Lab 27 |
| 8 | The patient messenger | lq-deliver | Up to five tries with pauses of 2, 4, 8 and 16 seconds. If the note on the door says seven, he waits seven. | Lab 28 |
| 9 | The tray of dead letters | dlq/ | One file per failure, with the stage and the reason. And there's a way back. | Lab 29 |
| 10 | The scales | reconcile.py | What Wazuh wrote on one side, what we can find on the other. The difference is what's missing. | Lab 30 |

### Lab 21: A room that remembers

**The problem:** It's 02:20 and the big alarm goes off. Then nothing. It lies in the notebook of Wazuh, our detective, until morning, and Priya on the night shift copies such notes into tickets by hand. n8n, a program that carries out the steps you draw, could carry them. But if its container is thrown away, what does it still know?

**Where should n8n keep its memory?** The answer: In a volume, outside the container.

- **What we do:** Keep n8n's memory in a volume, outside its container. Lock the stored passwords with a key, and keep that key somewhere else.
- **Sounds right, but:** "I've got a backup file, so I'm safe." Start that backup with a different encryption key, and n8n doesn't even start: `Mismatching encryption keys`.
- **Why:** What must survive needs three things: a place outside the container, a copy made while nobody writes, and the key kept somewhere else.
- **How:** (1) Put n8n's folder into the volume `n8n-data`, a storage place that outlives the container. The key stands in `.env`, not in the volume. (2) Run our small programs in a second container, `n8n-runners`. If one misbehaves, it isn't standing next to the keys. (3) Stop n8n, pack the volume into `backups/`, start it again. To restore, unpack that file into an empty volume and use the same key from `.env`.
- **How you know it works:** Both containers thrown away and started fresh: n8n still knows its owner.

```text
- n8n-data:/home/node/.n8n
```

### Lab 22: One box, one job

**The problem:** You want n8n to do a job with several steps. One night it will write something strange, and you'll have to find out where that happened.

**How do you build the job?** The answer: A chain of small boxes, one job each.

- **What we do:** Build the job as a chain of small boxes, one job each, and save the drawing in Git.
- **Sounds right, but:** "I only want to send a text, so I return a text." The box turns red: `Code doesn't return items properly`. The next box expects a list of trays, even if there's only one.
- **Why:** One big box would only show what went in and what came out. With small ones, you see the exact spot where it went wrong. n8n keeps every run for seven days, and Git keeps the drawing.
- **How:** (1) Three boxes: a bell you press, a label, a small program. (2) Each box hands on a list: `[ { json: … } ]`. (3) Fetch the drawing out of n8n with our tool, which keeps only the drawing, and save it in Git, like code.
- **How you know it works:** Three green boxes, a message with your own run number, and the run in the history.

```text
bash tools/clean-workflow.sh lq-hello
```

### Lab 23: A bell with a lock

**The problem:** Next door, the detective fills notebook after notebook, and n8n never hears of it. Give n8n an address, and a visit to it starts the workflow. But whose visit?

**What does the door need?** The answer: A knock code that only the right people know.

- **What we do:** Lock the bell with a token, and give the messenger a bag for letters he can't deliver.
- **Sounds right, but:** "The messenger brings the alert, and that's all he has to do." Switch n8n off for a moment. Without a bag for undelivered letters, those alerts would never reach n8n, and no error would show anywhere.
- **Why:** Every door like this has two questions to answer: who may ring, and what happens to the letter if nobody's home?
- **How:** (1) A webhook box that checks the token. One script hands the same token to n8n and to Wazuh's messenger. (2) Wazuh starts our messenger, `custom-n8n`, for every alert from level 3 up. Lower ones aren't alerts here. (3) He tries three times. If nobody opens, the alert waits in his bag, `n8n-waiting`, until the next delivery works.
- **How you know it works:** 403 without the token, 202 with it. And two alerts from a closed night arrive late, but complete.

```text
bash tools/n8n-secrets.sh
```

### Lab 24: One language inside

**The problem:** A rule number here, an address two floors down, a time with a strange tail. And if a mail filter writes to us one day, its letters will look different again.

**Who should deal with that?** The answer: One translator, right at the entrance.

- **What we do:** Translate every alert into one common form, right at the entrance.
- **Sounds right, but:** "If a rule isn't in our list, stop, so that we notice." Then the alert is gone, and an unknown rule may be the most interesting one of the night. An ugly name can still be read by somebody.
- **Why:** With one common form, a new source needs one new clerk, and nothing else changes.
- **How:** (1) Make a list: this field there becomes that field here. (2) Give every gap a fallback. An unknown rule becomes `wazuh-` plus its number. (3) Add a case number with the run number in it: case 0037 leads you to run 37.
- **How you know it works:** The contract check says `1 valid, 0 rejected`.

```text
const ruleId = RULES[rule.id] ?? `wazuh-${rule.id}`;
```

### Lab 25: A gate with three endings

**The problem:** Soon others will write to us, too. What if a form says 31 November, 25 o'clock? Or if it holds a member's name, which our contract doesn't allow? So far, nobody stops it.

**Who checks the forms?** The answer: The tool that already knows the rules. n8n asks it.

- **What we do:** Let n8n ask the tool that already knows the rules, before anything else happens.
- **Sounds right, but:** "If the front desk is ill, let the letters through. Otherwise we lose time." A check that lets everything through when it's ill isn't a check. Our gate stays shut, and the sender keeps the letter.
- **Why:** Every check needs three planned endings: yes, no, and "I can't tell right now". Most people forget the third.
- **How:** (1) Turn `validate.py` into a small service named `checker`. (2) Give the gate three exits: 202 fits, 422 refused with the reason, 503 nobody answers. (3) On 503, Wazuh's messenger puts the alert in his bag and comes back.
- **How you know it works:** One good letter and two broken ones: 202, 422, 422. With the front desk switched off: 503.

```text
http://checker:8000/validate
```

### Lab 26: Not everything is a mail

**The problem:** Four hundred alerts in a night. If each became a mail, Priya would stop reading after the tenth. Number 311 would have been the payout file.

**What do you send her?** The answer: What she has to act on. The rest is only noted.

- **What we do:** Sort by severity. Send a mail only for what Priya has to act on, and note the rest.
- **Sounds right, but:** "Four severities, so four pigeonholes." Type `High` instead of `high` in one rule of your own, where the front desk can't see it, and without a fifth hole the alert vanishes: 202 for the sender, a green run, and no mail. Nobody would ever have noticed.
- **Why:** Before you send a notification, ask what the reader should do now. If the answer is "nothing", it's a note.
- **How:** (1) A Switch named `How urgent?` with one exit per severity. (2) A fifth exit, `unknown`, for whatever fits nowhere. (3) A mail that begins with `DRAFT. No action has been taken.`, so a tired reader knows it's their turn.
- **How you know it works:** Three alerts in, critical, medium and low. Two mails out.

```text
Fallback Output: Extra Output, renamed to unknown
```

### Lab 27: When are two alerts the same?

**The problem:** `svc-report` tries its expired password every twelve minutes. That's forty mails in one night, all about the same thing.

**The post room needs a key that's equal for equal alerts. What goes into it? Pick all that belong.** The answer: Rule; Machine; Address and account.

- **What we do:** Give equal alerts an equal key, look it up in a book, and only count the repeats.
- **Sounds right, but:** "Look in the book, and if it's new, write it down." It works three times in a row. Then six copies come in the same moment, and several get in. They had all looked before one of them had written. That's a race condition.
- **Why:** Two decisions make a repeat: what counts as the same, and for how long. Too long, and you miss something new. Too short, and you get forty mails. And looking up and writing down must belong together.
- **How:** (1) Make one fingerprint from rule, machine, address and account. Add the hour: at the full hour a new window begins, so a problem that stays is reported again. (2) Look in the book, a table in n8n named `lq_seen`. Known: add a tally mark, answer 200. New: write a line, then answer 202. (3) Let in one alert at a time, so nobody can look in between.
- **How you know it works:** Six copies at once again: one 202, and five times 200.

```text
N8N_CONCURRENCY_PRODUCTION_LIMIT: "1"
```

### Lab 28: Knock again, politely

**The problem:** Every alert that becomes a mail also goes on to the case desk. For that we have a second messenger, `lq-deliver`, inside our house. It's just restarting and answers 503. Try only once, and the letter is gone.

**What should the messenger do?** The answer: Wait longer each time, and stop at some point.

- **What we do:** Try again when waiting helps, with longer and longer pauses. Stop at once when it doesn't.
- **Sounds right, but:** "He can wait right here at the counter." Four pauses add up to half a minute, and only one alert is let in at a time. Everybody behind him would stand still. So the delivery gets a workflow of its own, and the counter doesn't wait for it.
- **Why:** 503 says "not now", and waiting helps. 400 says "not this letter", and only a better letter helps.
- **How:** (1) Read the answer: done, try again, or give up. (2) Pause for 2, 4, 8 and 16 seconds, plus a bit of chance. If the desk names a time, that comes first. (3) Stop after five tries. The case number travels along as `Idempotency-Key`, so the desk can recognise a second delivery.
- **How you know it works:** A tired desk: 503, 503, 201. A strict desk: one 400, one single try.

```text
const TEMPORARY = [408, 429, 500, 502, 503, 504];
```

### Lab 29: A place for what failed

**The problem:** Five tries, and the messenger lets go. Perhaps that letter was the one about the payout file.

**What do you do with it?** The answer: Put it aside, with the reason and a way back.

- **What we do:** Put the letter aside, with its reason and a way back. Repair the cause first, then send it again.
- **Sounds right, but:** "To send it again, use the front door." The book has accepted this alert already and says `duplicate`. So letters that failed after the book get an entrance of their own, `replay`. Only refused ones go back to the front desk.
- **Why:** After every failure the same question is open: who looks after this alert? The reason says what to repair.
- **How:** (1) Write one file per letter into `dlq/`: where it failed, why, and the alert. After an accident there's no alert inside, so the file names the run, and you open that one in n8n. (2) Three ways lead there: refused, given up, and the accident nobody planned for. For that one, n8n starts an error workflow. (3) Repair the cause. Then `replay_dlq.py` shows what's waiting, and with `--send` it sends the letters again.
- **How you know it works:** The desk is awake again, and the letter goes from `dead` to `delivered`. The one from 31 November is refused once more: only its sender can repair it.

```text
uv run tools/replay_dlq.py --send
```

### Lab 30: Not one is missing

**The problem:** A whole night comes through the door: 400 alerts. At the end, everything looks green.

**How do you know that none got lost?** The answer: Count on both sides, and compare.

- **What we do:** Count what Wazuh wrote and what we can find, and compare the two.
- **Sounds right, but:** "Missing 0, so everything's fine." The sum only covers the way into the book. A row that still says `accepted` after ten minutes was never finished. The tool calls it `STUCK`.
- **Why:** Written = in the book + refused + still with the messenger. A repeat counts as well: it's a tally mark in the book. Whatever is left over is missing, and you want to know it tonight.
- **How:** (1) Send the whole night through, and count every answer. (2) Compare Wazuh's list with the book. Wazuh must be running, and `SINCE` is the time you wrote down before the first alert: `SINCE=$(date -u +%FT%TZ)`. (3) Write down for Elin, who's responsible for security, what she can rely on and what not. A crowd has to queue, for example.
- **How you know it works:** 309 accepted, 85 repeats, 6 refused. That's 400. The tool must say `missing 0`, and there must be no line with `STUCK`.

```text
uv run tools/reconcile.py --since "$SINCE"
```

## 🔌 Pull the plug

| What somebody does | What happens |
|---|---|
| **The front desk.** `lq-checker` is switched off, and a good alert comes in. | **Nothing gets in, nothing is lost.** The gate stays shut. The sender knows that they still have the letter, and brings it again. **What you see:** `503  not taken, please send again` (Lab 25) |
| **The fifth pigeonhole.** The shelf has no `?` exit any more, and one rule says `High` instead of `high`. A `high` alert comes in. | **Something's missing, and nobody is told.** The sender is happy, the run is green, and no mail goes out. Only the cash-up could find it later. A fallback turns a silent mistake into one you can hear. **What you see:** `202  accepted` (Lab 26) |
| **The whole post room.** n8n is closed. Wazuh's messenger rings. | **Nothing gets in, nothing is lost.** He tries three times, then keeps the alerts in his bag. The next successful delivery takes them along, or you send him with `resend`. **What you see:** `n8n-waiting: 2 files` (Lab 23) |
| **One at a time.** The queue is gone. Six copies of one alert arrive in the same moment. | **It goes on, but wrongly.** They all look into the book before one of them has written. One event becomes several lines, and several mails. **What you see:** `202, 202, 202, …` (Lab 27) |
| **The right key.** A colleague starts your n8n memory with a different encryption key. | **Nothing gets in, nothing is lost.** n8n refuses to start, and that's kind of it. Otherwise you'd find out at three in the morning that no stored password can be read. **What you see:** `Mismatching encryption keys` (Lab 21) |
| **The pen for the tray.** n8n may no longer write into `dlq/`. An alert with a forbidden field comes in. | **Something's missing, and nobody is told.** The sender gets a proper answer, but no file appears in the tray. Only two red runs in the history show it. A safety net is just a program, too: somebody has to look whether it works. **What you see:** `422  refused` (Lab 29) |
| **The power, for a second.** n8n restarts while an alert waits for its next try. | **Something's missing, and nobody is told.** The waiting was only in n8n's memory. No error, no dead letter. The cash-up finds it: `STUCK`. **What you see:** `status: accepted, for ever` (Lab 30) |

## 🧩 Your turn: something's wrong in the post room

1. **Everybody gets a 503.** Every letter gets `503`, also the good ones. But `docker compose ps` says that `lq-checker` is healthy. **What do you look at first?**

<details><summary>One way to answer</summary>

The run in n8n: what did the front desk answer? You find: In the output of `Ask the front desk` you find `valid: true`. But there's no `statusCode` in it. *So what's the cause?* The box doesn't pass on the status code, so the gate finds neither 200 nor 422. Healthy doesn't mean understood. Follow one letter, box by box. (Lab 25)

</details>

2. **Accepted, but no mail.** A colleague changed the shelf this morning. Now a `high` alert gets its `202`, the run is green, and Priya has no mail. **What do you do first?**

<details><summary>One way to answer</summary>

Open the run of `lq-deliver`, and follow the green line. You find: The line ends at `How urgent?`. The alert went in, and it came out of none of the exits. *What happened?* A rule on the shelf doesn't match, and there's nothing to catch the rest. Green means that no box broke. It doesn't mean that the work is done. (Labs 26 and 27)

</details>

3. **A thousand new guests.** Since yesterday nothing is a repeat any more. The same guest tries the same account on the same machine, and every single try gets a `202` and a mail. **What do you compare?**

<details><summary>One way to answer</summary>

Two lines in the book: why are their keys different? You find: The two alerts have the same rule, machine, address and account. But since yesterday there's one more line under `observables`: `40122` in one, `40188` in the other. *What is it, and what now?* The source port. Take it out of the observables again. A key says what an event is. Whatever changes at each visit stays out. (Lab 27)

</details>

4. **A new one, without a net.** This one isn't from any lab. The door system of the building joins the post room. One door jams, and the system reports it **every ten minutes**, each time with a **new message number**. Forty people get the mail. **What goes into the key, what stays out, and how long is your window? And what does your choice cost?**

<details><summary>One way to answer</summary>

**In the key:** the door and the kind of fault. They say what happened. **Not in the key:** the message number and the exact time. They're new in every report. **The window:** longer than ten minutes, or it catches nothing. With an hour, you hear about a jammed door once an hour. **The price:** if the same door is repaired and jams again within that hour, it's only counted. If that's too long for you, choose half an hour, and accept a second mail.

</details>

## 💬 Explain it to a colleague

5. **Elin, security at the whole fund:** You only let in one alert at a time? That sounds slow.

<details><summary>One way to answer</summary>

Without the queue, two copies of an alert could look into the book in the same moment, and both would count as new. Each alert takes about half a second, so the wait is short. And nobody waits long at the counter, because the slow part, the delivery, runs in a workflow of its own. (Labs 27 and 28)

</details>

6. **Priya, night shift:** The mail says "No action has been taken". Why doesn't your machine just block the address?

<details><summary>One way to answer</summary>

Because a person decides here, every time. The machine sorts, writes and delivers. The first line tells you that it's your turn. If you believed that something had already been blocked, you'd go back to sleep. (Lab 26)

</details>

7. **Tomas, who gets the hard cases:** The case desk said no. Why don't we just keep trying until it works?

<details><summary>One way to answer</summary>

It depends on the no. 503 means "not now", so we try again, with longer and longer pauses. 400 means "not this letter", and it will still say so tomorrow. Then the letter goes into the tray with its reason, and a person looks at it. (Labs 28 and 29)

</details>

## ⌨️ Commands you used

Always from `~/lindqvist-soc`.

| Command | What it does |
|---|---|
| `docker compose --profile soar up -d --wait` | Opens the post room: n8n, its workbench, the front desk, the mailbox and the pretend case desk |
| `docker compose --profile wazuh --profile soar up -d --wait` | The same with the detective next door |
| `uv run tools/replay_dlq.py` | What's in the tray, and why? |
| `uv run tools/replay_dlq.py --send` | Sends the letters again, after the cause is repaired |
| `docker exec -u wazuh lq-wazuh-manager /var/ossec/integrations/custom-n8n resend` | Wazuh's messenger brings everything that waited while n8n was closed |
| `uv run tools/reconcile.py --since 2026-12-22T18:00:00Z` | Cashes up: is every Wazuh alert since then in the book? Put in your own time, in UTC |
| `bash tools/desk.sh awake` | Wakes the pretend case desk; `count` shows who knocked |
| `bash tools/n8n-secrets.sh` | Hands the token to both sides again |
| `bash tools/clean-workflow.sh lq-intake` | Fetches a clean drawing out of n8n for Git |

## 🔑 Key words

| Word | Meaning |
|---|---|
| Webhook, token | An address that starts a workflow / the secret that opens it |
| Normalise | Translate once at the entrance, so everybody inside speaks one language |
| Fail closed | If the check is out of order, the gate stays shut |
| Deduplication key, window | What makes two alerts "the same", and for how long |
| Race condition | A bug that depends on who's faster; cured with a queue |
| Backoff, jitter | Longer pauses after each failure, with a bit of chance |
| Idempotent | Doing it twice does no harm |
| Dead-letter queue | The place for what couldn't be processed, with a reason and a way back |

## 🩺 Common errors and their fixes

| You see | Why | Fix |
|---|---|---|
| Alerts are in Wazuh, but nothing arrives in n8n | The post room was closed, so they wait with the messenger | `docker compose --profile soar up -d --wait`, then `resend` (Lab 23) |
| Your change in the workflow has no effect | Production uses the last published version | Press **Publish** (Lab 24) |
| 403, `Authorization data is wrong!` | The token is missing or old | `bash tools/n8n-secrets.sh`, then recreate the manager (Lab 23) |
| Every letter gets a 503 | The front desk doesn't answer | `docker compose logs checker`, and look at the URL in the box (Lab 25) |
| `STUCK` in the cash-up | n8n was restarted during a pause, and nobody wrote a dead letter | Look at the run in n8n, then send the alert again through `replay`: the book knows it already (Labs 29 and 30) |

## 💼 Interview questions

1. **"How do you make sure that no alert gets lost?"** "Three things: the sender keeps an alert until I've confirmed it, a failed alert lands in a dead-letter queue with a reason, and I count on both sides. I sent 400 alerts through my pipeline and could account for each one." (Lab 30)
2. **"When do you retry, and when don't you?"** "I retry temporary failures such as 429 or 503, with growing pauses, some chance, and an end. A 400 stays wrong, so I stop at once and put it aside." (Lab 28)
3. **"What's a good deduplication key?"** "One that says what the event is, not when it came: rule, machine, address, account. A source port would make every repeat look new." (Lab 27)

## 📬 What you built, lab by lab

| Lab | What you added |
|---|---|
| 21 | n8n with a volume, a key and a first backup |
| 22 | The first workflow, by hand, and into Git |
| 23 | Wazuh rings at n8n's door, with a token |
| 24 | Wazuh's note becomes your contract form |
| 25 | Every alert passes the front desk |
| 26 | Sorted by severity, with mail drafts |
| 27 | Keys, the book, and a race you caught |
| 28 | Retries with patience and manners |
| 29 | Dead letters with a reason and a way back |
| 30 | Milestone: 400 alerts and the cash-up |

## 📁 Your project folder

| Folder | What is in it |
|---|---|
| `workflows/n8n/` | the drawings; code/ holds the programs inside the boxes |
| `compose/wazuh/integrations/` | custom-n8n, Wazuh's messenger |
| `compose/checker/, wiremock/` | the front desk, and the pretend case desk with its moods |
| `tools/` | checker, replay, replay_dlq, reconcile, desk.sh |
| `dlq/` | dead letters, never in Git |
| `reports/` | 03-routing.md and the scoreboard |

Fell behind, or something got tangled? No stress: [snapshot lab-30 on GitHub](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-30).

## 👉 Next: Module 4, TheHive Case Management and Analyst Workflow

Only the desk at the end of the line is still made of cardboard. In Module 4 the real one moves in: TheHive, where your alerts become cases that people work on. 🐝
