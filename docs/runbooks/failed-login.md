# Runbook: failed logins, then a success

**For Wazuh rules** 100130, 100131 and 100132 (five failures in five minutes) and 100133 (failures, then a login)

**Why it matters:** somebody may be guessing a password, and 100133 says they may have found it.

## Look (about 5 minutes)

1. Which address is it? Our own servers begin with `192.0.2.`
2. Which account? A person mistypes. A service doesn't.
3. What happened after the last failure: a login, an admin command, a changed file?

## Decide

- Five failures from one of our own servers, always the same service: most likely an old password. Tell the owner.
- Five failures from an unknown address, no login: keep watching for 30 minutes, note the address in the case.
- 100133, or a payout file changed afterwards (100121): treat it as a break-in. Call Tier 2 (Tomas Berg) at once.

## Never

- Don't block an address or lock an account without a named person who approved it (ADR-0003).
- Don't switch a rule off because it's loud. Fix the cause, or make the rule more exact.

## Close

Write down what you saw, what you decided and who approved it. Then close the case.
