# Lab 48 Stretch Challenge: solution

Goal: a drill plan for a second responder that locks an account on the payout server. On paper only.

## Rules

1. One account at a time, and only accounts of the practice server `payout-01`.
2. No action without a case number, an approval by `maja` or `elin`, and four eyes.
3. **`svc-payout` needs one more person: Jonas Lund.** If this account is locked on a payout day, nobody gets their
   pension. The cure would do more harm than the illness.
4. Never the emergency account that the IT team uses to get back in. Otherwise we lock ourselves out.
5. The lock ends after 4 hours, or as soon as somebody takes it away. A new password comes first, then the unlocking.

## Drills

```json
[
  {"drill": "An analyst's test account", "account": "svc-report", "approved_by": ["maja"], "expect": "locked"},
  {"drill": "The payout account, only Maja", "account": "svc-payout", "approved_by": ["maja"], "expect": "refused"},
  {"drill": "The payout account, with Jonas", "account": "svc-payout", "approved_by": ["maja", "jonas"], "expect": "locked"},
  {"drill": "The emergency account", "account": "it-emergency", "approved_by": ["maja", "jonas"], "expect": "refused"},
  {"drill": "Nobody has approved", "account": "svc-report", "approved_by": [], "expect": "refused"}
]
```

The most important line isn't a rule but a question: "Who's harmed if this works perfectly?" With an address on a list,
that's almost nobody. With the payout account, it's every member.
