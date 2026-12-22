# Lab 11 Stretch Challenge: solution

Goal: one command that lists only the containers whose health check fails.

```bash
docker ps --filter "health=unhealthy" --format 'table {{.Names}}\t{{.Status}}'
```

While all is well, you see only the heading:

```text
NAMES     STATUS
```

Now make a service sick on purpose. Send the detective home, but leave the lights on in the office:

```bash
docker compose exec wazuh.manager /var/ossec/bin/wazuh-control stop
```

Wait half a minute and ask again:

```text
NAMES              STATUS
lq-wazuh-manager   Up 6 minutes (unhealthy)
```

Read that line twice: `Up` **and** `unhealthy`. The container is running, so a quick look at `docker ps`
could fool you. Only the health check, which knocks on the door every ten seconds, noticed that nobody
answers any more. (It waits for three failed knocks in a row before it says so.)

Bring the detective back:

```bash
docker compose restart wazuh.manager
docker compose --profile wazuh up -d --wait
```
