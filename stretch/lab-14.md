# Lab 14 Stretch Challenge: solution

Goal: changes of `/srv/payouts/notes.txt` are reported, but without the content.

In `endpoint/ossec.conf`:

```xml
  <syscheck>
    <disabled>no</disabled>
    <directories realtime="yes" report_changes="yes" check_all="yes">/srv/payouts</directories>
    <nodiff>/srv/payouts/notes.txt</nodiff>
  </syscheck>
```

Hand over the new briefing, create the file, and change it a moment later:

```bash
docker compose restart endpoint
sleep 7
docker exec -u svc-payout lq-endpoint bash -c 'echo "first note" > /srv/payouts/notes.txt'
sleep 3
docker exec -u svc-payout lq-endpoint bash -c 'echo "a private remark" >> /srv/payouts/notes.txt'
```

```bash
docker exec lq-wazuh-manager cat /var/ossec/logs/alerts/alerts.json \
  | jq -c 'select(.syscheck.path == "/srv/payouts/notes.txt") | [.rule.id, .syscheck.event, .syscheck.diff]'
```

```text
["554","added",null]
["550","modified","Diff truncated due to 'nodiff' configuration detected for this file."]
```

Fingerprint, size and time are still reported. Only the text stays private.

The course goes on without this line, so put the briefing back: `git restore endpoint/ossec.conf`, and then
`docker compose up -d --force-recreate --wait endpoint`.
