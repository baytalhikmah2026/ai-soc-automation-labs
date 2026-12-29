# Module 5 Cheat Sheet: Cortex Enrichment and Safe Response Design

[![A tiled laboratory. On the left a counter with the sign CORTEX, a person in a white coat and a rack of coloured tubes, and in front of it two lamps, TLP and PAP, with a barrier. On the wall a board with three portraits and a date, one page about the night, and a drill plan with coloured dots. In the middle a machine with the two dials SCORE and SURE, and an analyst with an open file, finding on one side and decision on the other, next to a green tag that says Maja, yes. In front a sealed parcel with a magnifying glass over the sender's name. On the right a fire extinguisher and a keeper with an audit book in front of a cabinet called LAB LIST.](maps/module-05.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-05.html)

A name on a list, a red dial, a phone that rings. 🔬 It would be so easy to press the button now. In this laboratory you learn to do three things first: find out what's really known, say how sure you are, and ask what it costs if you're wrong. Ten problems, and you decide each time. If a word is new to you, it's explained where it comes up.

[← Module 4](module-04.md) · [Interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-05.html) · [PDF](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/Module%205%20Cheat%20Sheet.pdf) · [All modules](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/index.html) · [Module 6 →](module-06.md)

## 🧱 How we built it

This part tells you how the labs end, so do them first and come back after Lab 50.

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The laboratory counter | Cortex | Takes a sample, starts one small container for it and hands back a report. Its instruments have no way out to the internet. | Lab 41 |
| 2 | The two lamps at the gate | TLP and PAP | TLP: who may know about it? PAP: what may you do with it? Each instrument reads both labels before it opens the sample. Red goes back. | Lab 42 |
| 3 | The board with known faces | FireHOLBlocklists | Compares an address with our own list. Orange means "look twice", green means "not on this board". | Lab 43 |
| 4 | The sealed parcel | File and name | The seal is the file's fingerprint, compared with one from a good day. The sender is a name, and one letter in it is wrong. | Lab 44 |
| 5 | Your own machine | LqReputation | Looks an address up in Lindqvist's own book. If it can't answer, it says so out loud. | Lab 45 |
| 6 | The two dials | Score, sure | One says how bad it would be, the other how sure we are. A stranger gets no number at all. | Lab 46 |
| 7 | The open file on the desk | The case | The finding on the left comes from a machine. The decision on the right has reasons, a doubt and a name. | Lab 47 |
| 8 | The plan on the wall | Drill plan | Six rules, ten drills and a way back, written before the button existed. The extinguisher on the floor belongs to it. | Lab 48 |
| 9 | The keeper and the cabinet | Lab blocklist | Only the keeper writes the list, and only with a second person's yes. Every request goes into the audit. No firewall reads the list. | Lab 49 |
| 10 | The page for the auditor | One page | What did you know, what did you do, who said yes? The best number on it is a zero. | Lab 50 |

### Lab 41: Where may a stranger work?

**The problem:** The break-in came from an address that isn't yours. So who is it? So far, somebody opens a browser and starts to search. You'd like instruments for this. But an instrument is a small program that a stranger has written, and it will hold your sample in its hands.

**Where do you let it work?** The answer: In a small closed room in your own house.

- **What we do:** Set up Cortex, the laboratory, in your own house. Each examination gets a fresh container, a small closed box for one program. Starting containers takes a very big key, so that key gets limits.
- **Sounds right, but:** "Cortex wants access to Docker? Far too dangerous, take it out!" Then Cortex starts and says `healthy`. But it can't open a single room, and every examination ends with `Worker cannot be run`.
- **Why:** Cortex has to start those containers through Docker, and whoever may do that is nearly the administrator of the computer. The right answer to such a key is neither "no" nor "sure". It's a list of limits: who can reach it, what may it start, and where can that go?
- **How:** (1) Cortex runs without root rights. Its door is only open on your own computer. (2) It has a login of its own for the database next door, and that one doesn't open the drawers of TheHive, our case desk. (3) The rooms are in a network without a way out. Only instruments from our own shelf get in.
- **How you know it works:** From inside a room, TheHive, the database and the internet are all `closed`. And a real sample comes back with `Success`.

```text
networkMode = "lq-neurons"
```

### Lab 42: Two labels on every sample

**The problem:** The case desk gets a direct line to the laboratory, so one click sends a sample. Each sample carries two labels. TLP says who may know about it, PAP what you may do with it. Both run from `clear` (no limits) over `green` and `amber` to `red` (hardly anything). On this one, TLP is `green` and PAP is `red`.

**What does that allow you to do?** The answer: Tell your partners, but don't look it up anywhere outside.

- **What we do:** Give the case desk an account that may only ask. Set a limit for both labels on every instrument, and know exactly who checks them.
- **Sounds right, but:** "The laboratory refused the red sample, so it never left the desk." It did. The instrument itself reads the labels, in its little room. By then, the sample has already travelled. That's fine as long as the laboratory stands in your own house.
- **Why:** A label only protects something if somebody acts on it. And you have to know where: before the sample travels, or after.
- **How:** (1) TheHive gets its own account in Cortex. It may send samples and read reports, nothing more. (2) Every instrument gets four lines: check TLP and check PAP, each up to `amber`. For TLP, `amber` means: our own people, and customers who need it to protect themselves. For PAP it means: you may ask others about it, too, as long as the attacker doesn't notice. (3) Leave out a `check_` line, and nobody checks. There's no warning either.
- **How you know it works:** Three samples, one report and two refusals: `TLP is higher than allowed`, and the same for PAP.

```text
"check_pap": true, "max_pap": 2
```

### Lab 43: A green light

**The problem:** Your next instrument is like the photo board behind a shop counter. FireHOL is a well-known free collection of bad addresses. You use the instrument made for it, but with a small list of your own. You hold up the address `203.0.113.200`. The answer is green, with `0 hit`.

**What do you write into the case?** The answer: "Not on our list, as of 20 November".

- **What we do:** Bring the list into the house and ask nobody outside. Then read the answer for what it is: a comparison.
- **Sounds right, but:** "The board is green, so the board works." Give the list a date two years back. This instrument puts old lists aside and tells nobody. Suddenly even the attacker gets a green `0 hit`.
- **Why:** Orange means "look twice". Green, or `0 hit`, only means that no entry matches: "this board can't help you". A member at home can be orange, because somebody bad once lived in the same block of addresses. So nobody gets blocked just because of a list.
- **How:** (1) Write a small list of your own and build it into the instrument. (2) Try it on the workbench first, without a network. If it answers anyway, the answer came from inside. (3) Always ask one question that it must get right. `203.0.113.45` is on the list. If that's `0 hit`, the board has a problem.
- **How you know it works:** `1 hit`, without a network, and the report names the list it came from.

```text
bash tools/try-instrument.sh FireHOLBlocklists ip 203.0.113.45
```

### Lab 44: Red text, and what now?

**The problem:** A payout file tells the bank who gets how much. One changed character, and somebody else gets the money. So you wrote down the file's fingerprint on a good day: a long number worked out from its content. Change one character, and it's a completely different one. Today you compare, and it says `FAILED`.

**What do you do?** The answer: Ask the owner of the pension system for the original.

- **What we do:** Compare the fingerprint with one from a good day. Read names from the right to the left. And don't touch the thing you compare with.
- **Sounds right, but:** "The instrument says `valid`, so the file is genuine." `valid` only says that it's a proper fingerprint, with 64 characters. A forged file has a perfectly tidy one, too.
- **Why:** A seal only helps if the person who can open the parcel can't print new seals. That's why the fingerprint has to come from somebody else, and by another way than the file. Names can lie, too. We read from the left and stop at the word we know. But the most important part stands at the end: whoever owns the end of a name can put `lindqvist` in front of it.
- **How:** (1) `sha256sum -c` compares the content with your list. `ValidateObservable`, the first instrument, only checks the shape. (2) The end of a name counts: `lindqvist.test.pay-now.test` belongs to `pay-now.test`. (3) Names that begin with `xn--` hide special letters. The instrument finds them only at the very beginning, so read the rest yourself.
- **How you know it works:** Change one account number, and `OK` turns into `FAILED`.

```text
sha256sum -c data/known-files.sha256
```

### Lab 45: Who knows this house?

**The problem:** The board says orange for a member at home and green for the attacker's neighbour. A neighbour who's lived there for thirty years would know better: "Him? That's the electrician." So you write a small book like that for your own instrument.

**What does each entry need, so that a colleague can check it without you? Tick it.** The answer: The address, or the range of addresses; What happened, and when; Where we know it from.

- **What we do:** Build your own instrument: a book, a small part that thinks, and a wrapping, so that Cortex can start it. If it can't answer, it says so.
- **Sounds right, but:** "The book is empty? Then the answer is `unknown`." "I looked and found nothing" and "I couldn't look" would sound the same. One broken file, and the attacker becomes a stranger without anybody noticing.
- **Why:** `attacker` on its own is an accusation. "Guessed the password of `svc-payout`, the payout program's account, on 18 November, see this alert" is something you can check, and also correct.
- **How:** (1) The thinking part looks for the range in the book that the address belongs to. It knows nothing about Cortex, so five small tests can check it quickly. (2) An empty book is an error, and the job ends as `Failure`. (3) It's packed without root rights, and it doesn't need a network.
- **How you know it works:** Our own server, a stranger, and something that isn't an address: three different answers. And none of them is green.

```text
raise ValueError("the book is empty")
```

### Lab 46: A number for a stranger

**The problem:** Now the instrument gets a number: how bad would it be, from 0 to 100? For the attacker, Maja and Tomas agree on 90. For our own servers, 0. Then comes an address that nobody has ever seen.

**Which number does it get?** The answer: None. It says that we don't know.

- **What we do:** Give two answers, because these are two questions: how bad would it be, and how sure are we? Below that, write down what the answer doesn't prove.
- **Sounds right, but:** "85 of 100? Block it!" Look at the second dial. If it says `low`, 85 only means: it would be bad **if** it's true. So look for a second fact, and soon.
- **Why:** The score tells you how urgently to look. The confidence tells you how much you can lean on it. If you squeeze both into one number, you can't do anything with it any more.
- **How:** (1) Every entry in the book gets a score and a confidence. People agree on them. (2) The attacker's neighbour gets 40, but `low`. A neighbour isn't an accomplice. (3) A small check asks every instrument questions to which you know the answers, after each change.
- **How you know it works:** The attacker 90 and `high`, a member 10 and `medium`, our own server 0 and `high`. The stranger: `null` and `none`.

```text
score, confidence = None, "none"
```

### Lab 47: 90 of 100

**The problem:** The same address logs in to the payout server again. The laboratory says: 90 of 100, `high`. Tomas has to decide whether this is an attack. But suppose the entry in the book is wrong. Then the machine is wrong, too, and very sure of itself.

**Which fact helps him most?** The answer: The login worked, with an account that no person uses.

- **What we do:** Let a program write the finding into the case, with its source and its limits. The decision next to it is written by a person.
- **Sounds right, but:** "Above 80, the system can decide by itself. That saves an hour a day." It's a fair wish. But who answers for it when it's wrong, how would you notice, and who can undo it? Let the machine prepare everything, and a person confirm it.
- **Why:** In three weeks somebody will ask: "Why did you do that?" Then you need to see what the machine found, what the person made of it, and what spoke against it.
- **How:** (1) The program `evidence.py` sends the case's addresses to the laboratory. Samples with a red label stay at home. (2) It writes the finding under "Where does it come from?", and never into the task with the decision. (3) The decision has four parts: what, because of what, what speaks against it, and what's next.
- **How you know it works:** Two notes in one case. The finding is signed with an N, for n8n, the account our programs use. The decision has a T, for Tomas.

```text
uv run tools/evidence.py "$CASE"
```

### Lab 48: The plan before the button

**The problem:** So far, a mistake cost a few minutes. A responder is different: it's an instrument that **does** something, for example block an address. A wrong block can lock people out who only want to see their pension. Before there's a button, there should be a plan on the wall.

**What must be in it? Tick everything that belongs there.** The answer: What must never be hit; Who has to say yes; When it ends by itself; How to undo it.

- **What we do:** Write six rules, a way back and ten drills with their expected results. Then press a button that does nothing, and see what it gets to know.
- **Sounds right, but:** "The tag says `approved-by:maja`, so Maja has approved." A tag is only a word on the address, and everybody who works on the case can type it. The responder only sees who changed the address last. It stops a mistake, but not a dishonest colleague. The plan says so openly.
- **Why:** A rule like "never our own machines" sounds clear until you write down an example. In a drill you decide calmly what you wouldn't have time for in an emergency.
- **How:** (1) The six rules: one address at a time. Only from the practice network, so never our own machines or our members. Never without a case number. Never without a yes from the short list, which is Maja and Elin. The one who presses isn't the one who approved. And after 24 hours, the entry ends by itself. (2) Turn each rule into a drill. Seven of the ten end with `refused`. (3) The rehearsal `LqEcho` shows what a responder sees: the address, the case, the tags, and who pressed.
- **How you know it works:** Read the ten drills to somebody who knows nothing about computers. They should nod at every line.

```text
jq -r '.[] | "\(.expect)\t\(.drill)"' docs/responders/lab-blocklist-drills.json
```

### Lab 49: Six rules without a home

**The problem:** Now the button gets built. Tomas asks for the block, Maja has said yes, and a request sets off. Somewhere, somebody has to compare it with the six rules.

**Where do the rules live?** The answer: With the keeper of the list, and only there.

- **What we do:** Build the keeper: one small service that owns the list, checks the rules and keeps the diary. The two buttons are only messengers.
- **Sounds right, but:** "No answer from the keeper? It'll have worked. Carry on." Then Tomas goes home and believes that something is blocked. Our messenger reports a red failure instead: `Don't assume that anything has been changed.`
- **Why:** An action is done when somebody has confirmed it. And a refusal is written down as well: many of them mean that a rule doesn't fit, or that somebody needs help.
- **How:** (1) The service has no door to your computer. Only the laboratory's own small containers reach it. (2) Your ten drills become its test. It has to answer each one as planned. (3) Each entry ends after 24 hours. "Remove" takes it off earlier, with the same approval.
- **How you know it works:** Four lines in the audit, the diary that only ever gets longer: `refused`, `blocked`, `unchanged`, `unblocked`. And the list is empty again.

```text
LIFETIME = timedelta(hours=24)
```

### Lab 50: Nine cases, one pair of eyes

**The problem:** A night with 400 alerts has been sorted into nine cases. Three of them have an address for the laboratory. Two are quiet, and their address gets 90 of 100. The third is loud, with 7 notes: one of your own servers keeps knocking with an old password. Its address gets 0 of 100, and the laboratory is sure: `high`.

**What do you do with the loud case?** The answer: Leave it open, and find out who looks after that old password.

- **What we do:** Begin with the quiet cases, and take the night through to the end: finding, decision, yes, action, way back. Then write one page about it, and take its numbers from the audit.
- **Sounds right, but:** "Seven notes, and it doesn't stop. I'll begin with the loud one." Noise tells you how often something happens, not how bad it is. The quiet cases come first: their address is known, and in one of them the login even worked.
- **Why:** Good intentions don't belong in a report. The audit is written by the service that does the work, so an action without a name would stand out at once.
- **How:** (1) Send every address of the night to the laboratory. Six of the nine cases have none, and that's fine. (2) Decide with two facts that don't depend on each other. Get the second yes, do the drill, and go back. (3) `labreport.py` puts it on one page: what we knew, what we did, who said yes. Strangers get a line of their own.
- **How you know it works:** One approval, and `0` actions without one.

```text
uv run tools/labreport.py "Module 5" --out reports/05-enrichment-and-response.md
```

## 🔌 Take it back?

| What somebody does | What happens |
|---|---|
| **The wrong address.** With Maja's yes, Tomas has put `203.0.113.45` on the lab list. An hour later it turns out that the address has a new owner. | **Taken back, and no harm done.** One click on "Remove", and the list is empty again. The same approval covers the way back, and the audit keeps both lines. Even if everybody forgot about it, the entry would end after 24 hours. **What you see:** `unblocked` (Lab 49) |
| **Just a quick look.** An address has PAP `red`: look only at what you already have at home. A colleague is curious and types it into a public website. | **Nobody can take that back.** It takes two seconds, and it can't be unasked. If the attacker is watching, they know now that you've found them. Such a small step, and it doesn't feel like an action at all. **What you see:** `no error, no message` (Lab 42) |
| **The eager program.** Another company uses a program without rules. On payout day, it blocks the address of a big internet provider. | **It can be repaired, but it costs something.** The block is quickly lifted. But until then, thousands of people couldn't sign in, and the attacker is long gone. Our own plan would refuse: it never touches the members' connections, however high the score is. **What you see:** `the phones ring` (Lab 48) |
| **The repaired rule.** Somebody took the PAP check out, the one that sends red samples back. So a red sample was examined. Now the check is back, and you ask for the same sample again. | **It can be repaired, but it costs something.** Still green! Cortex remembers an answer for ten minutes and hands out the old report, without starting the instrument. The price is a cup of tea. After closing a gap, think of what's still in the memory. **What you see:** `Success` (Lab 42) |
| **The helpful upload.** A payout file looks odd. A colleague uploads the whole file to a checking service on the internet. | **Nobody can take that back.** The file is out of the house, with the names and accounts of the members in it. Even the fingerprint alone would have told somebody that you're looking. What you may do with a sample is written on it: look at the PAP label first. **What you see:** `upload complete` (Lab 44) |
| **The new seal.** The check of the payout file says `FAILED`. A colleague renews the list of fingerprints, and it says `OK` again. | **It can be repaired, but it costs something.** Git still has the old list and the old file, so both can be brought back. But only if somebody notices, and `OK` doesn't make anybody look. After the payout, it gets much dearer. **What you see:** `batch-20261118.csv: OK` (Lab 44) |

## 🧩 Your turn: press, ask, or wait?

1. **Orange on payout morning.** The photo board shows `1 hit` for `198.51.100.77`. A wrong password has just come from there, at the member portal. A colleague says: "It's on the list. Block it, we can always undo it." **What do you want to know first?**

<details><summary>One way to answer</summary>

Which entry on the board matched. You find: The entry is `198.51.100.64/27`, a whole block of 32 addresses. Your own book says about this one: 10 of 100, `medium`, "Connections from which members sign in to the portal". *What do you do with the address `198.51.100.77`?* Leave it open. Write down what you compared, and keep an eye on it. "We can always undo it" is only half of the sum. The other half is what it costs somebody until then. (Labs 43 and 46)

</details>

2. **Sunday, and Maja is on a plane.** The address that broke in is back, and the login has worked. Tomas has two independent facts and a good decision note. Only the yes is missing. Maja, who leads the team, can't be reached until tonight. **What do you advise him?**

<details><summary>One way to answer</summary>

Ring Elin, who's responsible for security. You find: Elin picks up, asks two questions and says yes. But her account may only read. She can't set a tag. *How does Elin's yes get into the case?* Tomas writes down her words and the time, and sets `approved-by:elin`. Agree on a quiet day who can say yes on a bad one. One name isn't enough. (Lab 48)

</details>

3. **But the tag is there.** The address has the tag `lab-blocked`. Tomas has just pressed the button again, and it turned red. A colleague shrugs: "It's blocked. You can see the tag." **What do you check?**

<details><summary>One way to answer</summary>

The list itself. You find: `lab-blocklist.txt` is empty. The address has a second tag, `lab-unblocked`. And the red report says: "Refused: nobody from the short list has approved it." The yes was for the last drill, and its tag has been taken off. *What do you tell the colleague who says it's blocked?* "The tag is from the last drill. Right now, nothing is blocked". Something is done when the place that does it has confirmed it. (Lab 49)

</details>

4. **Shall we just try again?** You need an old idea for this one, from Module 3. There, a messenger carries each alert to the case desk, and knocks again if nobody opens. Now you have two red reports from the button: "Refused: there's no case number." and "The blocklist service doesn't answer." A colleague suggests: "The messenger simply knocks again. Let's do that here, too, for both." **For which one can knocking again help?**

<details><summary>One way to answer</summary>

Only for the second one. You find: The service is awake again. But you can't be quite sure about that one: what if the first request did get through, and only the answer was lost? *The first request may have got through. What happens if you press again?* If it's already there, the answer is `unchanged`. No harm done. Before you repeat an action, ask two things: is it a "not now" or a "no"? And does twice do any harm? (Labs 28 and 49)

</details>

5. **No lab for this one: the swimming pool.** You're in charge of a swimming pool. The chlorine meter suddenly shows **three times the usual value**. Sixty children are in the water. The meter is new, it was put in last week. You could do three things: **get everybody out** (five minutes, and they can go straight back in), **close for the day** (forty lessons are cancelled), or **empty the pool** (it takes three days until it's full again). **What do you do at once? What needs a second fact first, and which one? What needs a second yes? And what does each step cost if the meter is wrong?**

<details><summary>One way to answer</summary>

**Everybody out, now.** You don't need a second fact for that. If the meter is wrong, it costs five minutes. If it's right, waiting could hurt somebody. **A second fact, straight away:** measure the water by hand, with a test strip. Don't read the same meter twice, and don't lean on last week's paper that says it's fine. **Close for the day** if the strip agrees. Forty families are annoyed, but tomorrow everything is as before. **Empty the pool** only with a second yes, from the person responsible for the water. That step takes three days to undo. **And write it down:** when, what the meter said, what the strip said, and who decided.

</details>

## 💬 Explain it to a colleague

6. **Priya, night shift:** The laboratory says unknown. So I can leave it, right?

<details><summary>One way to answer</summary>

Not yet. "Unknown" means that nobody has written anything down about this address. On the night of the break-in, it would have said the same about the attacker. Look at what the address did: wrong passwords, then a login, then a changed file. You don't need a book for that. (Labs 46 and 50)

</details>

7. **Elin, security at the whole fund:** Two people and a service, for one line in a text file. Isn't that a bit much?

<details><summary>One way to answer</summary>

For this file, yes. No firewall reads it. But we aren't practising the file, we're practising the way: who asks, who says yes, when it ends, how we get back. One day somebody may connect a real firewall, and then a mistake locks people out. I'd rather make our mistakes now. (Labs 48 and 49)

</details>

8. **Jonas, who protects the members' data:** You're sending things from our cases to a laboratory. Where do they end up?

<details><summary>One way to answer</summary>

Next door, in our own house. Each sample gets a small room without a way out, and the report comes back into the case. Our program doesn't even send samples with a red label. But if somebody clicks on a red one by hand, it does travel to the laboratory, and only there the instrument refuses it. (Labs 41, 42 and 47)

</details>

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
| `LqReputation_1_1 isn't there. Is the laboratory open?` | Cortex was switched off to save memory | `docker compose --profile case --profile enrich up -d --wait`, then give TheHive a minute (Lab 47) |
| `Connection refused: localhost/…:9001` | That's the address for your browser, not for TheHive | Enter `http://cortex:9001` (Lab 42) |
| The case still shows the old answer | The list lives in the image, and Cortex remembers answers for ten minutes | `bash tools/cortex-shelf.sh`, then ask on the bench first (Lab 43) |
| A new instrument is missing in TheHive | TheHive only asks its neighbour once a minute | Wait a minute, then reload the page (Lab 45) |
| Every fingerprint is different | A Windows editor has changed the line endings | `git restore endpoint/payouts` (Lab 44) |
| `Refused: wrong token.` | Service and responder have different tokens | Start `blocklist` again with `up -d --wait`, then `bash tools/cortex-shelf.sh` (Lab 49) |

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
