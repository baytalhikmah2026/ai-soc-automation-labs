# Lab 35 Stretch Challenge: solution

Goal: a second case, about the ghost in the payout file, that TheHive connects with the first one.

You can click it together on the website. Here is the same with commands:

```bash
setting() { grep "^$1=" .env | cut -d= -f2-; }
hive() { curl -s -u "tomas@lindqvist.test:$(setting THEHIVE_TOMAS_PASSWORD)" -H 'Content-Type: application/json' "$@"; }
API=http://localhost:9000/api/v1

CASE=$(hive "$API/case" -d '{
  "title": "A payment nobody ordered",
  "description": "One line was added to batch-20261118.csv on payout-01.",
  "severity": 3,
  "tags": ["payout-file"],
  "customFields": { "correlation-id": "LQ-20261222-9002", "member-data": true, "dora-class": null }
}' | jq -r .number)

hive "$API/case/$CASE/observable" -d '{"dataType":"hostname","data":["payout-01"]}' -o /dev/null -w '%{http_code}\n'
hive "$API/case/$CASE/observable" -d '{"dataType":"filename","data":["/srv/payouts/batch-20261118.csv"]}' -o /dev/null -w '%{http_code}\n'
hive -X PATCH "$API/case/$CASE" -w '%{http_code}\n' -d '{
  "status": "TruePositive", "impactStatus": "NoImpact",
  "summary": "Our own exercise in Lab 14. The file was restored.",
  "customFields": { "dora-class": "not major" }
}'

sleep 2
hive "$API/query" -d "{\"query\":[{\"_name\":\"getCase\",\"idOrName\":\"$CASE\"},{\"_name\":\"linkedCases\"}]}" \
  | jq -c '.[] | {number, title, linksCount}'
```

```text
201
201
204
{"number":1,"title":"[Credential attack] Nine wrong passwords on payout-01","linksCount":1}
```

One link: both cases have the observable `payout-01`. `member-data` is `true` this time, because the payout file
contains names and account numbers.
