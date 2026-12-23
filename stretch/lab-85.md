# Lab 85, Stretch: Tomas may approve taking an address off

**The list first** (`policies/people.json`), below `approvers`:

```json
  "unblock_approvers": ["tomas"],
```

**Then the test**, at the end of `policies/response_test.rego`:

```rego
test_tomas_may_approve_the_way_back_but_nothing_else if {
	by_tomas := object.union(good, {"approved_by": "tomas", "requested_by": "priya"})
	response.allow with input as object.union(by_tomas, {"action": "unblock"})
	not response.allow with input as by_tomas
	not response.allow with input as object.union(by_tomas, {"action": "unblock", "requested_by": "tomas"})
}
```

`make policy` is red now: the first of the three lines fails. That's exactly how it should be before you've written the
rule.

**And then the rule**, below the first `approved` in `policies/response.rego`:

```rego
# Taking an address off is the smaller step
approved if {
	input.action == "unblock"
	input.approved_by in data.unblock_approvers
}
```

```bash
make policy
docker compose restart opa
```

```text
PASS: 7/7
```

Two rules with the same name mean "or". The four eyes didn't have to be touched: they're a line of their own in `allow`,
so they count for both ways.

If you keep it, change rule 4 in `docs/responders/lab-blocklist.md`, too. Otherwise the book for people and the book for
the referee say different things, and that's worse than no book at all.
