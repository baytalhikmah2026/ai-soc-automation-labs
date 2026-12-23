# Lab 86, Stretch: a certificate that rings before it expires

The porter's card is valid for twelve hours only, and he renews it by himself. Would you notice if he stopped?

**The monitor:** in Uptime Kuma, **Add New Monitor**, type **HTTP(s) - Keyword**:

| Field | Value |
|---|---|
| Friendly Name | `door to n8n` |
| URL | `http://n8n:5678/healthz` |
| Keyword | `"status":"ok"` |

Why the keyword? A page that says "Sorry, we're having problems" can come with a friendly `200`. The keyword looks at
what's written there, and not only at the number.

**And the card?** `https://n8n.localhost` means "myself" inside the Kuma container (Lab 84), so Kuma can't look at it
from there. Your computer can:

```bash
openssl s_client -connect localhost:443 -servername n8n.localhost < /dev/null 2>/dev/null |
  openssl x509 -noout -checkend 3600 && echo "good for at least another hour"
```

`-checkend 3600` asks: is it still valid in 3600 seconds? The exit code is `0` or `1`, so a program can use it, too.
Once an hour is enough. In `docs/monitors.md`, both of them get a row.
