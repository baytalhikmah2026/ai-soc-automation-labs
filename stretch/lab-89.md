# Lab 89, Stretch: how old is the last copy?

`tools/last-copy.sh`:

```bash
#!/usr/bin/env bash
# When was each service copied for the last time? More than 7 days ago is too long.
set -euo pipefail

old=0
for service in n8n thehive; do
  last=$(ls -d backups/"$service"-2* 2>/dev/null | tail -1 || true)
  if [ -z "$last" ]; then echo "$service: no copy at all"; old=1; continue; fi
  age=$(( ( $(date +%s) - $(date -d "$(cat "$last/taken-at")" +%s) ) / 86400 ))
  echo "$service: $age days old ($last)"
  [ "$age" -le 7 ] || old=1
done
exit $old
```

```bash
bash tools/last-copy.sh; echo "exit $?"
```

```text
n8n: 0 days old (backups/n8n-20261223-143804)
thehive: 0 days old (backups/thehive-20261223-151500)
exit 0
```

To see it complain, make a copy look older for a moment:
`echo 2026-12-01T00:00:00Z > "$(ls -d backups/n8n-2* | tail -1)/taken-at"`. Afterwards, make a new copy. Never leave a
label on a parachute that you've changed by hand.

`date -d` works like this on Linux and in WSL. On macOS, it's `date -j -f %Y-%m-%dT%H:%M:%SZ "$(cat …)" +%s`.

The exit code makes it useful for others: Uptime Kuma can't run it, but a timer on your computer can, and then call a
push monitor (Lab 86). "The copy was made" becomes a sign of life like any other.
