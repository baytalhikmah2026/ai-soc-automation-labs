# Runbook: failed logins on a payment system

**For alerts with the rule** `payout-test`

**Why it matters:** the payout server pays pensions. Whoever gets in can send money elsewhere.

## Look (about 5 minutes)

1. Which account was tried? Is it a person or a service?
2. Where did it come from: one of our own addresses, or an unknown one?
3. Was there a successful login from the same address afterwards?

## Decide

- One of our own servers, and no successful login: most likely an outdated password. Tell the owner.
- An unknown address, and no successful login: keep watching, note the address in the case.
- A successful login after the failures: treat it as a break-in. Call Tier 2 (Tomas Berg) at once.

## Never

- Don't block an address or lock an account without a named person who approved it (ADR-0003).

## Close

Write down what you saw, what you decided and who approved it. Then close the case.
