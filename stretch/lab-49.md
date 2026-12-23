# Lab 49 Stretch Challenge: solution

Goal: a weekly look at the refusals. Who was refused how often, and why?

```bash
jq -rs 'map(select(.result == "refused"))
        | group_by([.reason, .requested_by])
        | map({times: length, reason: .[0].reason, who: .[0].requested_by})
        | sort_by(-.times)[]
        | "\(.times)x  \(.reason)  (\(.who))"' cortex/blocklist/audit.jsonl
```

```text
1x  nobody from the short list has approved it  (tomas)
```

How to read it: one refusal is a slip. Ten refusals for the same reason mean that something doesn't fit, and mostly it
isn't the person. Perhaps nobody can be reached at night to approve. Then the plan needs a third name on the short list,
and not the analyst a telling-off.
