# Lab 30 Stretch Challenge: solution

Transfer task: a reported phishing mail goes through the post room, without a change in n8n.

Save this as `data/samples/phishing-report.json`:

```json
{
  "schema_version": "1.0",
  "correlation_id": "LQ-20261222-0001",
  "alert_id": "phishing-report-0001",
  "source": "synthetic",
  "timestamp": "2026-12-22T08:12:00Z",
  "title": "Reported mail asks for a login on a strange page",
  "severity": "medium",
  "rule": {
    "id": "phishing-report",
    "name": "Suspicious mail reported by an employee",
    "level": 8,
    "groups": ["phishing", "reported-by-human"]
  },
  "mitre": [{ "technique_id": "T1566.002", "tactic": "initial-access" }],
  "asset": { "name": "mailbox-birgitta", "id": "not-in-the-list", "ip": "0.0.0.0" },
  "observables": [
    { "type": "mail", "value": "helpdesk@lindqvist-support.example", "role": "sender" },
    { "type": "domain", "value": "lindqvist-support.example", "role": "sender" },
    { "type": "url", "value": "http://login.lindqvist-support.example/mail", "role": "link" }
  ],
  "member_data": false,
  "synthetic": true,
  "raw": { "subject": "Your mailbox is full, log in now" }
}
```

Check it at the front desk first, then send it twice:

```bash
uv run tools/validate.py data/samples/phishing-report.json
TOKEN=$(cat compose/wazuh/private/n8n-token)
for i in 1 2; do
  curl -s -w '  %{http_code}\n' -X POST http://localhost:5678/webhook/alert \
    -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d @data/samples/phishing-report.json
done
```

```text
1 valid, 0 rejected
{"status":"accepted","correlation_id":"LQ-20261222-0001"}  202
{"status":"duplicate","correlation_id":"LQ-20261222-0001"}  200
```

**What was the same?** Front desk, book, shelf, draft and case desk. None of them knows, or cares, where an alert
comes from.

**What was different?** There's no machine and no log line. The *asset* is a mailbox, and the *observables* are an
address, a domain and a link.

**Which idea carried over?** Translate once at the entrance, and everybody inside speaks one language. For real
mails you'd add one more clerk like `Normalise`, and nothing behind it would change.
