# Lab 29 Stretch Challenge: solution

Goal: count all dead letters by stage and reason, the most frequent one first.

```bash
find dlq -name '*.json' -exec jq -r '"\(.stage)  \(.reason)"' {} + | sort | uniq -c | sort -rn
```

```text
      2 validate  $.timestamp '2026-11-31T25:00:00Z' is not a 'date-time'
      1 deliver  the case desk answered 500
```

- `find … -exec … {} +` hands all files to one `jq`, also the ones in `dlq/done`.
- `\( )` puts a value into a text.
- `uniq -c` only counts lines that follow each other, so `sort` comes first. The second `sort -rn` sorts by
  number, the biggest on top.

Reasons with changing parts (a time, a name) don't add up nicely. That's a good argument for short, equal
reasons, such as "the case desk answered 500", and for keeping the details in the alert.
