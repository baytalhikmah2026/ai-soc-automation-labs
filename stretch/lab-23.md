# Lab 23 Stretch Challenge: solution

Goal: the messenger only carries alerts from level 5 upwards.

Wazuh decides when he's sent off, so the change belongs into `compose/wazuh/ossec.conf`:

```xml
  <integration>
    <name>custom-n8n</name>
    <level>5</level>
    <alert_format>json</alert_format>
  </integration>
```

A changed `ossec.conf` needs a new container:

```bash
docker compose --profile wazuh up -d --wait --force-recreate wazuh.manager
```

Now try both kinds:

```bash
docker compose restart endpoint     # "Wazuh agent started", level 3: no run in n8n
visit maja                          # a wrong password, level 5: new runs
```

The small notes are still in the detective's notebook. They're only not carried next door any more.

Set the level back to 3 and recreate the manager once more. In Lab 30, we count every single alert.
