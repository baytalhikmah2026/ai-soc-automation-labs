# Lab 39 Stretch Challenge: solution

Goal: all open cases, the one with the most notes first.

```bash
bash tools/hive.sh POST query '{"query":[
    {"_name":"listCase"},
    {"_name":"filter","_ne":{"_field":"stage","_value":"Closed"}}
  ]}' |
  jq -r '.[] | [.number, .title] | @tsv' |
  while IFS=$'\t' read -r number title; do
    notes=$(bash tools/hive.sh POST query '{"query":[
        {"_name":"getCase","idOrName":"'"$number"'"},
        {"_name":"comments"},
        {"_name":"count"}
      ]}' < /dev/null)
    printf '%3d  #%s  %s\n' "$notes" "$number" "$title"
  done | sort -rn
```

```text
 29  #65  File changed by an update (files-01)
 19  #66  File changed by an update (portal-01)
  0  #75  [Credential attack] Failed login on the payout server (payout-01)
```

Your case numbers are different. The `< /dev/null` matters: without it, a program inside the loop may swallow the
rest of the list, and you'd see only the first case.

And what does the list tell you? The two loudest stories are planned updates. Nobody is attacking there. That's a rule
that should know about planned changes.
