# Lab 10 Stretch Challenge: solution (transfer task)

Goal: an alert from a badge reader at a server room door becomes a case stub, with the contract
and the programs unchanged.

`data/samples/badge-reader.json`:

```json
{
  "schema_version": "1.0",
  "correlation_id": "LQ-20261121-0001",
  "alert_id": "door-3-000871",
  "source": "badge-reader",
  "timestamp": "2026-11-21T01:52:00Z",
  "title": "Badge refused five times at the server room door",
  "severity": "medium",
  "rule": {
    "id": "badge-refused",
    "name": "Badge refused several times",
    "groups": ["physical", "door"]
  },
  "asset": { "name": "door-serverroom", "id": "LQ-DOOR-003", "ip": "192.0.2.90" },
  "observables": [
    { "type": "other", "value": "badge 004417", "role": "badge" }
  ],
  "member_data": false,
  "synthetic": true,
  "raw": { "full_log": "2026-11-21 02:52:00 door=3 badge=004417 result=refused count=5" }
}
```

```bash
uv run tools/validate.py data/samples/badge-reader.json
uv run tools/casestub.py data/samples/badge-reader.json --out tmp
```

What needed a thought:

- **No `level`.** The door doesn't know Wazuh's scale, and the contract doesn't insist on it.
- **The badge** has no type of its own, so it's `other`, and the role explains it.
- **The door's clock** shows Swedish time (02:52). In November that's one hour ahead of UTC.
- **No ATT&CK technique.** The field is optional. An empty field is better than an invented one.
- **`member_data` is false:** badges belong to staff, not to pension members. A staff badge is still
  personal data, so Jonas would like to hear about a new source like this.

The case stub says "No runbook for this rule yet". The answer to that is a file called
`docs/runbooks/badge-refused-alert.md`, with the same parts as the first runbook: look, decide,
never, close.

Three questions to finish:

- **What is the same?** One form, one check at the door, one case file per alert.
- **What is different?** The source is a door and not a computer, and it has its own clock and words.
- **Which principle worked in both?** Translate at the entrance, and everything behind it stays as
  it is.
