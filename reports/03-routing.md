# Routing: one night through the post room

**For:** Elin Strand, security at the whole fund. **Measured with:** the 400 alerts of the alert day, seed 101.

## In one minute

All 400 alerts have a known end. 76 reached the analysts, 233 were only noted, 85 were repeats, and 6 were
damaged and lie in the tray with a reason. None is missing.

## The numbers

| What happened | Alerts |
|---|---|
| Came in | 400 |
| Refused by the front desk (now in `dlq/`) | 6 |
| Repeats, only counted | 85 |
| Accepted | 309 |
| ... of these: mail and case desk | 76 (1 critical, 1 high, 74 medium) |
| ... of these: only noted (low) | 233 |

## What the repeats were

| Source | Repeats |
|---|---|
| Logins on the payout server: the old password of `svc-report`, and the break-in itself | 39 |
| Notices from two laptops | 31 |
| Health messages | 12 |
| `sudo` commands | 3 |

The biggest entry in the book has 8 tries in one window: 203.0.113.45 against `svc-payout`, at 02:17. That was the
break-in. Nothing was hidden by counting; the number even makes it stand out.

## Decisions

| Decision | Reason |
|---|---|
| Same rule, machine and observables within 60 minutes count as one | One mail per hour and problem |
| One alert at a time | Otherwise two equal ones slip past the book together |
| Five tries with growing pauses, only for temporary failures | A restart is survived, a wrong letter isn't repeated |
| If the front desk is out of order, nothing gets in | Wazuh's messenger keeps the alert and comes back |

## What it can't do

- **A restart of n8n during a pause** leaves an alert at `accepted`. No dead letter is written. `tools/reconcile.py`
  reports it as `STUCK`, but only when somebody runs it.
- **The cash-up compares numbers, not names.** If the messenger gives up waiting and brings an alert twice, it counts
  twice. A negative number shows that, unless another one is missing at the same time.
- **At the full hour** a new window begins, so a repeat can be reported once more.
- **A crowd has to queue.** We measured about two alerts a second on one laptop. A storm of thousands would take a
  while. Nothing is lost, but it gets late.
- **The case desk is still a pretend one.** The real one comes in Module 4.
- **Nobody is told** when a letter lands in the tray. Somebody has to look.

## What a human still decides

Everything. The post room sorts, writes drafts and delivers. It blocks nobody and closes nothing.
