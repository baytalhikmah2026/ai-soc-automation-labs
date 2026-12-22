# Lab 26 Stretch Challenge: solution

Goal: alerts with member data also go to the data protection team.

In `Write the draft`, decide who gets the mail, and hand it over as one more field:

```js
const to = alert.member_data ? "soc@lindqvist.test, privacy@lindqvist.test" : "soc@lindqvist.test";

return [{ json: { to, subject: `[${alert.severity}, ${howSoon}] ${alert.title}`, text } }];
```

In `Send to the analysts`, change **To Email** into the expression `{{ $json.to }}`. Publish, and try both kinds:

```bash
TOKEN=$(cat compose/wazuh/private/n8n-token)
for m in true false; do
  jq --argjson m "$m" '.member_data = $m' data/samples/payout-test.json |
    curl -s -X POST http://localhost:5678/webhook/alert \
      -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d @-
done
sleep 2
curl -s http://localhost:8025/api/v1/messages | jq -c '.messages[0:2][] | [.To[].Address]'
```

```text
["soc@lindqvist.test"]
["soc@lindqvist.test","privacy@lindqvist.test"]
```

The newest mail comes first. `--argjson` hands over a real `true` or `false`, where `--arg` would make a text of it.
And notice what the second team does *not* get: the member number. They know where to look it up.

The next labs work with one recipient. If you want to keep your version, that's fine, too.
