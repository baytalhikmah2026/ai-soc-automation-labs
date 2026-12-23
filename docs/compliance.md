# What the rules ask, and what we can show

Looked at on 2026-12-23. The list behind this page is `docs/compliance.json`.

This page isn't legal advice, and it doesn't say that we're compliant. It says where to look.

| Rule | What it asks, in our words | Our proof | State |
|---|---|---|---|
| GDPR Art. 5(1)(e) | keep personal data only as long as you need it | [retention.md](../docs/retention.md), [retention.json](../policies/retention.json) | can be shown |
| GDPR Art. 25 | use as little personal data as possible, by design | [boundary.json](../ai/boundary.json), [redact.py](../tools/redact.py), [sharing.md](../docs/sharing.md) | can be shown |
| GDPR Art. 30 | a record of what you do with personal data | [data-flows.md](../docs/data-flows.md) | partly |
| GDPR Art. 32(1) | stay available, restore quickly, and test that regularly | [restore-drill.md](../docs/restore-drill.md), [restore-drill.sh](../tools/restore-drill.sh) | can be shown |
| GDPR Art. 33 | tell the authority about a breach, where feasible within 72 hours | [casereport.py](../tools/casereport.py) | partly |
| GDPR Art. 35 | think about the impact before you do something risky | none | open |
| DORA Art. 5(2) | the management is responsible, and can't pass that on | [roles.md](../docs/roles.md) | partly |
| DORA Art. 8 | know your systems, and what depends on what | [version-matrix.md](../docs/version-matrix.md), [data-flows.md](../docs/data-flows.md), [lindqvist-checker.txt](../reports/parts/lindqvist-checker.txt) | can be shown |
| DORA Art. 12 | have backups, and restore from them | [restore-drill.md](../docs/restore-drill.md) | can be shown |
| DORA Art. 17 | a fixed way to handle incidents, and a record of all of them | [index.json](../docs/runbooks/index.json), [credential-attack.json](../playbooks/credential-attack.json), [04-payout-break-in.md](../reports/04-payout-break-in.md) | can be shown |
| DORA Art. 18 | sort incidents by fixed criteria | [closing-checklist.md](../docs/closing-checklist.md) | partly |
| DORA Art. 19 | report major incidents to the authority | none | open |
| DORA Art. 24 | test your systems regularly | [Makefile](../Makefile), [detection-review.md](../docs/detection-review.md), [08-secure-engineering.md](../reports/08-secure-engineering.md) | can be shown |
| DORA Art. 28(3) | a register of contracts with your IT suppliers | none | open |
| DORA Art. 45 | share knowledge about threats in a circle you trust, and protect personal data | [sharing.md](../docs/sharing.md), [cti-labels.md](../docs/cti-labels.md) | partly |
| AI Act Art. 4 | help the people who use AI to understand it | [07-ai-triage.md](../reports/07-ai-triage.md) | partly |

## What's still missing

- **GDPR Art. 30:** The map shows the ways. Who gets the data for which legal reason is still missing.
- **GDPR Art. 33:** The case says whether member data is involved. Nobody has practised the message itself.
- **GDPR Art. 35:** There is no impact assessment. The data protection officer has to say whether we need one.
- **DORA Art. 5(2):** Elin has to sign, and the board has to see it.
- **DORA Art. 18:** The case has a field for it. A person decides, and we haven't written down the limits.
- **DORA Art. 19:** Elin would do it. The practice desk never sends such a message.
- **DORA Art. 28(3):** The version matrix knows makers and licences, but no contracts.
- **DORA Art. 45:** The authority has to be told that we're in such a circle.
- **AI Act Art. 4:** There is no training record.
