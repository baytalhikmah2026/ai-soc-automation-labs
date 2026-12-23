# Lab 53 Stretch Challenge: solution

Goal: turn Aurora's report into an event file, and mark only what a machine may act on.

`cti/events/bonus-mails.json`:

```json
{
  "uuid": "5ad1c0de-0053-4000-8000-000000000101",
  "info": "Bonus mails to members of Aurora (synthetic)",
  "date": "2026-12-01",
  "threat_level_id": "3",
  "analysis": "0",
  "distribution": "0",
  "Attribute": [
    {
      "uuid": "5ad1c0de-0053-4000-8000-000000000111",
      "type": "email-src",
      "category": "Payload delivery",
      "value": "bonus@aurora-bonus.test",
      "to_ids": true,
      "comment": "Sender of the bonus mails"
    },
    {
      "uuid": "5ad1c0de-0053-4000-8000-000000000112",
      "type": "url",
      "category": "Network activity",
      "value": "https://aurora-bonus.test/win",
      "to_ids": true,
      "comment": "The link in the mail"
    },
    {
      "uuid": "5ad1c0de-0053-4000-8000-000000000113",
      "type": "ip-src",
      "category": "Network activity",
      "value": "192.0.2.25",
      "to_ids": false,
      "comment": "Our own mail server, which passed the mail on. Context only!"
    }
  ]
}
```

The trap is `192.0.2.25`. It's in the report, and it looks like all the other addresses. But it's *your own* mail server. With `to_ids: true`, your watchlist would soon raise an alert for every mail the fund receives.

And the four members who clicked? That's a fact about people. It belongs in a case in TheHive and never on a board that others can read.

Take the event down again when you're done:

```bash
WHO=maja bash tools/misp.sh POST events/delete/5ad1c0de-0053-4000-8000-000000000101 '{}' | jq -r .message
```

The event file stays in your project? Then save it as well: `git add -A` and `git commit -m "Stretch"`. Otherwise delete it.
