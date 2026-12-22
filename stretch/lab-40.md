# Lab 40 Stretch Challenge: solution

Goal: a form of our own for a lost staff laptop. Save it as `thehive/templates/lost-laptop.json`:

```json
{
  "name": "lost-laptop",
  "displayName": "Lost staff laptop",
  "titlePrefix": "[Lost laptop] ",
  "description": "A staff laptop is missing. First protect the data, then look for the device.",
  "severity": 2,
  "tlp": 2,
  "pap": 2,
  "tags": ["lost-laptop"],
  "customFields": [
    { "name": "member-data", "order": 0 },
    { "name": "dora-class", "order": 1 }
  ],
  "tasks": [
    { "group": "1 Look", "title": "Whose laptop, and where was it last seen?", "order": 0 },
    { "group": "1 Look", "title": "Was the disk encrypted?", "order": 1 },
    { "group": "2 Decide", "title": "Can members' data be in the wrong hands?", "order": 2, "mandatory": true },
    { "group": "3 Act", "title": "Lock the account and end all sessions, with a named approval", "order": 3 },
    { "group": "4 Close", "title": "Write the summary", "order": 4 }
  ]
}
```

```bash
bash tools/hive-templates.sh
```

```text
credential-attack: updated
lost-laptop: created
```

Three decisions are in it:

- **"Was the disk encrypted?" is the second question.** With an encrypted disk, a device is gone. Without one, perhaps
  the data is gone as well. Everything that follows depends on this answer.
- **The mandatory question is about members' data,** not about an attack. Nobody has attacked anybody here. The question
  that must not be forgotten is a different one in every form.
- **Locking comes before searching for the device,** but only with a name next to it, as in every form of ours.
