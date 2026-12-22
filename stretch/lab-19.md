# Lab 19 Stretch Challenge: solution

Goal: the rule also finds login attempts as `root`. We work on copies, so the original stays as it is.

```bash
mkdir -p tmp
cp detections/sigma/ssh_failed_password_payout.yml tmp/ssh_failed_password_payout_root.yml
cp data/samples/sigma-events.jsonl tmp/sigma-events-root.jsonl
nano tmp/ssh_failed_password_payout_root.yml
```

Give the copy an `id` of its own (`uv run python -c "import uuid; print(uuid.uuid4())"` makes one), and change the
`detection` part:

```yaml
detection:
  selection:
    message|startswith: 'Failed password for'
    host: payout-01
    user|startswith: 'svc-'
  selection_root:
    message|startswith: 'Failed password for'
    host: payout-01
    user: root
  filter_known:
    source_ip: 192.0.2.30
  condition: (selection or selection_root) and not filter_known
```

The sixth event, at the end of `tmp/sigma-events-root.jsonl`:

```json
{"host": "payout-01", "message": "Failed password for root from 203.0.113.45 port 40199 ssh2", "user": "root", "source_ip": "203.0.113.45"}
```

```bash
sigma match --product linux --service sshd --events tmp/sigma-events-root.jsonl tmp/ssh_failed_password_payout_root.yml
```

It reports two matches, events `#1` and `#6`.

The brackets matter. Without them, Sigma reads "and" before "or": "selection, **or** (root and not the known sender)".
Then the filter would no longer protect the first selection, and `svc-report` would be back.
