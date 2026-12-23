# Lab 57 Stretch Challenge: solution

Goal: one question to the noticeboard about every address of the alert day.

```bash
question=$(jq -c -s '{returnFormat: "json", to_ids: 1, includeEventTags: 1,
  value: ([.[].observables[] | select(.type == "ip") | .value] | unique)}' data/alert-day/alert-day-v1.jsonl)
echo "asked about $(jq '.value | length' <<< "$question") addresses"
WHO=n8n bash tools/misp.sh POST attributes/restSearch "$question" \
  | jq -r '.response.Attribute[] | "known: \(.value)  (\(.Event.info))"'
```

```text
asked about 124 addresses
known: 203.0.113.45  (PayoutPhish: fake payout mails to pension members (synthetic))
```

`jq -s` reads all lines into one big list, and `unique` keeps every address only once. MISP takes a whole list as `value`, so one question is enough.

One out of 124! Most addresses of a day are unknown to the board, and that's normal. And it's why "nothing found" must never be read as "harmless": some of the other 123 were guessing passwords, too.

n8n also has a ready-made **MISP** node that can search for attributes. For a single simple question it's handy. We use the HTTP Request because its key is locked to one address, and because we also get the score.
