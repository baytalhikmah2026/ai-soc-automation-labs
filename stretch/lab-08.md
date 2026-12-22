# Lab 8 Stretch Challenge: solution

Goal: create a second night with seed 202 and find the break-in without opening its manifest.

```bash
uv run tools/alertgen.py night --seed 202 --out tmp/night-202
```

First look for the loudest alerts. High and critical are rare, so they are a good start:

```bash
jq -r 'select(.severity == "high" or .severity == "critical")
       | [.timestamp, .correlation_id, .asset.name, .title] | @tsv' \
  tmp/night-202/alert-day-v1.jsonl
```

```text
2026-11-18T02:20:10Z	LQ-20261118-0160	payout-01	Login on the payout server from an unknown address
2026-11-18T02:29:00Z	LQ-20261118-0167	payout-01	Payout file changed outside the payout run
```

Then ask what else happened on that server, with the nightly job left out:

```bash
jq -r 'select(.asset.name == "payout-01")
       | select([.observables[].value] | index("svc-report") | not)
       | [.timestamp, .correlation_id, .severity, .title] | @tsv' \
  tmp/night-202/alert-day-v1.jsonl
```

Twelve lines, from 02:17:00 to 02:29:00: eight guesses, a login, two commands, a changed file.
Compare them with the manifest at the end:

```bash
jq -r '.break_in[]' tmp/night-202/manifest.json
```

What stayed the same as in the first night: the number of alerts of each kind, and the story of
the break-in. What changed: the members, the times of the noise, and the fingerprint. Look closely
and you'll also see that the login's number is another one, because less noise came before it.
