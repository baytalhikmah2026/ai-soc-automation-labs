# Lab 42 Stretch Challenge: solution

Goal: send a sample from the terminal, through TheHive, and wait for the answer.

```bash
CASE=__        # the number of your practice case
WORKER=$(bash tools/hive.sh GET 'connector/cortex/analyzer?range=all' |
  jq -r '.[] | select(.name == "ValidateObservable_1_0") | .id')
SAMPLE=$(bash tools/hive.sh POST query "{\"query\":[
    {\"_name\":\"getCase\",\"idOrName\":\"$CASE\"},
    {\"_name\":\"observables\"}
  ]}" | jq -r '.[] | select(.data == "203.0.113.45") | ._id')

JOB=$(bash tools/hive.sh POST connector/cortex/job \
  "{\"analyzerId\": \"$WORKER\", \"cortexId\": \"cortex\", \"artifactId\": \"$SAMPLE\"}" | jq -r ._id)

until bash tools/hive.sh GET "connector/cortex/job/$JOB" > tmp/job.json &&
      jq -e '.status == "Success" or .status == "Failure"' tmp/job.json > /dev/null; do
  sleep 2
done
jq '{status, report: .report.full}' tmp/job.json
```

```json
{
  "status": "Success",
  "report": {
    "status": "valid",
    "type": "IP address",
    "value": "203.0.113.45",
    "note": "Private IP address"
  }
}
```

Three things are worth a look:

- The question goes to TheHive, not to Cortex. So the report lands in the case, where the others can see it.
- `artifactId` is an old word for observable. You'll meet it in many places in this corner of TheHive.
- The loop asks "ready yet?" every two seconds. A job isn't done when the request comes back, it has only begun.
