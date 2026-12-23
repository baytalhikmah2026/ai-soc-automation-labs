# Lab 51 Stretch Challenge: solution

Goal: say how many days the certificate has left, and complain in time.

`tools/cert-days.sh`:

```bash
#!/usr/bin/env bash
# How many days is MISP's certificate still valid? Usage: bash tools/cert-days.sh [limit in days]
set -euo pipefail

LIMIT=${1:-30}
last=$(openssl x509 -in compose/misp/private/cert.pem -noout -enddate | cut -d= -f2)
days=$(( ( $(date -d "$last" +%s) - $(date +%s) ) / 86400 ))

if [ "$days" -lt "$LIMIT" ]; then
  echo "RENEW SOON: $days days left"
  exit 1
fi
echo "OK: $days days left"
```

```text
$ bash tools/cert-days.sh
OK: 729 days left
$ bash tools/cert-days.sh 1000
RENEW SOON: 729 days left
```

The `exit 1` is for programs: a nightly job can notice it and write you a message.

On macOS, `date` reads dates differently. There, replace `date -d "$last" +%s` with `date -j -f '%b %e %T %Y %Z' "$last" +%s`.

To renew the certificate, put both files aside, run `bash tools/misp-cert.sh`, and start the glass door again with `docker compose --profile cti up -d --force-recreate --no-deps misp-nginx`.

The file stays in your project? Then save it as well: `git add -A` and `git commit -m "Stretch"`. Otherwise delete it.
