# Lab 15 Stretch Challenge: solution

Goal: one more audit rule that records every write to the payout folder.

Add this to `endpoint/audit/lindqvist.rules`, below the two other watches:

```text
-w /srv/payouts -p wa -k audit-wazuh-w
```

```bash
grep -c '^-w' endpoint/audit/lindqvist.rules
```

```text
3
```

The label is `audit-wazuh-w`, because the rule is about writes. A name of your own, such as `payouts`, would be
recorded by Linux just as well, but Wazuh's list of labels doesn't know it. You've seen in "Break It" what
happens then.

On a real server, this rule and the file monitoring from Lab 14 would complete each other: file monitoring
shows *what* changed, line by line, and the audit record shows *who* did it (`auid`).
