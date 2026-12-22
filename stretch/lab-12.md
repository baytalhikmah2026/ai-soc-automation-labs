# Lab 12 Stretch Challenge: solution

Goal: a group for the payment systems, with `payout-01` in it.

```bash
docker exec lq-wazuh-manager /var/ossec/bin/agent_groups -a -g payment-systems -q
docker exec lq-wazuh-manager /var/ossec/bin/agent_groups -a -i 001 -g payment-systems -q
docker exec lq-wazuh-manager /var/ossec/bin/agent_groups -l
```

```text
Group 'payment-systems' created.
Group 'payment-systems' added to agent '001'.
Groups (2):
  default (1)
  payment-systems (1)
Unassigned agents: 0.
```

- `-a` means "add". With `-g` alone it adds a group; with `-i 001` as well it adds an agent to that group.
- `-q` means "quiet": don't ask whether you're sure.
- An agent may be in several groups. `payout-01` is still in `default`, too.

Later you could give the whole group one shared briefing, and every new payment server would get it by
joining. The course doesn't need the group, so take it away again:

```bash
docker exec lq-wazuh-manager /var/ossec/bin/agent_groups -r -g payment-systems -q
```
