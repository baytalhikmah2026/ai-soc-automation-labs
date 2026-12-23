# Lab 84, Stretch: a new lock, and nobody has to trust anything new

**Look at today's certificate first:**

```bash
card() { openssl s_client -connect localhost:443 -servername n8n.localhost < /dev/null 2>/dev/null |
  openssl x509 -noout -serial -dates; }
card
```

**Then throw it away.** Only the one for `n8n.localhost`, not the authority:

```bash
docker compose exec -T caddy ls /data/caddy
docker compose exec -T caddy rm -r /data/caddy/certificates/local/n8n.localhost
docker compose restart caddy
sleep 3
card
```

Another serial number, and another time. The porter noticed that his card was missing and issued himself a new one.

**And the proof that nobody has to do anything:**

```bash
curl --cacert caddy-root.crt https://n8n.localhost/healthz
```

```text
{"status":"ok"}
```

You trust the *authority*, not the single card. That's why cards can live for twelve hours only. If one gets stolen, it's
worthless by tomorrow, and nobody had to be called.

It would be a different story if you deleted `/data/caddy/pki`. Then the porter would found a new authority at the next
start, and every browser in the house would grumble again. That's what the volume `lq-caddy-data` is there for.
