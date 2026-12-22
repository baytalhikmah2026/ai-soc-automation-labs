# Lab 31 Stretch Challenge: solution

Goal: ask from inside `payout-01` which doors it can reach.

```bash
docker compose up -d --no-deps endpoint
docker exec lq-endpoint bash -c '
  for door in thehive/9000 cassandra/9042 elasticsearch/9200; do
    timeout 3 bash -c "exec 3<>/dev/tcp/$door" 2>/dev/null && echo "$door open" || echo "$door closed"
  done'
docker compose stop endpoint
```

```text
thehive/9000 open
cassandra/9042 closed
elasticsearch/9200 closed
```

Does the open door worry us? A little. Somebody on `payout-01` would see TheHive's login page, and that's why the
factory password had to go first. They'd still need a login. The two databases, one of them without any password,
stay out of reach, and that's what the basement is for.

In a bigger company, `payout-01` and TheHive wouldn't share a network at all.
