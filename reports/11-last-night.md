# Incident report: Payout file changed outside the payout run (payout-01)

| | |
|---|---|
| **Case** | #116, `LQ-20261219-0205` |
| **Severity** | critical |
| **Status** | in progress, impact not decided |
| **DORA class** | major |
| **Members' data involved** | yes |
| **Worked by** | tomas@lindqvist.test |

## Summary

Somebody guessed the password of svc-transfer in the early morning, logged in at payout-01 and changed the payout file. Nobody had met this address before, and it was still found. It's on the lab blocklist, with Maja's approval. The file has to be restored before the next payout run. The night was a drill on our own computer.

## What happened (UTC)

| When | Case | What |
|---|---|---|
| 2026-12-19 03:14:00 | #113 | [Credential attack] Failed login on the payout server (payout-01) |
| 2026-12-19 03:17:10 | #114 | [Credential attack] Login on the payout server from an unknown address (payout-01) |
| 2026-12-19 03:20:40 | #115 | Command run with administrator rights (payout-01) |
| 2026-12-19 03:26:00 | #116 | Payout file changed outside the payout run (payout-01) |

## Facts

| Type | Value | TLP | PAP |
|---|---|---|---|
| filename | `/srv/payouts/batch-20261219.csv` | AMBER | AMBER |
| filename | `/usr/bin/cat` | AMBER | AMBER |
| filename | `/usr/bin/id` | AMBER | AMBER |
| hostname | `payout-01` | AMBER | AMBER |
| ip | `203.0.113.235` | AMBER | AMBER |
| other | `svc-transfer` | AMBER | AMBER |

## What people did

- **Check the evidence** (completed, tomas@lindqvist.test)
  - 2026-12-23 18:13:42: First wrong password at 03:14 UTC on 19 December, account svc-transfer, from 203.0.113.235. Eight guesses, one every 20 seconds. The login worked at 03:17. Then two commands as administrator, and at 03:26 the payout file batch-20261219.csv was changed.
- **Attack, mistake or our own fault?** (completed, tomas@lindqvist.test)
  - 2026-12-23 18:13:50: An attack, and not the old password again: that one comes from 192.0.2.30, every 12 minutes, and never gets in. This one guessed, got in, looked around and changed a file. The payout run has to wait.

## What speaks for it, and what against it

- **For it:** eight guesses in the same rhythm, then a login, then two commands, then the file. That's not how a program with an old password behaves.
- **Against it:** the laboratory was unsure (40 of 100, confidence low). It only knows a neighbour of this address. That's why two people looked at it.

## What we'll do differently from tomorrow

- **No single account that's allowed to do everything.** svc-transfer needs to put files down, not to become administrator. (Tomas, by 15 January 2027)
- **The payout run asks for a fingerprint.** If the file has changed since it was written, the run stops by itself. (Elin decides, by 31 January 2027)
