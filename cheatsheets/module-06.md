# Module 6 Cheat Sheet: MISP Threat Intelligence and CTI Governance

[![A small street with lawns and a hedge. On the left the Lindqvist house with a guard and a sheet called WATCHLIST, in front of it Tomas at a table with an open case. In the middle a garden gate with five lamps and the sign 5 QUESTIONS, and behind it a large noticeboard called MISP with glass panes, a lamp and three notes. Maja stands next to it with her stamp. On the right the houses of Nordvik and Aurora with letterboxes, a panel with coloured TLP and PAP labels, and a milk carton next to a freshness scale. In front a bulletin on a small table with a key, an open book called ATT&CK, and a picture frame with a question mark.](maps/module-06.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-06.html)

Somebody gives you a tip. Do you believe it? You know something that could help a neighbour. Do you pass it on? 📌 The street is empty, and it fills up with your answers: a noticeboard, labels, a gate, and a person who signs. The page and the PDF explain every word. Build first, though: they give the endings away.

[← Module 5](module-05.md) · [Interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-06.html) · [PDF](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/Module%206%20Cheat%20Sheet.pdf) · [All modules](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/index.html) · [Module 7 →](module-07.md)

## 🧱 How we built it

This part gives the labs away. If you want to be surprised, build first and come back after Lab 60.

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The noticeboard behind glass | MISP | A platform where organisations write down what they've seen of attackers. One door leads in, none leads out. | Lab 51 |
| 2 | The two neighbours | Sharing group | The group is a list of funds that may read. Nordvik has signed the rules. Aurora hasn't yet, and doesn't even notice that a note exists. | Lab 52 |
| 3 | The first real note | PayoutPhish | MISP calls a note an event, and each line on it an attribute. A switch on every line says whether a machine may raise an alarm because of it. | Lab 53 |
| 4 | The coloured labels | TLP and PAP | TLP: who may know it? PAP: what may they do with it? A label is a request, not a lock, so it has to fit the reach. | Lab 54 |
| 5 | The book of tricks, and an empty frame | ATT&CK | A public catalogue of the ways attackers work. Three of its entries hang on the note. Nobody can prove a name, so the frame stays empty. | Lab 55 |
| 6 | The milk carton | Ageing | Every line loses points day by day. From 45 it's active, below 30 it's expired. Somebody has seen it again? Then the clock starts anew. | Lab 56 |
| 7 | The open case | Case slip | n8n, the post room program, asks the board about every new case and leaves a slip: known, nothing found, or no answer. | Lab 57 |
| 8 | The garden gate | Five gates | Kind, label, ours, marked by a person, new. `promote.py` takes the facts of a case through all five and proposes what's left. It can't release anything. | Lab 58 |
| 9 | Maja's stamp, and the guard's sheet | Watchlist | Maja releases a note. Then Wazuh, the detective, watches for what's on it, as long as it's fresh. The guard calls. They never block. | Lab 59 |
| 10 | The letter to the neighbour | Bulletin | One page: what to look for, and what they may do about it. It's written with Nordvik's own key, so it can't say more than Nordvik may see. | Lab 60 |

### Lab 51: A place for what we know

**The problem:** Elin, who's responsible for security at your fund, Lindqvist, comes back from a meeting with two other pension funds. Members of Nordvik get mails about a payout, and the form behind the link looks like **yours**. You know the address that broke into your payout server in November. Neither of you had told the other. So you set up a noticeboard: **MISP**, a platform where organisations write down what they've seen of attackers.

**What may reach the board, and what may the board reach?** The answer: One door leads in. No way leads out.

- **What we do:** Put MISP and its helpers into a closed network, and let one small web server, the glass door, stand in front.
- **Sounds right, but:** "The certificate is homemade. I'll switch the check off, and the error goes away." The connection is still encrypted, but nobody checks any more **who** is answering. Your key goes to whoever stands behind the glass.
- **Why:** Ways in and out are easy to decide before you switch something on. For a system that's already running, many teams need weeks.
- **How:** (1) Five containers. Four of them stand in the network `cti-db`, which has no connection to the outside: MISP itself, its database, its helpers, and a notepad for jobs that wait. (2) Only the fifth, nginx, can be reached. It speaks https and shows a certificate, the ID card of a web address. You issue it yourself, with the names of the door in it. (3) Our tools get this certificate and trust it alone. So the check stays on.
- **How you know it works:** Asked from inside MISP's container, the database is `found`, and for the internet it says `no way out`. Through the door, MISP answers with its version, `3.0.1`.

```text
internal: true
```

### Lab 52: Who can read this?

**The problem:** Two funds would like to read along. Nordvik has signed the rules for sharing. Aurora wants to, but its lawyers are still reading. Maja, who leads your team, pins up a harmless test note, meant for you and Nordvik. A minute later Nordvik writes: "We can read it!"

**Are you finished?** The answer: No. Now ask with Aurora's key.

- **What we do:** Give everybody the smallest role that fits their work, put the funds that may read into a **sharing group**, and test the no as well as the yes.
- **Sounds right, but:** "Nordvik knows its partners. Let them bring in others by themselves." You trust Nordvik, and Nordvik trusts somebody you've never met. Friends of friends are how secrets travel. So the switch `extend` is off.
- **Why:** Two different questions need two different answers. The role says what somebody may **do**, the group says what they may **see**.
- **How:** (1) Tomas, the analyst, may write but not publish. Maja may. Publishing means: this note is finished, and only then can others see it. The partners may only read. (2) Maja founds a group for you and Nordvik. (Its name ends in CTI, short for knowledge about attackers.) (3) A small tool asks for the same note with Maja's key, with Nordvik's and with Aurora's.
- **How you know it works:** Before publishing, only Maja sees the test note. Afterwards Nordvik `sees` it too, and Aurora `sees nothing`.

```text
bash tools/misp-who-sees.sh EVENT
```

### Lab 53: All of it is true

**The problem:** Nordvik's security lead sends what she has collected, and you add what you know. Every line is true. But a machine will read this note later, and it will raise an alarm for each line that you allow.

**Which lines may set off an alarm on their own? Tick them.** The answer: The address that got into our server; The fingerprint (hash) of that file; The link to the fake form.

- **What we do:** Write down everything that's true, and decide for every single line whether a machine may act on it.
- **Sounds right, but:** "The more lines may ring, the better the note." Every alarm about nothing costs trust. Five lines that somebody stands behind are still read in three months. Five hundred doubtful ones aren't.
- **Why:** "True" and "good enough for an alarm" are two different things. What many honest people share helps a reader and misleads a machine.
- **How:** (1) The note is a file, `payoutphish.json`, and a tool hangs it on the board. Each line has a number that never changes. The tool compares them, so nothing hangs there twice. (2) Each line gets a type, such as address or domain. The type decides who will find it later. (3) Each line gets the switch `to_ids`. On means: an alarm is allowed.
- **How you know it works:** Six lines on the board, five "detection-ready": your three, the sender of the mails and the fake domain. Only the file name stays quiet. The mail provider isn't one of the six.

```text
"to_ids": false
```

### Lab 54: Two colours for one note

**The problem:** Tomas wants to send the note to Nordvik right away. Maja raises an eyebrow. "And what may they do with it?" Two labels answer that, all over the world. **TLP, who may know it:** red = only the people you give it to. Amber = their organisation, and customers who need it for protection. Green = the whole community. Clear = everybody. **PAP, what may be done:** red = search quietly in your own logs. Amber = also ask others about it. Green = also block it. Clear = anything legal. Nordvik should warn its members and block the address. The attacker shouldn't read about it.

**Which pair do you choose?** The answer: TLP amber, PAP green.

- **What we do:** Put exactly one label of each kind on every note, and let a tool compare the TLP label with the note's **reach**, the setting that decides who can open it.
- **Sounds right, but:** "A partner sent us an address with TLP green. Green means go, so we block it." TLP is only about knowing. If the same note says PAP red, blocking would show the attacker that somebody has noticed. Then they take another address.
- **Why:** A label is a request, and only the reach is a lock. A red note in an open group can be read by the whole group.
- **How:** (1) Write down what each colour means in your house, on one page. (2) Switch on MISP's own label sets instead of typing labels. Some of them carry a number that you'll need for the use-by date. (3) Before a note is published, `labelcheck.py` reads its labels and its reach. TLP red in a group, two TLP colours or none: each is a complaint.
- **How you know it works:** The tool says `label and reach agree`.

```text
uv run python tools/labelcheck.py EVENT
```

### Lab 55: A name from the internet

**The problem:** An address changes within an hour. Habits don't: how somebody gets in, what they do next. A public catalogue called **ATT&CK** gives every such trick a number. You can prove three tricks from your logs and from Nordvik's report. Then Nordvik writes: "The sender belongs to a group called Silver Heron. That's what the internet says."

**What goes on the note?** The answer: The three tricks. The name goes to the open questions, with its source.

- **What we do:** Connect the note with the tricks you can prove, and write down openly what nobody knows.
- **Sounds right, but:** "I found the number T1656 in a blog, and MISP offers it, too. So it's right." It was right once. ATT&CK has withdrawn it: `use T1684.001`. MISP keeps old numbers for old notes, and it doesn't warn you.
- **Why:** How they did it helps everybody to watch for it. Who they are is a serious accusation, and you have no proof.
- **How:** (1) The three: a link in a mail, guessing passwords, and signing in with a real account. (2) Write each into a file, with its number, why you think so, and how sure you are. Put it where it belongs. The link in the mail fits the whole note. Guessing passwords fits one address only. (3) The tool looks up each number in our own copy of ATT&CK first. One withdrawn number, and nothing at all is connected.
- **How you know it works:** Three times `connected`. Under "Attribution", the field for the name, MISP says `None stated`.

```text
uv run python tools/misp-context.py cti/context/payoutphish.json
```

### Lab 56: Eleven thousand addresses

**The problem:** Maja remembers her last job: a list of eleven thousand bad addresses, and nobody ever took one off. One Monday the whole company couldn't reach its own tax adviser. The adviser had a new provider, and with it an address that somebody had used for spam four years earlier.

**How do you keep your board from ending like that?** The answer: Let the trust in a line fall day by day, faster if you were less sure.

- **What we do:** Give every line a **confidence**, how sure we are, and let MISP turn it into points that get fewer every day.
- **Sounds right, but:** "It has expired, so it's harmless." It only means that we don't know any more. If somebody really sees it again, it counts again at once.
- **Why:** Attackers rent an address for a few days, and then somebody else gets it. What was true in November may hit a bakery in March.
- **How:** (1) A label sets the start: "high" is 95 points, "moderate" is 55, "low" is 0. Zero on purpose: "low" is a rumour, and a rumour shouldn't set off an alarm. You can still write it down. (2) The points fall from the day somebody last saw it. From 45 up, the line is active. From 30 to 44, Tomas looks at it once a week. Below 30 it's expired. So "high" lasts about 42 days, and "moderate" about 19. (3) If you see it again, report a **sighting**. The clock starts anew.
- **How you know it works:** Three practice lines, last seen 3, 30 and 60 days ago: `active`, `review`, `expired`. One sighting later, the oldest has 95 points again.

```text
bash tools/misp-seen.sh VALUE SOURCE
```

### Lab 57: A slip of paper

**The problem:** Priya works the night shift. A new case opens: a failed login, one of dozens. Has another fund already written something about this address? n8n, the program that opens the cases, asks the board by itself and leaves a slip in the case. But tonight the board is asleep, and n8n gets no answer.

**What does Priya find on her desk?** The answer: The case, with a slip: "No answer. Please look yourself."

- **What we do:** Let n8n ask the board once for every new case, and leave one of three slips: known, nothing found, no answer.
- **Sounds right, but:** "On other nights the board answers, and finds nothing. Then the slip can say: no known threat." It sounds professional, and Priya hears "all clear". Nobody has checked this address. It just isn't written down. So the slip says: "Nothing found. That doesn't mean harmless."
- **Why:** A hint helps only if it says how far it reaches. So even the slip for a hit ends with "a hint, not a verdict".
- **How:** (1) n8n gets an account of its own that can only read, and a key that can only read. (2) It asks about things and never about people. A member's number isn't sent, because it would end up in another system's log. (3) The question runs on a side branch of the workflow, with no line back. Whatever fails there, the case is already open.
- **How you know it works:** For the attacker's address the slip says `1 known`, with points and labels. For a new one it says `nothing found`. With the glass door closed it says `no answer (not reached)`.

```text
const ASK = ["ip", "domain", "url", "mail", "hash", "filename"];
```

### Lab 58: Five questions, one order

**The problem:** In a case about the member portal, Tomas finds a second fake page. Nordvik should know. In the same case stand a member's number, the name of one of your machines, and an address that's already on the board. A program will take every fact to a gate with five questions.

**Which question should come first?** The answer: What kind of thing is it?

- **What we do:** Write the five questions down in a fixed order, teach them to a tool, and let the tool only **propose**.
- **Sounds right, but:** "Just send them the whole case. It's quicker." It is quicker. Until a member's name turns up in a partner's mailbox. Nobody can take it out again.
- **Why:** The first question needs no judgement, so nobody can get it wrong on a bad day. What needs judgement comes later, and the last look is a person's.
- **How:** (1) The order: which kind, how strict is the label, is it ours, has a person marked it as an IOC (a trace of an attack), is it new. (2) A form checks what's left, also the sentence that Tomas typed. If there's a member's number in it, nothing is written. (3) The proposal hangs on the board for your own team only. The form knows one decision, "proposed". So the tool couldn't release anything even by mistake.
- **How you know it works:** Before Tomas marks anything, every fact `stays here`. Afterwards the fake page `goes to the board`, and the known address is only reported as seen again.

```text
"decision": { "const": "proposed" }
```

### Lab 59: Faces for the guard

**The problem:** At many tills hangs a sheet with a few photos: "If you see one of them, call the manager." Your detective Wazuh can have such a sheet, a **watchlist**. A colleague has an offer on the screen: "200,000 bad addresses, one click!" Tomas would like to add his proposal from this morning.

**What goes on the sheet?** The answer: What a second person has signed, if it's still fresh.

- **What we do:** Let a second person release each note, and make the watchlist from the released and fresh ones, never by hand.
- **Sounds right, but:** "The alarm says that a computer opened the fake page. So it's infected." You know that somebody opened a page, and that's all. The sheet gives you a reason to look. What happened is for the person with the case to find out.
- **Why:** On this sheet a mistake becomes an alarm. So everything on it has to have a name behind it and an end.
- **How:** (1) `misp-release.sh` refuses a note that Maja wrote herself. Then it opens the note for the group, compares label and reach, and publishes last, because each change takes a note down again. (2) `watchlist.py` asks the board for released lines and looks at each once more: is it released, fresh, and not ours? Behind each entry stands the number of its note. (3) Four Wazuh rules belong to it: one recognises the lines of the web gate, which writes down every page that somebody opens, and three look things up in the lists. They raise an alarm and never block. A new list needs a new container, because it's copied in at the start.
- **How you know it works:** Test lines show it: the page `lindqvist-members.test` sets off rule `100201`, and `weather.test` sets off nothing.

```text
uv run python tools/watchlist.py
```

### Lab 60: It can't be called back

**The problem:** Nordvik would like a letter, a **bulletin**: what to look for, and what they may do about it. On your board hang notes for Nordvik, and others that only your own team may see. What Nordvik has read once, you can't take back.

**How do you keep the wrong lines out of the letter?** The answer: Ask the board with Nordvik's key.

- **What we do:** Write the letter from what this partner can see anyway, and let Maja release it like any other note.
- **Sounds right, but:** "Maja has released it. So it may still go out today." Her stamp is from the past. If nobody has seen a line for 60 days, the stamp is still there, and the line is missing from letter and watchlist: `expired`.
- **Why:** A tool that never gets a secret doesn't have to be careful with it. That's stronger than any filter.
- **How:** (1) `bulletin.py` asks with the partner's key, and leaves out what has expired. (2) The strictest label of all lines stands at the top and at the bottom. Links are written so that nobody can click on them: `hxxps://evil[.]test`. (3) Tomas pins the letter to the note. That takes the note down, until Maja has read the letter and signs.
- **How you know it works:** You read the letter on the board with Nordvik's own key. And Elin gets a page of numbers: in one night with nine cases, the board knew the address in two.

```text
lines = scored(args.partner, {"to_ids": 1, "published": 1, "includeEventTags": 1})
```

## 🔌 One small slip

| What somebody does | What happens |
|---|---|
| **A friendly number.** Tomas looks for a small circle and picks reach number 1 for a test note. In MISP it's called "This community only". | **The wrong person can read it.** For MISP, "this community" is everybody with an account on this server. The name sounds like a few friends, and it's the whole hall. Only a test with somebody who must get a no shows it. **What you see:** `aurora   sees: Test note for the group` (Lab 52) |
| **The member in the sentence.** Tomas proposes the fake page and explains it nicely: "Member LPM-374795 forwarded us a mail with a fake portal". All five questions of the gate are about facts, not about this sentence. | **It gets noticed in time.** The form behind the gate knows what a member's number looks like. It doesn't know names, though. "Mrs Andersson forwarded us a mail" would pass, and then only Maja's reading is left. **What you see:** `Refused. Nothing was written, nothing was sent.` (Lab 58) |
| **The strictest sticker.** A practice note goes to the group. To be on the safe side, Tomas labels it TLP red (only for the people it was given to). Then Maja publishes it with MISP's own button, without our tool. | **The wrong person can read it.** MISP doesn't compare the label with the reach. `labelcheck.py` does, and our release tool runs it. Whoever goes past the tool goes past the check. **What you see:** `nordvik  sees: Practice note for the labels` (Lab 54) |
| **The wrong drawer.** Tomas adds a new address to the note, and picks the type "domain" by mistake. | **Somebody relies on something that isn't there.** MISP takes it without a word, and the note looks complete. But whoever asks the board for addresses gets nothing back. Everybody believes that it's taken care of. **What you see:** `{"Attribute":[]}` (Lab 53) |
| **The lost ID card.** Somebody tidies up and puts the certificate of the board, the ID card of its glass door, into another folder. Then the door is started again. | **It gets noticed in time.** The door would rather stay shut than open without an ID card. That's annoying, and it's noticed at once. If it quietly opened without encryption, nobody would see the difference. **What you see:** `lq-misp-nginx   Exited (1)` (Lab 51) |
| **Two quotation marks.** On the watchlist, somebody removes the quotation marks around the link. Wazuh starts, and everything is green. | **Somebody relies on something that isn't there.** Wazuh cuts each line at the first colon. Now the guard looks for a page called `https`, and nobody ever visits that. No alarm looks like a quiet day. Only a test line shows it. **What you see:** `WRONG (expected 100202)   none  level  0` (Lab 59) |
| **Something slipped in.** Maja released a note yesterday. Today Tomas pins a letter to it, and doesn't tell her. | **It gets noticed in time.** Every change takes a note down until it's released again. Nordvik loses the whole note for a while, and that's the price. In return nobody can quietly change what Maja has signed. **What you see:** `nordvik  sees nothing` (Lab 60) |

## 🧩 Your turn: would you act on it?

1. **A tip from Aurora.** Aurora calls, and they're upset. Their members got fake bonus mails. "They came in through `192.0.2.25`. We've seen it in our own logs, we're completely sure. **Put it on your watchlist!**" **What do you want to know first?**

<details><summary>One way to answer</summary>

Whose address is it? You find: You look into `cti/own-house.json`, the list of what belongs to Lindqvist. `192.0.2.0/24` is on it. The address is **your own mail server**, which only passed the mails on. *What do you do with the tip?* Write it down for readers, with the switch for alarms off. "We're sure" is about what they saw. It isn't yet about what it means. (Labs 53 and 58)

</details>

2. **A letter for one reader.** Aurora has signed the rules by now. You've written a warning only for them, TLP amber+strict: only for colleagues in their own organisation. Tomas wants to pin it to the PayoutPhish note, "because everybody looks there anyway". **What do you check before he does?**

<details><summary>One way to answer</summary>

Who can read the note that it will hang on. You find: `misp-who-sees.sh` answers for PayoutPhish: `nordvik  sees: PayoutPhish …`. Nordvik would read the warning, too. *Where does the letter go?* On a note of its own, in a group with only Aurora in it. Don't ask who it's meant for. Ask who can open it. (Labs 52 and 60)

</details>

3. **Forty out of a hundred.** This one needs Module 5. The laboratory there, Cortex, gives every address two values: a **score** (how bad would it be?) and a **confidence** (how sure are we?). For `203.0.113.200` its report says: score `40/100`, confidence `low`. The slip from the board says "nothing found". Tomas thinks: "Forty is something. Let's pin it up, then the others can keep an eye on it." **What do you read in the report before you answer?**

<details><summary>One way to answer</summary>

Its reasons and its limits. You find: The reason: "Same block as 203.0.113.45/32". So it stands close to the attacker's address, and that's all. The limit: "A neighbour isn't an accomplice". *Does it go on the board?* Not yet. It stays in the case as a question. A suspicion is a question for your own case. On a board, others read it as an answer. (Labs 46 and 58)

</details>

4. **Seen yesterday, gone today.** A domain on your board is old, but yesterday a member reported it again. Tomas entered the sighting, and it jumped back to 95 points. This morning Maja released the note once more, and still the domain is missing from the watchlist: `expired`. **What do you look for?**

<details><summary>One way to answer</summary>

What has happened to this line since yesterday. You find: At eight o'clock, before Maja's release, Tomas added a harmless remark to the line: "Asked the hoster about it". MISP only counts a sighting that's **newer** than the last change. So it went back to the date in `last_seen`, two months ago. *How do you put it right?* Set `last_seen` to yesterday, the day of the report. How old a hint is depends on when somebody saw it, not on when somebody last typed something. (Lab 56)

</details>

5. **A new one: red jacket, please pass it on.** This one isn't in any lab. You have a cheese stall at the weekly market. At ten, a message arrives in the group of all forty stalls. It's been forwarded twice: "**Careful!! Somebody is paying with false fifties. Tall, red jacket. I think it's the new tenant above the bakery. PLEASE PASS IT ON!**" **What do you ask first, and whom? What do you pass on, to whom, and what stays with you? What does it cost if you're wrong, in both directions?**

<details><summary>One way to answer</summary>

**Ask the person who saw it**, not the one who forwarded it: did you hold the note yourself? When? How did you notice that it was false? **Pass on what others can check:** false fifties, today, and what's wrong with the paper. Say who has seen it, and until when the warning holds, such as "until tonight". **Leave out the tenant.** "I think" is a guess about a person, and forty people would read it as a fact. The jacket isn't much better: how many red jackets are there at a market? **To whom:** the stalls get what helps them check their notes. The suspicion goes to one place only, the police. **The price of waiting:** five minutes, and perhaps one more false fifty at somebody's stall. **The price of being too quick:** somebody who has done nothing can't buy bread in this street any more. And you can't call the message back.

</details>

## 💬 Explain it to a colleague

6. **Nordvik's security lead:** Your note is TLP amber. I'd like to show it to our mail provider, they could help. Why can't I just do that?

<details><summary>One way to answer</summary>

Amber covers your own organisation, and customers who need it to protect themselves. Your mail provider is neither. Tell us what they'd need. Perhaps one line is enough, and we can give that one a milder label. We decide it on purpose, because the way back doesn't exist. (Lab 54)

</details>

7. **Elin, security at your fund:** The board of directors wants a name. Who did this?

<details><summary>One way to answer</summary>

We know how they did it, and we know what to do about it. Who it was, we can't prove. There's a rumour with a name in it. We've written it down as an open question with its source. If we said that name out loud, others would quote us. (Lab 55)

</details>

8. **Tomas, in a hurry:** I've found it, I've checked it, I'm sure. Why do I have to wait for Maja?

<details><summary>One way to answer</summary>

Because it goes to other people, and it can't be called back. You've looked at the facts. Maja looks at the note with a stranger's eyes: is there a name in it, does the label fit? It costs us time, and sometimes that hurts. If it's urgent, call her. (Labs 58 and 59)

</details>

## ⌨️ Commands you used

Always from `~/lindqvist-soc`. Where you see a gap, such as `"..."`, fill it in yourself.

| Command | What it does |
|---|---|
| `docker compose --profile cti up -d --wait` | Wakes up the noticeboard; the first start takes a few minutes |
| `bash tools/misp-who-sees.sh EVENT` | Asks with everybody's own key who can read this note |
| `uv run python tools/ageing.py EVENT` | Shows how fresh each line is, and how many days it has left |
| `bash tools/misp-seen.sh 203.0.113.45 "case 53"` | Says "I've seen it again", and the clock starts anew |
| `uv run python tools/promote.py 53 --sure high --why "..." --send` | Proposes what a case has found; leave out `--send` to look first |
| `bash tools/misp-release.sh EVENT` | Maja checks and releases; publishing comes last |
| `uv run python tools/watchlist.py` | Writes the watchlists anew, from what's released and fresh |
| `docker compose --profile wazuh up -d --wait --force-recreate wazuh.manager` | Gives the detective the new lists; `restart` isn't enough |
| `uv run python tools/bulletin.py nordvik --out cti/bulletins/december.md` | Writes a letter with exactly what this partner may see |

## 🔑 Key words

| Word | Meaning |
|---|---|
| MISP, CTI | The noticeboard / knowledge about attackers (cyber threat intelligence) |
| Event, attribute | A note on the board / one line on it |
| `to_ids` | The switch on a line: a machine may raise an alarm because of it |
| IOC | A trace that points to an attack, marked by a person |
| Reach, sharing group | Who can open a note / a list of organisations that may read it |
| TLP, PAP | Who may know it / what they may do with it |
| ATT&CK, attribution | The catalogue of tricks / saying who did it |
| Confidence, decay, sighting | How sure we are / points that get fewer every day / "I've really seen it again!" |
| Candidate, release | A proposal that only we can see / a second person's yes |
| Watchlist, CDB list | What Wazuh looks out for / its file, one `key:value` per line |
| Defang | Make a link unclickable: `hxxps://evil[.]test` |

## 🩺 Common errors and their fixes

| You see | Why | Fix |
|---|---|---|
| MISP doesn't answer (…). Is it awake? | The noticeboard is asleep or still starting | `docker compose --profile cti up -d --wait` (Lab 53) |
| Nordvik suddenly sees nothing | Every change takes a note down until it's released again | `bash tools/misp-release.sh EVENT` (Labs 52, 60) |
| nobody has marked it as an IOC | In TheHive, the switch only counts after Save | Turn on **IOC** and click **Save** in the yellow bar (Lab 58) |
| The guard doesn't know a new entry | Lists are only copied into a new container | `up -d --wait --force-recreate wazuh.manager` (Lab 59) |
| left out: … (expired) | Nobody has seen it for too long | Seen it again? `bash tools/misp-seen.sh VALUE SOURCE` (Labs 56, 59) |

## 💼 Interview questions

1. **"What does your automation do when the threat intelligence platform is down?"** "The case opens anyway, and a note in it says that the platform didn't answer. A lookup is a help, so it must never hold up the work. And "no answer" must never look like "nothing found"." (Lab 57)
2. **"How do you decide whether an indicator is still good?"** "Each one starts with a confidence and loses points every day. High confidence lasts about 42 days, moderate about 19, and only a real sighting starts the clock again. What has expired isn't used for alarms, but we keep it to look things up." (Lab 56)
3. **"What does threat intelligence bring you?"** "I can show it in numbers: in one night, the board already knew the address in two of nine cases, and we've warned a partner about two attacks. Two notes went out, both released by a second person." (Lab 60)

## 📌 What you built, lab by lab

| Lab | What you added |
|---|---|
| 51 | MISP behind glass: five containers, one certificate |
| 52 | Who may read what? Four roles, two neighbours, one group |
| 53 | The first note: PayoutPhish, from a file onto the board |
| 54 | TLP and PAP: the coloured corner on every note |
| 55 | Which trick is it? Techniques and the bigger story |
| 56 | A use-by date for everything we know |
| 57 | n8n asks the board, and a slip lands in the case |
| 58 | Five gates between a case and the noticeboard |
| 59 | Maja signs, and Wazuh watches |
| 60 | Milestone: a night with the board, and the first bulletin |

## 📁 Your project folder

| Folder | What is in it |
|---|---|
| `cti/` | people.json, labels.json, ageing.json, own-house.json and the notes in events/ |
| `cti/candidates/, bulletins/, watchlists/` | Amber, so not in Git |
| `tools/` | misp-*.sh, ageing.py, labelcheck.py, promote.py, watchlist.py, bulletin.py, ctireport.py |
| `docs/` | cti-labels.md, cti-decay-policy.md, cti-promotion.md |
| `detections/wazuh/` | lq_cti_rules.xml, four rules for the watchlists |
| `reports/` | 06-shared-intelligence.md, the scoreboard |

Fell behind, or something got tangled? No stress: [snapshot lab-60 on GitHub](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-60).

## 👉 Next: Module 7, AI-Assisted SOC Triage with Guardrails

Your SOC can receive, sort, examine, decide and share. And everything it does has to be written down by somebody. In Module 7, an AI moves in as a trainee. 🤖 But first you'll write down what it may see, what it may do, and what it must never decide.
