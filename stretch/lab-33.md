# Lab 33 Stretch Challenge: solution

Goal: a second template for a changed payout file.

Save this as `thehive/templates/payout-file.json`:

```json
{
  "name": "payout-file",
  "displayName": "Payout file changed",
  "titlePrefix": "[Payout file]",
  "description": "A file in /srv/payouts was changed. This may move members' money.",
  "severity": 4,
  "tlp": 2,
  "pap": 2,
  "tags": ["payout-file"],
  "tasks": [
    {
      "group": "1 Look",
      "title": "Who changed which line?",
      "description": "Wazuh shows the difference between the old and the new file.",
      "order": 0
    },
    {
      "group": "2 Decide",
      "title": "Was this change planned?",
      "description": "Ask the owner of the payout service, by phone and not by e-mail.",
      "order": 1,
      "mandatory": true
    },
    {
      "group": "3 Act",
      "title": "Hold the payment run until the file is confirmed",
      "description": "Only the owner of the payout service may stop or release the run.",
      "order": 2
    }
  ]
}
```

```bash
bash tools/hive-templates.sh
```

```text
credential-attack: updated
payout-file: created
```

Severity 4 is critical: here, members' money may be on its way to a stranger. And why by phone? If somebody is
sitting in our systems, a mail asking "Did you change this file?" may be answered by the wrong person.
