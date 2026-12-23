# What we keep, and for how long

Decided by Elin Strand and Jonas Lund on 23 December 2026. The numbers are in `policies/retention.json`; a test compares
them with this page and with the settings.

| What | How long | Why so long, and not longer | How it ends |
|---|---|---|---|
| runs of the workflows | 7 days | to find a mistake from the last few days; every run holds a whole alert | by itself: EXECUTIONS_DATA_MAX_AGE in compose.yaml |
| the book of alerts | 90 days | to recognise a repeat, and to count the quarter | by hand, once a quarter |
| drafts nobody decided on | 1 days | a cold draft helps nobody, and it holds a whole alert | after 8 hours nobody can accept it; delete the row by hand |
| alerts for searching | 90 days | a slow break-in is often noticed only after weeks | by itself: the policy lindqvist-90-days in the indexer |
| the packed alerts of each day | 365 days | the original, with its checksum, if a case has to be proved later | by hand, once a year |
| cases with their history | 1825 days | we have to be able to explain an incident to members and to the supervisor | by hand, once a year, by two people |
| the audit of the lab blocklist | 1825 days | it belongs to the cases: who allowed what | by hand, together with the cases |
| the visitors' book of the AI | 180 days | to check how good the drafts are; it's the limit from the boundary policy | by hand, once a month: bash tools/ai.sh ai_audit.py --tidy |
| alerts that got stuck | 30 days | until they've been sent again; after that they're only a copy | by hand, once a month |
| copies of everything above | 30 days | to get the house running again, not to look something up | by hand, once a month |

## Where the numbers come from

**From us.** No law we work with says "keep alerts for 90 days". The laws ask two questions, and they pull in opposite
directions:

- **GDPR**, Article 5(1)(e): personal data stay no longer than the purpose needs. Article 5(2): and we must be able to
  show that.
- **DORA**, Article 17(2): we record all ICT incidents and significant cyber threats. The rules that go with it
  (2024/1774, Article 12) want to know which events are logged, how long, and how the logs are protected.

So for each row, a purpose decides. If somebody can't name one any more, the row has to go. Jonas looks at the page
once a year. This page is our own working rule, not legal advice.

## Evidence

A finished report about an incident is evidence. Its fingerprint (SHA-256) is in `evidence/index.json`, and the index
is in Git. That proves that the file hasn't changed since then. It doesn't prove that what it says is true.

## Before something is deleted by hand

1. Is there an open case, or a question from the supervisor? Then it stays, and the reason goes into the case.
2. Somebody other than the person who deletes has looked at the list.
3. The copies in `backups/` hold the same data. They end 30 days later, and not before.
