# Lab 16 Stretch Challenge: solution

Goal: changes in the archive are noted as an everyday event, while the batch files keep level 12.

In `detections/wazuh/lq_rules.xml`, below rule 100100:

```xml
  <rule id="100102" level="3">
    <if_sid>100100</if_sid>
    <field name="file">^/srv/payouts/archive/</field>
    <description>Lindqvist: archived payout file changed: $(file)</description>
  </rule>
```

Proofread, restart, and try both:

```bash
docker exec lq-wazuh-manager /var/ossec/bin/wazuh-analysisd -t
docker compose restart wazuh.manager
docker compose --profile wazuh up -d --wait
docker exec -u svc-payout lq-endpoint bash -c "mkdir -p /srv/payouts/archive; echo a > /srv/payouts/archive/old.csv"
sleep 3
docker exec -u svc-payout lq-endpoint bash -c "echo b >> /srv/payouts/archive/old.csv"
docker exec -u svc-payout lq-endpoint bash -c "echo x >> /srv/payouts/batch-20261118.csv"
sleep 5
docker exec lq-wazuh-manager tail -n 3 /var/ossec/logs/alerts/alerts.json | jq -c '[.rule.id, .rule.level, .rule.description]'
```

```text
["554",5,"File added to the system."]
["100102",3,"Lindqvist: archived payout file changed: /srv/payouts/archive/old.csv"]
["100100",12,"Lindqvist: payout file changed: /srv/payouts/batch-20261118.csv"]
```

Level 3 is the lowest level our manager writes down (`log_alert_level` in its settings). With level 2, the change
would leave no trace at all, and for payout data that's too little.

The course goes on without this rule: `git restore detections/wazuh/lq_rules.xml`, then restart the manager.
