# Module 2 Cheat Sheet: Wazuh Telemetry and Detection Engineering

[![A detective's office. In the middle a detective with a hat and a magnifying glass at a desk with a bell, on the right an archive cabinet. On the left a server called payout-01 with a red telephone on top. In front, from left to right: the payout file on a stand, a camera with a photo of it, an open rule book, a box of quiz cards, and a tape player with two reels. On the wall a board with a golden key, a map of attack techniques, a screen with a bar chart, and a recipe.](maps/module-02.png)](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-02.html)

The detective has moved in. 🕵️ They read what your server writes down, compare it with a rule book you helped to write, and ring the bell when it matters. But a quiet night can mean two things: nothing happened, or nobody heard it. Here you build the office once more, from empty, and learn to tell the two apart.

[← Module 1](module-01.md) · [Interactive page](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/module-02.html) · [PDF](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/Module%202%20Cheat%20Sheet.pdf) · [All modules](https://baytalhikmah2026.github.io/ai-soc-automation-labs/cheatsheets/index.html) · [Module 3 →](module-03.md)

## 🧱 How we built it

Still working on these labs? Then come back after Lab 20, because this part gives away the surprises.

| Number | In the picture | In your project | What it does | Lab |
|---|---|---|---|---|
| 1 | The detective | Wazuh manager | Takes every report apart, compares it with the rules and gives it a level from 0 to 16. The cabinet next to them is the archive: it keeps every alert from level 3 up. | Lab 11 |
| 2 | The reporter's phone | payout-01 | `payout-01`, the server that pays the pensions, with the Wazuh agent on it. The agent reads logins, admin commands and file changes, and calls the detective. | Lab 12 |
| 3 | The big screen | Dashboard | https://localhost:8443. Search by rule, user or address under Threat Hunting. | Labs 11 and 13 |
| 4 | The camera | File monitoring | Keeps a photo of the payout files, the baseline, and reports every change with the exact line. | Lab 14 |
| 5 | The key book | sudo, auid | Who borrowed the administrator's key, and for which command. `auid` names the account behind it. | Lab 15 |
| 6 | The rule book | lq_rules.xml | Our own rules, 100100 to 100199. They know what's precious in this house. | Lab 16 |
| 7 | The quiz cards | logtest.py | One log line per card, with the expected rule on the back. No alert is written, and nothing has to restart. | Lab 17 |
| 8 | The map of tricks | ATT&CK map | Every rule that looks for an attack names its technique. A checker compares the numbers with version 20.1. | Lab 18 |
| 9 | The recipe | Sigma rule | The idea of a detection in a language for every product. Rule 100101 is its translation. | Lab 19 |
| 10 | The recorded night | quality.py | `replay.py` plays 400 log lines, and `quality.py` compares the detective's notes with the solution: what was seen, and what rang for nothing. | Lab 20 |

### Lab 11: Three jobs, three rooms

**The problem:** At Lindqvist, our invented pension fund, the payout server `payout-01` writes down every login and every use of admin rights. Nobody reads it. In Module 1 you practised with alerts you'd invented yourself. Now you hire a detective who judges the real thing, an archivist who finds it again, and somebody at a window who shows it to people. All three need passwords.

**When do you set those passwords?** The answer: Before the first start.

- **What we do:** Give each of the three an ID card and a password, and only then let them move in, one after the other.
- **Sounds right, but:** "I've changed the setting and restarted, so it counts." You ask for notes from level 5 up (levels say how serious something is) and restart, and the detective still works with level 3. No error anywhere. The settings are copied only when the container, the box the program runs in, is newly made. So it needs `--force-recreate`.
- **Why:** The three trust each other because each can check who the other one is. And whoever wants to know a setting asks the running service, not the file.
- **How:** (1) Make the certificates, once: one ID card each for the detective, the archive and the screen. (2) Turn the passwords from `.env`, our file for secrets, into hashes: fingerprints that nobody can turn back into the password. (3) Start them in order. Each one waits until the one before is healthy.
- **How you know it works:** Three times `healthy`, and a dashboard that says there are no agents yet. It's right.

```text
docker compose --profile wazuh up -d --wait
```

### Lab 12: Who's calling, please?

**The problem:** The detective can only judge what somebody reports. So `payout-01` gets a small reporter, the agent, who reads its log book and calls the office. But anybody could call and say: "Hello, this is payout-01."

**How does the detective know who's really calling?** The answer: By a password once, and then a key of its own.

- **What we do:** Let a new machine sign up once with a password. It gets a number and a key, and uses those from then on.
- **Sounds right, but:** "The agent needs the password, so I write it into its building plan, the Dockerfile." From that plan Docker builds an image, and whoever gets hold of the image can look into every layer of it. So the password comes in only when the machine starts.
- **Why:** One proof at the beginning, and the detective knows for every later line which machine it came from. Without that, a report is only a rumour.
- **How:** (1) Tell the detective to ask for a password at the side entrance, port 1515. The daily reports come in through 1514. (2) Hand the password over at the start. The key stays in a volume, a store that survives when the container is replaced, so nobody has to sign up twice. (3) Ask both sides whether they're connected, the agent and the detective.
- **How you know it works:** The agent says `Connected to the server`, and the detective lists `payout-01` as `Active`. An impostor who guesses hears `Invalid password`.

```text
docker exec lq-wazuh-manager /var/ossec/bin/agent_control -l
```

### Lab 13: Nothing has come in

**The problem:** `payout-01` is `Active`, and nothing has come in. That's what a peaceful day looks like. It's also what a detective looks like who hears nothing.

**Which of these would show you the difference?** The answer: Type one wrong password yourself, and see where it turns up.

- **What we do:** Make a noise on purpose, and follow it from the log book to the alert and to the screen.
- **Sounds right, but:** "Nine wrong passwords in a row, and the brute-force rule says nothing. So the rule is bad." The rule was fine. The log writer had saved space and written `message repeated 2 times`. Of nine failures, the detective could read three.
- **Why:** A silence can begin long before the detective. So you look in the order in which the news travels: first the log line, then the decoder that takes it apart, then the rule.
- **How:** (1) Knock with a wrong password, and find the line in the server's log book. (2) Look for the same knock in the detective's notes and on the screen. The address has to match. (3) Tell the log writer to write every line in full, and knock nine times again.
- **How you know it works:** At the eighth failure, rule 5763 speaks up: brute force, level 10.

```text
$RepeatedMsgReduction off
```

### Lab 14: One pensioner too many

**The problem:** Somebody opens tonight's payout file, adds a pensioner who doesn't exist, and leaves. No program writes a line about it. The file is only a little different.

**How can the reporter notice every change like this?** The answer: Compare the file with a photo of its good state.

- **What we do:** Let the agent take a photo of the payout folder and report every difference at once, with the changed line.
- **Sounds right, but:** "The watch is switched on, so from now on I'd see every ghost." Add the ghost before the first photo is taken, and no alert comes. He's in the photo, so for the agent he was always there.
- **Why:** A baseline says how it was, and not how it should be. So take it when you know that everything's in order. And watch few files, the ones that hurt: whoever watches everything soon reads nothing.
- **How:** (1) Name the folder, and ask for three things: report at once, show the changed lines, check everything. (2) Start the machine and wait for `Real-time file integrity monitoring started`. Only now is there a photo. (3) Add a line to the payout file, and read the alert: size, fingerprint and the new line itself.
- **How you know it works:** A second or two after the deed there's an alert, and in it the new line: `Gustav Ghost`.

```text
<directories realtime="yes" report_changes="yes" check_all="yes">/srv/payouts</directories>
```

### Lab 15: Whose hands were they?

**The problem:** On Linux, whoever borrows the administrator's key works as user number 0. Many hands, one name. And after `sudo bash`, the key book has one line, and then an hour with no lines at all.

**Which trace still leads to the right account, an hour later?** The answer: `auid`, the account from the first login.

- **What we do:** Collect two records: `sudo` writes who borrowed the key, and the audit system writes every command, with the account from the login.
- **Sounds right, but:** "I'm root in this container, so I can switch on the audit system." `Operation not permitted`. All containers share one kernel, the heart of the system, and its camera would film them all. That no is a protection, so we don't force it. Our orders are ready for a server with a kernel of its own.
- **Why:** Shared power needs personal names. When something goes wrong, the question "who was that?" has an answer, and innocent people have proof.
- **How:** (1) On our practice server, only Maja may use `sudo`, and every use becomes an alert with the person and the command. In the invented night, `svc-payout` still had that right too, and that was part of the problem. (2) Write orders for the audit system. The labels have to be ones Wazuh knows, such as `audit-wazuh-w` for a write. (3) Let the agent read the audit log. We practise with eight records that we made up.
- **How you know it works:** Eight lines become two alerts, both with `auid` 1002. `id 1002` answers: `svc-payout`.

```text
-w /etc/sudoers -p wa -k audit-wazuh-w
```

### Lab 16: What's precious in this house?

**The problem:** The ghost in the payout file got level 7. Any other changed file on that server would have got level 7, too. The people who wrote Wazuh's rules can't know what matters at Lindqvist.

**Where do you write it down?** The answer: In a rule of our own, on top of Wazuh's rule 550.

- **What we do:** Put a child rule on top of Wazuh's rule, only for `/srv/payouts/`, with level 12.
- **Sounds right, but:** "I'll copy a rule that works, and change the text." If the old number stays in, Wazuh says: `Only the first occurrence will be considered.` The detective starts, everything looks healthy, and your second rule doesn't exist.
- **Why:** The parent says what happened, the child says why it matters here. The level is a promise about somebody's sleep, so have a reason for it.
- **How:** (1) Write rule 100100: its parent is 550, and the path begins with our folder. (2) Have it proofread, before anything restarts. (3) Restart the detective. They read the rule book only when they start.
- **How you know it works:** Change the payout file, and 100100 comes with level 12. Then the other side: a new, harmless file in the same folder stays at level 5.

```text
<field name="file">^/srv/payouts/</field>
```

### Lab 17: Practise without a crime

**The problem:** A colleague changes one rule on a Friday. Do the others still work? Wazuh has a practice room: you show the detective a line, and they say what they'd make of it. So you write quiz cards, with a log line on the front and the right answer on the back.

**Which lines go into the stack?** The answer: Lines from attacks, and harmless ones, too.

- **What we do:** Keep a stack of cards with the right answers, and ask them all with one command.
- **Sounds right, but:** "The quiz says ok, so the alert will be fine." Write `^portal[812]$` in the decoder (the reading guide) instead of `^portal$`, because the log says `portal[812]:`. But Wazuh has already cut that number off, so the decoder never fits. The card still says `ok`, but behind it stands `no fields`. Nobody could say who it was, or from where. The quiz compares only the rule.
- **Why:** Staying quiet is half of the job, so it gets cards as well. And a test only tells you about what it compares. For the rest you still need your eyes.
- **How:** (1) Teach the detective to read the lines of the member portal. It's Lindqvist's own website, so nobody at Wazuh has ever seen them. A decoder picks out the account and the address. (2) Write the cards: the expected rule, a `|`, then the log line. `none` means that nobody should be woken. (3) Ask them all through Wazuh's API, its entrance for programs. The practice room reads the rules afresh each time, the detective only after a restart.
- **How you know it works:** `0 wrong`, and in the portal's line you can read the member's number and the address.

```text
uv run tools/logtest.py data/samples/logtest-lines.txt
```

### Lab 18: What were they after?

**The problem:** An alert describes a trace. Tomas wants to know what it was good for: to get in, to stay in, or to do damage? You could answer in your own words, but the next team would use others.

**What do you write into the rule?** The answer: A number from ATT&CK, the public map of attacks.

- **What we do:** Give every rule its ATT&CK number, and check all numbers against one fixed version of the map.
- **Sounds right, but:** "This number is on the newest map, so it'll work." `T1685` exists in version 20.1, and our checker is happy. Wazuh's map is from 2023 and doesn't know it. The alert still comes, but its whole ATT&CK part is missing.
- **Why:** Two people can only compare notes on the same map, so the version belongs to every number. And the empty places are the useful ones: either nobody tried, or we wouldn't notice. The map can't tell you which.
- **How:** (1) Write only the number into the rule, for example `T1110.001`. (2) Keep the list in the project, with the version in its name: `attack-v20.1.json`. (3) Let a small checker look up every number. It finds mistyped and withdrawn ones.
- **How you know it works:** You wrote a number, and the alert says `Password Guessing` and `Credential Access`. The checker says `0 wrong`.

```text
uv run tools/check_attack.py
```

### Lab 19: A recipe for every kitchen

**The problem:** People mistype. Services don't, so a service account that fails to log in is worth a look. You write this idea down in Sigma, a language for every product: "A service account (`svc-…`) fails on `payout-01`, and it isn't the one we already know." The one we know is `svc-report` from our file server, with its old password.

**Which of these five lines should your recipe find? Tick every one that fits.** The answer: svc-payout fails on payout-01, from an unknown address.

- **What we do:** Write the idea as a Sigma rule, try it on five sample lines, and translate it into Wazuh's language by hand.
- **Sounds right, but:** "The proofreader found the mistake, so an automatic check would stop it." `sigma check` describes the wrong number nicely, and then ends with exit code 0, which means "all is well". Only with `--fail-on-issues` would a machine stop, too.
- **Why:** Keep the idea apart from the tool that carries it out. When the tool is replaced, the recipe stays. And every exception is a possible hiding place, so it goes away as soon as nobody needs it.
- **How:** (1) Say what to look for and what to take out again: `selection and not filter_known`. (2) Try it on the five lines, without any Wazuh. (3) Translate it line by line into rule 100101, and turn the same five cases into quiz cards.
- **How you know it works:** Sigma finds 1 of 5. In the quiz, the same line gets 100101, and the other four stay with Wazuh's general rules.

```text
condition: selection and not filter_known
```

### Lab 20: The exam

**The problem:** Now the night you invented in Module 1 walks past the detective: 400 lines, and twelve of them belong to a break-in. The first result comes in: 11 of 12 seen, and 236 loud alerts (level 5 and up) about harmless lines.

**What do you want to know first?** The answer: Which line is missing.

- **What we do:** Play a night whose solution you know, and count both sides: what was seen, and what rang for nothing. Improve the rules, then measure again.
- **Sounds right, but:** "I played the night in one minute, and the rule that counts five failures rang. It works." It rang for our own file server, which knocks every twelve minutes. At 600 times the speed, that's 1.2 seconds. Rules that link events can only be judged at real speed.
- **Why:** One number alone can always look good. Ring at everything, and you miss nothing. Never ring, and nobody complains. Only the two together tell you how good a detection is.
- **How:** (1) Play the whole night fast and count single alerts. Play the break-in at real speed for the rules that link. (2) Find out why the payout file was missed. In this night a program called `filewatch` reports it, in its own words, and no rule knew them. A decoder and a rule later, it rings with level 12. (3) Be more exact, not just quieter. One mistyped member is only a note now. And `svc-update`, which changes fifty files every night as planned, is silent only for this user in this folder. (4) Link what belongs together: five failures in five minutes, then a login from the same address. That's level 12, too.
- **How you know it works:** 12 of 12 lines seen. The break-in now reaches level 12 instead of 7. False positives went down from 236 to 41: 40 come from one old password, and the last one from the fast replay.

```text
<rule id="100130" level="10" frequency="5" timeframe="300">
```

## 🔌 Quiet or deaf?

| What somebody does | What happens |
|---|---|
| **The screen is off.** The dashboard has stopped. Then somebody changes the payout file. | **The alarm comes.** The detective writes the alert, and the archive keeps it. The screen is only a window. As soon as it opens again, the alert is there. **What you see:** `100100  level 12` (Labs 11 and 16) |
| **A fast ghost.** `payout-01` starts fresh. A ghost gets into the payout file before the agent has looked around. | **Silence.** The ghost is in the first photo, so for the agent he was always there. A second ghost would be reported at once. The watch works, only its starting point is wrong. **What you see:** `no new alert` (Lab 14) |
| **A prettier label.** A colleague renames the audit label `audit-wazuh-w` to `payout-watch`. Then somebody writes to `/etc/sudoers`. | **Silence.** The record is read, understood and put aside, because the label isn't on Wazuh's list. No error, no warning. A label is a promise between two sides. **What you see:** `80781: no new alert` (Lab 15) |
| **One number too exact.** In the decoder for the member portal, somebody writes `^portal[812]$` instead of `^portal$`. A member's login fails. | **Something comes, but not enough.** The rule still fits, because it only looks for the words. But the account and the address are missing. And the number was never a good idea: it changes with every start of the program. **What you see:** `no fields` (Lab 17) |
| **No restart.** The new rules that link failures are saved, and the quiz says `0 wrong`. Nobody has restarted the detective. The patient intruder comes: eight wrong passwords, then the right one. | **Something comes, but not enough.** The practice room reads the rules afresh each time, the detective only at the start. So there are nine small notes, and nobody says that they belong together. **What you see:** `highest level: 7` (Labs 17 and 20) |
| **Forty alerts fewer.** A colleague is tired of `svc-report` and gives it a rule with level 0. Weeks later, somebody takes over the file server and guesses that account's password from there. | **Silence.** The scoreboard got prettier, and the detective got blind. Everything a silent rule covers is invisible. Repair the old password, and the forty alerts stop without hiding anybody. **What you see:** `level 0` (Lab 20) |
| **A clean log book.** The intruder has guessed a password and logged in. Then they wipe the log book of `payout-01`. | **The alarm comes.** Too late for the intruder: the lines had already reached the detective, and every alert keeps the original line as evidence. **What you see:** `100133  level 12` (Labs 13 and 20) |

## 🧩 Your turn: how sure are you?

1. **A very quiet Tuesday.** Not one alert from `payout-01` since yesterday, and everything in the office is `healthy`. You type a wrong password there yourself, and wait. Nothing arrives. So it's not a quiet day. **Where do you look first?**

<details><summary>One way to answer</summary>

In the log book of `payout-01`. You find: Your wrong password is in the log book. And `agent_control -l`, the detective's list of reporters, says: `payout-01`, `Disconnected`. *Where does the news get stuck?* Between the server and the detective. Follow the news in the order in which it travels. Then you find the first place where it's missing. (Labs 12 and 13)

</details>

2. **The rule that never rang.** Rule 100132 waits for five failed portal logins within five minutes from one address. It has never rung in daily work. A colleague says: "It's broken. Delete it." **What would show that the rule works?**

<details><summary>One way to answer</summary>

Give it what it's waiting for: five failures. You find: Your colleague plays the whole recorded night, eight hours in about a minute. 100132 rings: an address with seven failures. *Is that the proof?* No. Those seven took eight hours. A rule that counts time needs a test that takes time. (Lab 20)

</details>

3. **The name in the alert.** The payout file was changed. In the alert it says `uname_after: svc-payout`. A colleague is already writing the report: "The payout service did it." **How much does this alert prove?**

<details><summary>One way to answer</summary>

What was changed, and when. Not who. You find: On a real server, the audit system was running. For the same minute it has a write to that file, with `uid=0` and `auid=1001`. *What may your colleague write now?* It was the account with number 1001, working as administrator. Write down what the evidence says, and not one word more. (Labs 14 and 15)

</details>

4. **A real night, at last.** This one needs something from Module 1. A colleague says: "Why do you always measure with that invented night? Take last night's log. That one was real!" **What could you never count in last night's log?**

<details><summary>One way to answer</summary>

How many attacks the detective has missed all night. You find: Next to your invented night lies a second file, `manifest.json`. You wrote both of them in Lab 8. *What's in it that `quality.py` can't do without?* Which twelve alerts are the break-in. You can only mark an exam if you know the answers. (Labs 8 and 20)

</details>

5. **A new one: ninety days without a mail.** This one isn't in any lab. A pharmacy keeps its vaccines in a fridge. If it gets warmer than 8 degrees, the fridge sends a mail. The owner is proud: "**Ninety days, and not a single mail!**" **What does the owner really know? And how could you find out more tomorrow, without spoiling one vaccine?**

<details><summary>One way to answer</summary>

**What they know:** no mail has arrived. That's all. **What it could also mean:** the sensor is broken, somebody typed the wrong limit, or the mails go to an address that nobody reads. **The knock:** take the sensor out, not the vaccines, and put it into a glass of warm water. Then follow the news all the way: does the sensor show it, does the fridge send it, does a person read it? **The other side:** open the door for a moment, as on any normal day. If that already sends a mail, people will soon stop reading them. **From then on:** let the fridge report every morning, "I'm here, 4 degrees". Then a missing message is a message, too. The price: something has to notice when it's missing, because a person soon won't.

</details>

## 💬 Explain it to a colleague

6. **Elin, security at the whole fund:** What would get past your detective tonight?

<details><summary>One way to answer</summary>

Two things that I know of. Somebody who only looks around without administrator rights: of six harmless commands, one left a trace. And somebody who tries one password every two minutes, because that stays below five in five. So I don't trust one rule alone. The login itself, the admin commands and the payout file are watched as well. (Lab 20)

</details>

7. **Maja, who leads the shift:** The quiz already says 0 wrong. Why play a whole night as well?

<details><summary>One way to answer</summary>

Every card is one line that I thought of myself. So the quiz tells me that my rules still do what I had in mind. The night brings 400 lines, in their order and with their pauses. It showed me a program that no rule could read, and nine small notes that nobody had put together. (Labs 17 and 20)

</details>

8. **Tomas, who gets the hard cases:** In your first real-speed test, the break-in never got above level 7. How could that happen?

<details><summary>One way to answer</summary>

There were two gaps. Wazuh's own rule wants eight failures within 120 seconds, and the intruder took 140. And our new rule 100101 took over those lines, while Wazuh's rule only counts its own number, 5760. We'd built that second gap ourselves, and only the exam showed it. (Lab 20)

</details>

## ⌨️ Commands you used

Always from `~/lindqvist-soc`.

| Command | What it does |
|---|---|
| `docker compose --profile wazuh up -d --wait` | Starts the detective, the archive, the dashboard and payout-01, and waits until they're healthy |
| `docker exec lq-wazuh-manager /var/ossec/bin/agent_control -l` | Who reports to the detective, and is it `Active`? |
| `docker exec lq-wazuh-manager tail -n 1 /var/ossec/logs/alerts/alerts.json \| jq` | The latest alert, nicely laid out |
| `docker exec lq-wazuh-manager /var/ossec/bin/wazuh-analysisd -t` | Proofreads the rules. `ERROR` or `WARNING` means: don't restart yet |
| `uv run tools/logtest.py data/samples/logtest-lines.txt` | Runs all quiz cards; the last line should say `0 wrong` |
| `uv run tools/check_attack.py` | Compares the ATT&CK numbers in our rules with version 20.1 |
| `sigma check --fail-on-issues detections/sigma/ssh_failed_password_payout.yml` | Checks the Sigma rule, and really stops when something is wrong |
| `bash tools/fresh-start.sh` | Restarts the detective with an empty memory, before each measurement |
| `docker compose --profile wazuh down` | Closes the office for today. The alerts stay in their volumes |

## 🔑 Key words

| Word | Meaning |
|---|---|
| Agent | The reporter: a small program on each watched machine |
| Decoder | Takes a log line apart: who, from where, what |
| Rule, level | Decides what a line means / how loud it is, from 0 (silent) to 16 |
| File integrity monitoring | Remembers how files look, and reports every change |
| Baseline | The first photo of a file. Every later change is compared with it |
| Frequency rule | Waits for several matching events within a certain time |
| Sigma | A common language for detection rules, for every product |
| ATT&CK | MITRE's public map of attackers' techniques, each with a number |
| False positive, tuning | An alarm for nothing / making rules more exact, not just quieter |
| Blind spot | Something that happens, and nobody writes it down |

## 🩺 Common errors and their fixes

| You see | Why | Fix |
|---|---|---|
| The agent is `Disconnected`, or no new alerts arrive | The stack was off or has just been restarted | `docker compose --profile wazuh up -d --wait`, then give it half a minute (Lab 12) |
| The manager never becomes healthy after a change | A rule or decoder file has a mistake, often a missing closing tag | Run `logtest.py`: it names the rule and the line (Lab 16) |
| `Field 'dstuser' is static` | Basic fields have tags of their own | Write `<user>`, `<srcip>` or `<status>` instead of `<field name=...>` (Lab 19) |
| The alert arrives, but the ATT&CK part is missing | Wazuh doesn't know that technique number yet | Use a number from its version; logtest shows a warning (Lab 18) |
| `0 alerts` after a replay | The reporter was still reconnecting | Wait half a minute, then ask `quality.py` again (Lab 20) |

## 💼 Interview questions

1. **"How do you know that a detection works?"** "I replay a recorded night with a known attack and count both sides: what was seen, and what rang for nothing. In my project, false positives fell from 236 to 41 while all 12 break-in lines were seen." (Lab 20)
2. **"An alert is noisy. Do you switch it off?"** "No. First I look for the cause. If an exception is needed, I make it as narrow as possible, for example this user and this folder, so a real attack still rings." (Lab 20)
3. **"Your SIEM is replaced next year. What happens to your rules?"** "The ideas are in Sigma, with sample events and a mapping table. Only the translation has to be written again." (Lab 19)

## 🔎 What you built, lab by lab

| Lab | What you added |
|---|---|
| 11 | Manager, archive and dashboard, with own certificates |
| 12 | The server payout-01 and its agent, with a password for joining |
| 13 | Nine wrong passwords, and the evidence for it |
| 14 | A watched payout file that shows what changed |
| 15 | Admin commands and the audit records |
| 16 | Our first rule: a changed payout file is level 12 |
| 17 | A decoder for the portal, and the quiz cards |
| 18 | ATT&CK numbers, with a checker |
| 19 | A Sigma rule and its translation by hand |
| 20 | Milestone: replay, tuning, the quality report |

## 📁 Your project folder

| Folder | What is in it |
|---|---|
| `compose/wazuh/` | settings and certificates of the detective |
| `endpoint/` | how payout-01 is built, and what it watches |
| `detections/` | wazuh/ (rules, decoders), sigma/, the ATT&CK list |
| `tools/` | logtest, check_attack, replay, fresh-start, quality |
| `reports/, docs/runbooks/` | evidence, 02-detection-quality.md; failed-login.md |

Fell behind, or something got tangled? No stress: [snapshot lab-20 on GitHub](https://github.com/baytalhikmah2026/ai-soc-automation-labs/tree/lab-20).

## 👉 Next: Module 3, n8n SOAR-Style Orchestration and Alert Contracts

The detective writes wonderful notes, and then they lie in a drawer. In Module 3 they get a messenger: n8n carries every alert to where it's needed. 📨
