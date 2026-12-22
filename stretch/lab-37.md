# Lab 37 Stretch Challenge: solution

Goal: a second form, chosen by the ATT&CK technique.

`thehive/templates/payout-file.json` comes from the Stretch of Lab 33. If you skipped it, take the file from
[lab-33.md](lab-33.md) and run `bash tools/hive-templates.sh`.

The whole program `case-form.js` for the box `Fill in the form`:

```javascript
// An alert comes in, a filled-in form for TheHive goes out. No verdict, no DORA class: a person decides
const alert = $("The alert").first().json;

const SEVERITY = { low: 1, medium: 2, high: 3, critical: 4 };
// Which kind of attack (ATT&CK) gets which form? The first match wins
const FORMS = [
  [/^T(1110|1078)(\.|$)/, "credential-attack"],
  [/^T1565(\.|$)/, "payout-file"],
];
const template = FORMS.find(([pattern]) => alert.mitre?.some((m) => pattern.test(m.technique_id)))?.[1];

const form = {
  title: `${alert.title} (${alert.asset.name})`,
  description: [
    `**Where:** ${alert.asset.name} (${alert.asset.id})`,
    `**When:** ${alert.timestamp}`,
    `**Rule:** ${alert.rule.id}, level ${alert.rule.level ?? "?"}: ${alert.rule.name}`,
    "",
    "Opened by n8n. Nothing has been decided or blocked.",
  ].join("\n"),
  severity: SEVERITY[alert.severity],
  startDate: Date.parse(alert.timestamp),
  tags: [`lq:${alert.correlation_id}`, ...(template ? [template] : [])],
  customFields: {
    "correlation-id": alert.correlation_id,
    "member-data": alert.member_data,
    "dora-class": null,
  },
};
if (template) form.caseTemplate = template;

return [{ json: form }];
```

Publish `lq-deliver`, take the alert about the changed file from the alert day, and send it to the delivery:

```bash
jq -c 'select(.rule.id == "payout-file-changed") | .correlation_id = "LQ-20261118-0801"' data/alert-day/alert-day-v1.jsonl |
  curl -s -w '  %{http_code}\n' -X POST http://localhost:5678/webhook/replay \
    -H @<(printf 'Authorization: Bearer %s' "$(cat compose/wazuh/private/n8n-token)") -H 'Content-Type: application/json' -d @-
sleep 6
bash tools/hive.sh POST query '{"query":[{"_name":"listCase"},{"_name":"filter","_field":"tags","_value":"payout-file"}]}' \
  | jq -c '.[] | {title, severity, tags}'
```

```text
{"status":"accepted"}  202
{"title":"[Payout file] Payout file changed outside the payout run (payout-01)","severity":4,"tags":["lq:LQ-20261118-0801","payout-file"]}
```

The next kind of attack is one more line in the list `FORMS`, and nothing else.

**Before Lab 38**, put the version from the lab back, because the next labs build on it: run
`git restore workflows/n8n/code/case-form.js`, paste the file into `Fill in the form` again, and press **Publish**.
