# Lab 36 Stretch Challenge: solution

Goal: the number of cases that aren't closed.

```bash
open_cases() {
  bash tools/hive.sh POST query '{"query":[
    {"_name":"listCase"},
    {"_name":"filter","_ne":{"_field":"stage","_value":"Closed"}},
    {"_name":"count"}
  ]}'
  echo
}

open_cases
CASE=$(bash tools/hive.sh POST case '{"title":"Practice","description":"Only for counting"}' | jq -r .number)
sleep 2
open_cases
bash tools/hive.sh DELETE "case/$CASE"
```

```text
0
1
```

The two seconds are for TheHive's search: a new case can be opened at once, but it takes a moment until it shows
up in lists and counts. Remember that for Lab 37.

Did you notice the last line? Our key was allowed to delete the case. That's the gap described in `docs/roles.md`.
