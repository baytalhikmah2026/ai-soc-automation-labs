# Lab 54 Stretch Challenge: solution

Goal: translate the labels of an event into TheHive's numbers.

```bash
E=5ad1c0de-0053-4000-8000-000000000001
WHO=tomas bash tools/misp.sh GET "events/view/$E" \
  | jq -c --slurpfile labels cti/labels.json '
      [.Event.Tag[].name] as $have
      | {tlp: ($have | map($labels[0].tlp[.].thehive // empty) | first),
         pap: ($have | map($labels[0].pap[.].thehive // empty) | first)}'
```

```text
{"tlp":2,"pap":1}
```

`--slurpfile` reads a second file into a variable, always as a list, and that's why there's a `[0]`. For each label on the event, we look into both tables. `// empty` throws away whatever isn't in the table.

So a case about PayoutPhish gets TLP 2 (amber) and PAP 1 (green).
