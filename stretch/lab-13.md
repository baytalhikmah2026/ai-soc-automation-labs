# Lab 13 Stretch Challenge: solution

Goal: list only the names that were tried but don't exist.

```bash
visit guest

docker exec lq-wazuh-manager cat /var/ossec/logs/alerts/alerts.json \
  | jq -r 'select(.rule.id == "5710") | .data.srcuser' | sort | uniq -c
```

```text
      4 guest
```

(One line comes from the login program saying "Invalid user", the others from the wrong passwords.)

- Rule **5710** is "attempt to login using a non-existent user".
- The name sits in `srcuser` here, and not in `dstuser` as before. Wazuh's decoder treats a name that doesn't
  exist as something the visitor brought along, and a real account as the target.

Keep that difference in mind when you search: a search for `dstuser` alone misses everybody who guesses names.
