# Lab 38 Stretch Challenge: solution

Goal: n8n's account leaves a note in a task.

```bash
TASK=$(bash tools/hive.sh POST query '{"query":[
    {"_name":"listCase"},
    {"_name":"filter","_field":"tags","_value":"lq:LQ-20261118-0902"},
    {"_name":"tasks"}
  ]}' | jq -r '.[] | select(.title == "Where does it come from?") | ._id')

bash tools/hive.sh POST "task/$TASK/log" '{"message":"192.0.2.30 is one of our own addresses."}' | jq '{message, _createdBy}'
bash tools/hive.sh GET "task/$TASK" | jq '{title, status, assignee}'
```

```text
{
  "message": "192.0.2.30 is one of our own addresses.",
  "_createdBy": "n8n@lindqvist.test"
}
{
  "title": "Where does it come from?",
  "status": "InProgress",
  "assignee": "n8n@lindqvist.test"
}
```

That's what changed: whoever writes the first note takes over the task. For a person that's practical. For a program
it's misleading, because now it looks as if somebody were working on it. So give the task back:

```bash
bash tools/hive.sh PATCH "task/$TASK" '{"assignee": null, "status": "Waiting"}'
```

The note stays, and the task is free again.
