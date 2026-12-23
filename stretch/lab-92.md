# Lab 92, Stretch: one entry for the record of processing

GDPR, Article 30, asks for this list. The course puts the pieces together. In a real company, the person responsible for
data protection reads it, corrects it and signs it.

| Question | Answer | Where it comes from |
|---|---|---|
| Who is responsible? | Lindqvist Pension Fund. Questions go to Elin | `docs/roles.md` |
| What for? | To notice attacks on our systems, and to respond to them | `docs/data-flows.md`, column "Why" |
| About whom? | Staff (names of accounts), members (sometimes a member number in a log line) | `docs/data-flows.json`, `personal` |
| Which data? | Account names, addresses of computers, times, file names, now and then a member number | `schemas/alert.schema.json` |
| Who receives it outside the house? | Nobody. Partners only get released findings without names | `docs/data-flows.md`, "Ways that lead outside" |
| Does it go to a country outside the EU? | No. Everything runs on our own computer | `docs/ports.md` |
| How long? | Alerts 90 days, packed alerts 1 year, cases 5 years | `docs/retention.md` |
| How is it protected? | Own accounts with few rights, one front door with TLS, keys with a date, names hidden from the AI | `docs/rbac-matrix.md`, `docs/front-door.md`, `docs/secrets-inventory.md`, `ai/boundary-policy.md` |

Signed: ____________________   Date: ____________

**What's missing, honestly:** we haven't told the staff yet, in simple words, that their account names appear in alerts.
That's not a job for a tool. It's a letter, and Elin should write it.
