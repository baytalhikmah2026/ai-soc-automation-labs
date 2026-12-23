# Incident report: Lindqvist: payout file changed by svc-payout: /srv/payouts/batch-20261118.csv (payout-01)

| | |
|---|---|
| **Case** | #107, `LQ-20261223-8769` |
| **Severity** | high |
| **Status** | in progress, impact not decided |
| **DORA class** | major |
| **Members' data involved** | yes |
| **Worked by** | tomas@lindqvist.test |

## Summary

Somebody guessed the password of svc-payout, logged in at payout-01 and changed the payout file. All twelve lines of the break-in were seen. The payout run was stopped, the file was restored, and the address is on the lab blocklist, with Maja's approval. The night was a drill on our own computer.

## What happened (UTC)

| When | Case | What |
|---|---|---|
| 2026-12-23 16:55:20 | #105 | [Credential attack] Lindqvist: failed login of service account svc-payout on the payout server (payout-01) |
| 2026-12-23 16:55:40 | #104 | [Credential attack] Lindqvist: a service account guessed five times within five minutes from 203.0.113.45 (payout-01) |
| 2026-12-23 16:56:09 | #106 | [Credential attack] Lindqvist: guessed passwords, and then a login from 203.0.113.45 as svc-payout (payout-01) |
| 2026-12-23 16:58:20 | #107 | Lindqvist: payout file changed by svc-payout: /srv/payouts/batch-20261118.csv (payout-01) |

## Facts

| Type | Value | TLP | PAP |
|---|---|---|---|
| filename | `/srv/payouts/batch-20261118.csv` | AMBER | AMBER |
| hostname | `payout-01` | AMBER | AMBER |
| ip | `203.0.113.45` | AMBER | AMBER |
| other | `svc-payout` | AMBER | AMBER |

## What people did

- **Check the evidence** (completed, tomas@lindqvist.test)
  - 2026-12-23 17:17:01: Eight wrong passwords for svc-payout from 203.0.113.45, then a login. Afterwards two sudo commands, and at the end batch-20261118.csv was changed.
- **Attack, mistake or our own fault?** (completed, tomas@lindqvist.test)
  - 2026-12-23 17:17:07: Attack. The address isn't ours, and the same account appears in all four cases. The payout run is stopped, the file has been restored and the password changed. Elin Strand decided: major under DORA. Jonas Lund knows that the file holds names and account numbers of members.

## What our house did, and where it had to wait

| Handover | What was handed over | What had to wait, and why |
|---|---|---|
| Detective to post room | 15 alerts, all 15 in the book | nothing |
| Post room to case desk | 4 letters, 4 cases | about 20 minutes in the tray, because the case desk was asleep |
| Case desk to laboratory | 1 address, 90 out of 100 | nothing |
| Tomas to Maja | 1 request for a block: refused, then approved and done | until Maja had read the case |
| Case desk to noticeboard | 1 "seen again" for an address that was already known | until MISP was awake. The cases say so: "not reached" |

## What we'll do differently from tomorrow

- **The case desk stays awake at night.** Twenty minutes in the tray are fine for a letter, but not for a changed payout file. (Maja, by 31 January 2027)
- **Whoever takes over cashes up first.** `tools/reconcile.py` before the first coffee, not after it. (Tomas, from tomorrow)
