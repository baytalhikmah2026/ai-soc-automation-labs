# Module 10 Cheat Sheet: Sovereign Deployment, Decentralized Research, Review Board & Capstone

[![A green island in the sea with a stone wall at the back. Four lanterns stand on the wall. Along it, from left to right: a pantry shelf with best-before dates, a map with three thick arrows leading out, a hatch as the only opening, and a lighthouse with a sealed envelope in front of it. At the front: an open suitcase with labelled boxes, a table with scales, a folder with tabs on a lectern, three stools and an easel with one page, and a pier with a barrier and a small boat. Nordvik's small island lies across the water.](maps/module-10.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-10.html)

Your house stands on its own island now. 🏝️ You know every pipe and who looks after every part of it. There's only one hatch in the wall, a packed suitcase by the door, and a folder that Elin has signed. And when a night came that nobody had ever seen, your platform noticed it. You didn't learn a street by heart. You learned to drive.

[← Module 9](module-09.md) · [Interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-10.html) · [PDF](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/Module%2010%20Cheat%20Sheet.pdf) · [All modules](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/index.html)

## 🧱 How we built it

This part tells you how Labs 91 to 100 turned out, so do the labs first. The envelope from Lab 100 stays closed, even here.

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The pantry with best-before dates | Version matrix | Every part with its licence, its version and the day the repairs end. The red jar is a database that gets none after January 2027. | Lab 91 |
| 2 | The map with the thick arrows | Data flows | Every way that data takes, with a reason. The thick arrows leave the house, and each of them needs somebody who decided it. | Lab 92 |
| 3 | The suitcase by the door | Offline manifest | Everything you need to build the house again without the internet, with fingerprints. Never a key. | Lab 93 |
| 4 | The only opening in the wall | The hatch | All desks stand in rooms without a way out. People come in here, to one fixed desk each. No desk can ask the hatch to go anywhere. | Lab 94 |
| 5 | The scales for tips from outside | Research intake | A letter for the source and a number for the information, always apart. Three reports from one origin are one source, not three. | Lab 95 |
| 6 | The barrier at the pier | Sharing gate | Notes for partners are about the attacker, never about us. The gate reads every title, comment and time before Maja can release anything. | Lab 96 |
| 7 | The folder with tabs | Evidence pack | 16 rules from GDPR, DORA and the AI Act: 7 can be shown, 6 partly, 3 are open. Elin signs, and a fingerprint notices every change after that. | Lab 97 |
| 8 | The four lanterns on the wall | Four shifts | Four desks take turns, because the computer can't keep them all awake. At the end, you count. | Lab 98 |
| 9 | Three stools and one page | Review board | Elin, Maja and Jonas hear about eight weak spots, and have to say yes or no. | Lab 99 |
| 10 | The lighthouse and the sealed envelope | The last night | A night with another hour, account and address, and its solution in a sealed envelope. Your rules saw all 12 lines of the break-in. | Lab 100 |

### Lab 91: A cup of tea and a question

**The problem:** Your house is built from 26 images, ready-packed programs from many makers. Elin, who's responsible for security at the whole fund, stands in the door with her tea. "If one of them stops repairing their program tomorrow, who tells us?" So far, nobody would.

**What would you write down about each part? Say it in your own words first, then choose.** The answer: Its licence, its end date, and what it fits with.

- **What we do:** Write one line per part: version, licence, the day the repairs end, and what it fits with. Then let a test compare the list with what's really running.
- **Sounds right, but:** "There's a version 9 of the database, so let's take it." Elasticsearch, the database behind the case desk and the laboratory, gets no more repairs for version 8 after 15 January 2027. The case desk (TheHive) could move to 9. The laboratory (Cortex) only takes 8, and the two share one database. Once a new version has touched the data, there's no way back to the old one.
- **Why:** Depending on others isn't bad. Not knowing about it is. With the list, you hear about an end date while you can still choose.
- **How:** (1) Let Docker, the program that starts everything, name the images. The 26 make only 21 parts, because some parts need several. (2) For each part, look up the end date and what it fits with. If there's no date, write `null`, and don't make one up. (3) A small tool names whatever ends within 60 days. The test compares each version with `compose.yaml`, the file that says what gets started.
- **How you know it works:** Put version 9 into the settings, and two tests turn red. One of them says why it can't work: `Cortex needs Elasticsearch 8.0 to 8.99, and not 9.6.0`.

```text
uv run python tools/matrix.py
```

### Lab 92: One sentence for the annual report

**The problem:** "Nothing leaves our house." Elin would love to write that. All the programs run on your own computer, so it sounds true.

**How do you find out whether it is?** The answer: Draw every way that data takes, and ask who decided it.

- **What we do:** Write down each way with five answers: from where, to where, what, about whom, and why. If it leads outside, add the name of the person who said yes.
- **Sounds right, but:** "It all runs on our own computer, so nothing gets out." Wazuh, the detective who watches the servers, asks its maker once a day whether there's a newer version. That's switched on unless somebody switches it off. Nobody had, because nobody knew.
- **Why:** Sovereign sounds like kings and flags. It only means that you decide where your data goes. A way out is fine if somebody has decided it.
- **How:** (1) List the ways. There were 28, and three of them led outside: notes for partners, updates coming in, and Wazuh's daily question. (2) Let a tool draw the map from the list. It also names each way out that nobody has decided. (3) Let a test compare the map with what gets started. A new container that isn't on the map turns it red.
- **How you know it works:** The tool says `wazuh.manager to makers: nobody has decided this`. And when you ask Wazuh itself, it answers `"update_check": true`.

```text
uv run python tools/flows.py
```

### Lab 93: A digger in front of the building

**The problem:** It has cut the cable. Your platform goes on running, because it lives in the house. Then a computer breaks. Docker wants to fetch the programs again, and the shop is on the internet.

**You pack an emergency suitcase for that day. What goes in? Tick everything that belongs.** The answer: The packed images of all programs; Your own project, with its history; Python and its packages; The AI model.

- **What we do:** Write a list with the fingerprint of each image, pack what's on it, and open the suitcase once while the internet is still there.
- **Sounds right, but:** "The version numbers are on the list, so we'll recognise the right programs." A version is a label, and a label can be moved to something else. The digest is a fingerprint that's worked out from the contents. The same digest means the same program.
- **Why:** A suitcase that nobody has ever opened is only a hope. And in a year, the fingerprint tells you whether what's inside is still what you packed.
- **How:** (1) Write down the name and the digest of all 26 images. The list goes into Git, the heavy files onto a disk. (2) Save an image into a file, and take the fingerprint of that file, too. (3) Practise it. Delete the image of the practice mailbox, forbid Docker to use its shop (`--pull never`), check the file, and load it back.
- **How you know it works:** Before loading: `No such image`. After it: `Healthy`, with the same digest as before. If one byte in the packed file changes, the check says `not the archive that we packed`.

```text
docker compose --profile soar up -d --wait --pull never mailpit
```

### Lab 94: What a burglar does first

**The problem:** Imagine that somebody has got into n8n, your post room, where every alert passes through. The first thing they do is phone home. They fetch more tools, and then they carry your data out. At the moment, nothing stops them.

**What do you change?** The answer: Take away the way out, and leave one hatch for people.

- **What we do:** Put all desks into rooms without a way out. One small program, the hatch, stands in the outer wall and hands things in, always to the same desk.
- **Sounds right, but:** "A rule now forbids open doors, so we don't need a wall." A rule only reads the plan. Put n8n into an open room, start it without asking, and the internet answers at once. The wall stops people. The rule notices when somebody wants to build a door.
- **Why:** When the way in has failed, the way out is the last thing between your data and the street. Most attacks need it twice: once for the tools, once for the loot.
- **How:** (1) Mark the network of the desks as `internal`. Docker then builds it without a way to the outside. (2) Let people in through the hatch. It connects each door number with one desk, and no desk can send it anywhere else. (3) Let a rule read the plan of the whole house. It names everybody who stands in an open room and isn't on the short list of exceptions, each with its reason.
- **How you know it works:** Ask from inside n8n for a computer on the internet. Before, you got its address. Now you read `server can't find example.com`. And you can still get in yourself.

```text
internal: true
```

### Lab 95: Three letters, one address

**The problem:** Nordvik, a pension fund you work with, warns you about `203.0.113.45`. So does a blogger, in capital letters. So does somebody in a public forum, who "found it on some blog".

**How much do you believe it? Give your reason before you look at the choices.** The answer: Nothing yet. Who saw it, and did we?

- **What we do:** Give each source a letter before it writes to you. Give each tip a number after you've checked it. And put a name and a reason under every decision.
- **Sounds right, but:** "Good source, half a proof. Let's call it medium." In one word, you can't tell a good friend who's wrong this time from a gossip who happens to be right. So the source gets a letter and the information gets a number, and they stay apart.
- **Why:** Knowledge from many small places makes you independent of one big supplier. The price is that nobody has sorted it for you.
- **How:** (1) Decide beforehand how reliable each source is, from A (always right) to E (almost never), with F for "we can't say". Afterwards, the content would impress you. (2) Ask who has seen it themselves. Then look the address up in your own alerts. (3) Write addresses so that nobody can click on them by accident: `203[.]0[.]113[.]45`. Text from outside is something you read, and never an order.
- **How you know it works:** The address stands in nine alerts of your own practice night. So Nordvik's tip becomes `B2`: usually reliable, probably true. The forum's becomes `E4`, and it's put aside.

```text
uv run python tools/intake.py hunt nordvik-1
```

### Lab 96: A note for the neighbours

**The problem:** You share a noticeboard with other pension funds. One of your notes there says: "Guessed passwords on our payout server, then got in". Every word is true. And a stranger now knows that you were hit, and where.

**Which sentence would you hang up instead?** The answer: "Guesses passwords of service accounts, one every 20 seconds".

- **What we do:** Write about the attacker, never about yourselves. And let a gate read every title, comment and time before Maja, who leads the team, can release a note.
- **Sounds right, but:** "Let's share the numbers of the affected members as a hash. Nobody can read that!" A hash is a fingerprint of the number. There are only a million possible member numbers, so a computer simply tries them all. In Lab 96, it needed 1.6 seconds.
- **Why:** A partner can use the way an attacker works. Case numbers, exact times and machine names are of no use to them. Collected over months, they tell how many bad nights you've had.
- **How:** (1) Read your notes with the partner's own key. Only that shows what really arrives there. (2) Let a tool do what can't go wrong: cut out case numbers, and turn the exact time into a day. A person rewrites the sentences. (3) Build the check into the release itself, so that nobody has to remember it. And nothing is sent: Nordvik comes in through the hatch with its own key, and fetches the note.
- **How you know it works:** A note had the right label, but its title mentioned a mail "that a member forwarded". The gate said `Not released.` With a better title, it went out.

```text
uv run python tools/shareable.py look EVENT --as nordvik
```

### Lab 97: The question nobody likes

**The problem:** "Are you compliant?" asks the auditor. In their bag: GDPR for data about people, DORA for keeping financial companies running, and the AI Act. All of them are rules of the EU.

**What do you hand over?** The answer: For each rule the file that proves it, or a line about what's missing.

- **What we do:** Turn each rule into a plain question. Next to it, link the file that answers it, or write down what's missing. Then Elin reads the page and signs it.
- **Sounds right, but:** "The tool has checked all the files, so it can write: compliant." A program can see that a file is there. Whether what's in it is enough, a person has to judge, and in the end somebody who has studied law.
- **Why:** With a name under it, the page is more than a file. Somebody stands by it, exactly as it was on that day.
- **How:** (1) Write one line per rule: what it asks, which file shows it, what's missing. Sixteen lines were enough. (2) Give the tool only three words: can be shown, partly, open. (3) When Elin signs, the tool keeps a fingerprint of every proof. Later, it compares them with the files of today.
- **How you know it works:** 7 rules can be shown, 6 partly, 3 are open. When somebody changes how long case files are kept, the tool says `docs/retention.md: changed since 2026-12-23`. It doesn't forbid it. It makes you talk to each other.

```text
uv run python tools/compliance.py signed
```

### Lab 98: Four desks, and not enough beds

**The problem:** One break-in has to pass the detective, the case desk and the noticeboard, and in the morning somebody in the office writes the report. Your computer hasn't got the memory to keep them all awake. So they work in shifts, and at each change the next desk is still asleep.

**Morning comes. How do you know that no alert got lost?** The answer: Compare what went in with what came out.

- **What we do:** Play one break-in through four shifts. At every handover, ask what was passed on, what has to wait, and where it's waiting. At the end, count.
- **Sounds right, but:** "The case desk fetches its letters as soon as it wakes up." It doesn't fetch anything, it only takes in. n8n, the post room, knocks five times and gives up. Without the tray, its folder for undelivered letters, they'd be gone.
- **Why:** A relay race is seldom lost while running. It's lost when the baton changes hands. That's true for programs, and for tired people at the end of a shift.
- **How:** (1) Play the break-in while the case desk is asleep. Wazuh writes 15 alerts, and all 15 are in n8n's book, its list of everything that has arrived. Four of them become letters in the tray. The other eleven were repeats, or small things that are only noted. (2) Wake the case desk, and send the four letters again. (3) Compare both sides: 15 written and 15 in the book, four letters and four cases with the same numbers. We call this cashing up. The tool needs to know when the shift began, and that's in `tmp/shift-1`.
- **How you know it works:** It says `missing 0`. The letters waited in the tray for about 20 minutes, and then each one became a case.

```text
uv run tools/reconcile.py --since "$(cat tmp/shift-1)"
```

### Lab 99: Three people, twenty minutes

**The problem:** Elin will ask about money and responsibility, Maja about the bad nights, and Jonas, the data protection officer, about the members. You have one page. And you know of eight things in your house that aren't good.

**What do you do with the eight?** The answer: Show them all, with a reason, a name and a day.

- **What we do:** Say in three sentences what the house does, without a product name. Then show a picture, an honest list, and a question that can be answered with yes or no.
- **Sounds right, but:** "The board has accepted the risk, so we can tick it off." Without a day on it, accepted means forgotten. The old database stays for now. But on 11 January somebody looks again, and if nothing has changed by 31 March, the case desk and the laboratory each get a database of their own.
- **Why:** A worry that you carry alone turns into a decision that several people carry. For that, they have to see what they're deciding on.
- **How:** (1) Walk through the house with six questions, a method called STRIDE. Can somebody pretend to be somebody else, change something secretly, or say "It wasn't me"? Can something leak out or stop working? Can somebody get more rights than they should? (2) Link each answer to a file that shows it. (3) Give each weak spot a reason, a person and a real day. A test follows all the links and reads all the days.
- **How you know it works:** Write "trust us" where the proof should be, and the test says `no proof`. Write "soon" instead of a day, and it's red as well.

```text
uv run pytest -q tests/test_review_board.py
```

### Lab 100: The sealed envelope

**The problem:** The practice night has been played so often that you know it by heart: the hour, the account, the address. Your rules find the break-in every time. But what exactly have they learned? So you let a program roll the dice for a new night, and it writes the solution down, too.

**Who may see that solution before you've worked through the night?** The answer: Nobody who works on it, and that includes me.

- **What we do:** Let a program roll the dice for a new night and seal the solution. Work through it from the first alert to the report, and open the envelope at the very end.
- **Sounds right, but:** "We know the attacker. If we only look for that address, there'll be fewer false alarms." The numbers even look the same afterwards: 12 of 12 lines seen, three false alarms. But in the new night, the guesses drop from level 7 to level 5, in among the everyday noise. (The higher the level, the more serious it is.)
- **Why:** Whoever knows the solution searches differently, without noticing it. And a new address costs an attacker a few cents. New habits cost them weeks, so that's what a good rule describes.
- **How:** (1) Give the program a number. It rolls a day, an hour, an account and an address. The same number always gives the same night. (2) The 400 alerts become nine cases. Find the ones that share a machine and an account, and write your answer down. (3) A helper only says `right` or `not yet`. After that, play the raw lines of that half hour to Wazuh, and count how many it noticed.
- **How you know it works:** All 12 lines of the break-in were seen, with 3 false alarms in that half hour. One block, with one approval.

```text
uv run python tools/alertgen.py night --surprise 2027 --out data/last-night
```

## 🔌 In the storm

| What somebody does | What happens |
|---|---|
| **The cable.** The internet is gone. All the desks are awake. | **The house copes on its own.** No desk has a way out, so none of them misses it. It only gets serious when a program has to be fetched again. Then you need the suitcase. **What you see:** `internal: true` (Labs 93 and 94) |
| **The referee.** OPA, the small program that knows the house rules, has stopped. Tomas, who gets the hard cases, wants to block an address, and Maja has already said yes. | **It's noticed, and a person has to act.** Nobody says yes, so nothing gets blocked. Tomas sees the refusal and can wake the referee. The price: until then, no address can be taken off the list either. **What you see:** `403 {"result": "refused", "reason": "the house rules don't answer"}` (Lab 85) |
| **The whole computer.** At night, the computer that everything runs on switches itself off. | **It goes wrong, and nobody's told.** The smoke detectors stand in the house they watch, so no phone rings. It's one of your eight weak spots. In a real SOC, the watcher stands elsewhere. **What you see:** `(nothing at all)` (Labs 86 and 99) |
| **The trainee.** The AI that writes drafts stops in the middle of the shift. An alert about the payout file comes in. | **The house copes on its own.** The case opens anyway, only without a draft. A tool that helps is something different from a tool that you depend on. **What you see:** `#64  HIGH  Payout file changed outside the payout run (payout-01)` (Lab 68) |
| **The copied folder.** Somebody copies your project to another computer. On the way, the small program that carries Wazuh's alerts to n8n loses its right to run. | **It goes wrong, and nobody's told.** Both desks are awake. They just don't talk to each other. Only the cash-up finds it: 9 alerts written, 9 missing. So whoever takes over a shift counts first. **What you see:** `lq-wazuh-manager (healthy)   lq-n8n (healthy)` (Lab 98) |
| **The noticeboard.** MISP, the board that you share with the other funds, is asleep. A new case opens, with an address that nobody has checked. | **It's noticed, and a person has to act.** The case says honestly that it couldn't ask. If it said "nothing found", whoever has the night shift would go on to the next one. **What you see:** `Noticeboard: no answer (not reached). Please look yourself: 203.0.113.45` (Labs 57 and 98) |
| **Only for a moment.** A colleague gives n8n a door to the street, to load something quickly. Then the change is to go into the project. | **It's noticed, and a person has to act.** The rule reads the plan with every `make check`, the checks before a change goes in, and says no. But if your colleague starts it before that, the door is open until somebody checks. **What you see:** `n8n stands in front, and that room has a door to the street` (Lab 94) |

## 🧩 Your turn: nobody tells you which module helps

1. **Two cases with one name.** The morning after a night that nobody knew. Two cases have the same title: **Failed login on the payout server**. One has eight notes, the other has one. A colleague reaches for the first. "Eight! That's clearly the bad one." **What do you look at before you agree?**

<details><summary>One way to answer</summary>

Whether their accounts turn up in other cases, too. You find: The account from the case with one note stands in three more cases on the same machine: a login, two commands, a changed payout file. The account from the case with eight notes stands in no other. It fails every twelve minutes, from an address of your own house. *What do you tell your colleague?* "Take the quiet one. Notes count how often, not how bad". Loud isn't the same as serious. Ask what belongs together. (Labs 20, 39 and 100)

</details>

2. **No difference at all.** A colleague has made a detection rule narrower. Before: 12 of 12 break-in lines seen, 3 false alarms. After: 12 of 12, 3 false alarms. "You see? No difference. Shall we keep it?" **What do you want to see before you answer?**

<details><summary>One way to answer</summary>

At which level each of the twelve was seen. You find: Before, seven of the guesses stood at level 7. Now they stand at level 5, in the same row as three harmless lines from an old program. *So what has the narrower rule done?* It has made the break-in quieter, and saved nobody any work. "Seen" isn't "heard". Look underneath the total. (Labs 20 and 100)

</details>

3. **The hole in January.** It's 20 January 2027. The board has decided to keep the old database, Elasticsearch 8, until 31 March at the latest. Tomas reads the security notes every Monday, and today there's something: a serious hole in version 8. Nobody is going to repair it. **What do you want to know first?**

<details><summary>One way to answer</summary>

Who can reach this database at all. You find: Only the case desk and the laboratory reach it, in a room without a way out. So a stranger can't get there directly. But all your cases are indexed in it, and Cortex still takes only version 8. *What do you suggest, and what does it cost?* Ask the board now to do plan B earlier: two separate databases. A decision belongs to the day on which it was made. When the day changes, ask again. (Labs 91 and 99)

</details>

4. **A third reader.** Good news: Aurora, another pension fund, has signed the sharing rules. From today it may read your noticeboard, together with Nordvik. Maja has her finger on the button. **What do you do before she presses it?**

<details><summary>One way to answer</summary>

Read what's already hanging on the board. You find: A new member sees everything that has been released to the group so far, and not only what comes next. One of the old notes says: "Hit payout-01 at night". *And now?* Tidy up, let Maja release the note again, then open the door. Whoever joins today also reads yesterday. (Lab 96)

</details>

5. **An island with one ferry.** This one isn't in any lab, and there isn't a single server in it. A small island, 600 people, **one ferry**. In March, its cooling pump got too hot, and the ferry stood still for two days. Since then there's **a red lamp for that pump**. It has never lit up, and everybody's pleased. Passengers who notice something ring the captain on a private phone. **Ove, the mechanic**, knows every sound of the engine and writes it all into a notebook, in his own shorthand. He retires in summer. The repair instructions are on the maker's website, and in a storm the island has no internet. **Which three questions from this course would you ask first, and what do you find? And there's money for only one thing this year: a second pump, or a second person who learns from Ove. Which one, and what does your choice cost?**

<details><summary>One way to answer</summary>

**Did the lamp learn this breakdown, or breakdowns?** It knows one pump on one bad day. A torn hose or an empty battery would leave it dark. Better questions are: is anything warmer, louder or thirstier than usual? **Is it quiet, or deaf?** Nobody knows, because nobody has ever seen the lamp light up. Warm the sensor on purpose once a month, and look. **What gets lost?** A call to a private phone. Take one number for everybody and a short form, and keep each report open until somebody has dealt with it. **Whom does it depend on?** On a notebook that one person can read, and on a website. Print the instructions and put them on board. And let somebody else do a repair while Ove only watches. **The pump or the person?** Both are good answers. A second pump helps on the very same night, but only against the breakdown from March. A second person helps with breakdowns that nobody has seen yet, but needs months to learn, and may leave one day. We'd take the person, because summer won't wait. If you choose the pump, let Ove at least explain the notebook.

</details>

## 💬 Explain it, and this time all of it

6. **Somebody next to you on the train:** And what have you been building all this time? I get off in a minute.

<details><summary>One way to answer</summary>

When somebody attacks a server, they leave lines in a log. A detective reads them and writes an alert. The post room carries it to the case desk, and if nobody's awake there, it keeps the letter. At the desk, alerts that belong together become one story. A laboratory and a noticeboard say what's known about an address, and an AI drafts a note. Then a person decides, and nothing is blocked without a second person. We try out every change first, we've practised bringing the post room and the case desk back from a copy, and no desk has a way out of the house. (all ten modules)

</details>

7. **Jonas, the data protection officer:** If somebody gets into n8n, can they carry our members' data out of the house?

<details><summary>One way to answer</summary>

Not directly. n8n stands in a room without a way out, and the hatch only hands things in. But they could read the alerts that pass through it. And we know one way round: Cortex may start containers, so it could put one into another room. The wall gives us time. It doesn't do the noticing for us. (Labs 92, 94 and 99)

</details>

8. **Elin, security at the whole fund:** If only one of our eight weak spots came true tomorrow, which one would be the worst?

<details><summary>One way to answer</summary>

For me, it's the smoke detectors that stand in the house they watch. The others we'd probably notice, and this one takes away the noticing. You could also choose Cortex: it could get round the wall, so the damage might be bigger. But somebody would have to get as far as Cortex first. So I'd put a detector on a second computer before anything else. (Lab 99)

</details>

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
| The five desks | Wazuh is the detective, n8n the post room, TheHive the case desk, Cortex the laboratory, MISP the noticeboard |
| The book, the tray | n8n's list of every alert that has arrived / its folder for letters that couldn't be delivered |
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
| Cash up (reconcile) | compare what went in with what came out |

## 🩺 Common errors and their fixes

| You see | Why | Fix |
|---|---|---|
| every address with `localhost` is dead | the hatch isn't open | `docker compose --profile hatch up -d`. If you read `Empty reply from server`, it's open and the desk behind it is asleep (Lab 94) |
| everything is green, and not a single case arrives | a messenger between two desks doesn't work | Cash up with `tools/reconcile.py`. If Wazuh's messenger has lost its right to run: `chmod 755 compose/wazuh/integrations/custom-n8n`, and make the container anew (Lab 98) |
| `Not released.` | the note is wider than its label, or it tells something about us | Read the lines with the `!` above it, then use `tools/shareable.py say` or `tidy` (Lab 96) |
| `signed` reports changes | a proof has changed since the signature | Read what's new with `git log -3 --oneline -- FILE`. If it's fine, Elin signs again (Lab 97) |
| `No such image` when you make the packing list | you've tidied up in the meantime | `docker compose --profile '*' pull`, or `docker compose build` for your own two (Lab 93) |

## 💼 Interview questions

1. **"Tell me about a project you've worked on."** "I built a practice SOC on my own computer, in a course with a hundred labs. The company is invented: a pension fund where one person copies hundreds of alerts by hand every night. Piece by piece, I added detection, a pipeline, cases, look-ups, an AI that only writes drafts, tests, and a restore that I've really practised for n8n and TheHive. At the end, I tried it on a night that I didn't know: 400 alerts, nine cases, and four of them were the break-in. Shall I tell you what I got wrong at first?" (the whole course)
2. **"Have you done this in a real company?"** "Not yet. My alerts were made up, and nobody's pension depended on me. What I bring is a way of working: I count what came in and what came out, I write down why, and I say when I don't know something. What I'd have to learn from you is your systems, your people and your everyday noise." (Lab 100)
3. **"How do you know that your platform doesn't send data out in secret?"** "I've got a list of every way that data takes, with a reason and a name for each one that leads outside. I don't rely on the list alone: the networks have no way out, and a check before every change turns red if a desk stands in an open one. One way round is left, and it's on my list: Cortex may start containers." (Labs 92, 94)
4. **"What's weak about your platform?"** "Eight things, and I can show you the page. Each one has a reason, a person and a date. The most urgent one is a database whose maintenance ends in January. We're staying with it until Cortex can move, and we've also decided what happens if it can't." (Lab 99)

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

There's no next module. 🎓 Ten modules, ten questions, and each one grew out of the gap that the one before had left. They're answered now. What's still weak in your house is on a list, with a name and a day. What a real job adds, no course can give you: people who ring at night, systems that nobody explains, and noise that wasn't made up for you. You know how to begin with that now. Roll the dice for a new night whenever you like, keep your eight dates, and show your house to somebody.
