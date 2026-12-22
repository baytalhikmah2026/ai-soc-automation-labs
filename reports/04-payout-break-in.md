# Incident report: Payout file changed outside the payout run (payout-01)

| | |
|---|---|
| **Case** | #85, `LQ-20261118-0172` |
| **Severity** | critical |
| **Status** | true positive, with impact |
| **DORA class** | major |
| **Members' data involved** | yes |
| **Worked by** | tomas@lindqvist.test |

## Summary

Somebody guessed the password of svc-payout and changed the payout file at 02:29. The payout run was stopped, the file was restored from the pension system, and the password was changed.

## What happened (UTC)

| When | Case | What |
|---|---|---|
| 2026-11-18 02:17:00 | #82 | [Credential attack] Failed login on the payout server (payout-01) |
| 2026-11-18 02:20:10 | #83 | [Credential attack] Login on the payout server from an unknown address (payout-01) |
| 2026-11-18 02:23:40 | #84 | Command run with administrator rights (payout-01) |
| 2026-11-18 02:29:00 | #85 | Payout file changed outside the payout run (payout-01) |

## Facts

| Type | Value | TLP | PAP |
|---|---|---|---|
| filename | `/srv/payouts/batch-20261118.csv` | AMBER | AMBER |
| filename | `/usr/bin/cat` | AMBER | AMBER |
| filename | `/usr/bin/id` | AMBER | AMBER |
| hostname | `payout-01` | AMBER | AMBER |
| ip | `203.0.113.45` | AMBER | AMBER |
| other | `svc-payout` | AMBER | AMBER |

## What people did

- **Check the evidence** (completed, tomas@lindqvist.test)
  - 2026-12-22 21:22:31: Eight wrong passwords for svc-payout from 203.0.113.45, then a login at 02:20. Two sudo commands at 02:23 and 02:24. At 02:29, batch-20261118.csv was changed.
- **Attack, mistake or our own fault?** (completed, tomas@lindqvist.test)
  - 2026-12-22 21:22:34: Attack. The address isn't ours, and the same account appears in all four cases. The file has been restored and the password changed. Elin Strand decided: major under DORA. Jonas Lund knows that the file holds names and account numbers of members.
