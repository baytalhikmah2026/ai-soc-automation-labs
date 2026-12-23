#!/usr/bin/env bash
# Looks for passwords and keys that are about to go into Git, or that are already there.
# Usage: bash tools/secret-scan.sh staged            this commit (the hook calls it)
#        bash tools/secret-scan.sh history [FILE]    every commit so far; FILE gets the list as JSON
set -u

IMAGE=zricethezav/gitleaks:v8.30.1
case ${1:-} in
  staged)  what=(--pre-commit --staged --verbose) ;;
  history) what=(--report-format json --report-path -) ;;
  *) sed -n '3,4s/^# //p' "$0"; exit 2 ;;
esac

report=$(mktemp); diary=$(mktemp)
trap 'rm -f "$report" "$diary"' EXIT
docker run --rm -v "$PWD:/repo:ro" "$IMAGE" git /repo "${what[@]}" \
  --redact --no-banner --no-color --exit-code 3 > "$report" 2> "$diary"
result=$?

# A guard who couldn't look must never say "all clear"
if [ "$result" -ne 0 ] && [ "$result" -ne 3 ] || grep -q ' ERR ' "$diary"; then
  grep -m 3 " ERR " "$diary" || tail -3 "$diary"
  echo "The scan did not work, so nobody knows. Nothing is clean until it does."
  exit 2
fi
if [ "$1" = history ]; then
  [ -z "${2:-}" ] || cp "$report" "$2"
  grep -oE '[0-9]+ commits scanned' "$diary"
  echo "$(jq length "$report") findings"
else
  cat "$report"
fi
[ "$result" -eq 0 ]
