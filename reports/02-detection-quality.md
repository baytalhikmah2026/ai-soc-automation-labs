# Detection quality: the night of 17 November

**For:** Elin Strand, security at the whole fund. **Measured with:** the 400 log lines of the alert day, seed 101.

## In one minute

The detective now sees all 12 lines of the break-in, and rings the big alarm twice: when the guessed password
works, and when the payout file changes. Alarms for nothing went down from 236 to 41, and 40 of those have one
single cause.

## The numbers

| | Before | After |
|---|---|---|
| Alerts for the night | 263 | 264 |
| Break-in lines seen (of 12) | 11 | 12 |
| Highest level in the break-in | 7 | 12 |
| False positives (level 5 and up) | 236 | 41 |

A *false positive* here is an alert from level 5 on whose line doesn't belong to the break-in.

## What we changed

| Change | Rule | Reason |
|---|---|---|
| Single portal failures are only noted | 100110, level 3 | 196 lines, from many addresses. Members mistype |
| The file watcher can be read | 100120 to 100122 | The changed payout file was invisible |
| Five failures in five minutes | 100130 to 100132 | The intruder took 140 seconds for eight tries; Wazuh's own rule allows 120 |
| Failures, then a login | 100133, level 12 | This is the moment to wake somebody up |

## Was there a storm on the member portal?

No. 196 failed logins sound like one, but they come from all over the night and from many addresses. No address
failed more than 7 times in eight hours. A real storm from one address would set off rule 100132.

## What still rings for nothing

- **40 alerts:** `svc-report` on the file server uses an old password. We don't silence it. The owner has to change it.
- **1 alert:** an address with 7 portal failures, squeezed together by the fast replay.

## What we still can't see

- An intruder who looks around without `sudo`. Of six harmless discovery commands, one left a trace.
- Somebody who tries only once every two minutes. That stays below five in five minutes.
- `sudo` by a service account in this night is only level 3 or 4.

## Names

Our contract from Lab 7 and Wazuh use different names for the same thing:

| In the contract | In Wazuh |
|---|---|
| `payout-login-failed` | 100101, 5760 |
| `payout-login-ok` | 5715, 100133 |
| `admin-command` | 5402, 5403 |
| `payout-file-changed` | 100121 (100100 for a real file) |
| `member-login-failed` | 100110 |
| `planned-change` | 100122 (silent) |
