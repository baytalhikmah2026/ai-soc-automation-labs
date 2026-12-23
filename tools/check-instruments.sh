#!/usr/bin/env bash
# Asks every instrument questions to which we know the answers. For after each change on the shelf.
set -euo pipefail

wrong=0
while IFS=$'\t' read -r name type question label; do
  case "$name" in '#'*) continue ;; esac
  if bash tools/try-instrument.sh "$name" "$type" "$question" < /dev/null |
     jq -e --arg label "$label" '.labels | index($label)' > /dev/null; then
    echo "ok     $name $question"
  else
    echo "WRONG  $name $question: expected $label"
    wrong=1
  fi
done < cortex/known-answers.tsv
exit $wrong
