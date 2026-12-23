# ADR-0004: One front door for people

- **Status:** accepted
- **Date:** 2026-12-23
- **Decided by:** Elin Strand, Maja Eriksson, and you

## Context

n8n speaks plain `http`. Whoever sits between the browser and n8n can read passwords, sessions and
alerts. Today that is only this computer. In the office it would be a network with 200 people.
n8n is also the place where people decide about AI drafts, so a stolen session is a stolen signature.

## Decision

People reach n8n through a reverse proxy, Caddy, at `https://n8n.localhost`. It ends the TLS connection
and passes the request on inside `lq-soc`. The certificate comes from our own authority. The meter
readings at `/metrics` are not served there. Port 5678 stays open for our own tools, on `127.0.0.1` only.

## Options we looked at

- n8n does TLS itself: no new service, but the next service would need its own certificate again.
- nginx: well known, but certificates have to be made and renewed by us.
- Caddy with a public certificate: no trust to give, but it needs a public name and a way to the internet.
- Caddy with its own authority: renews everything by itself, works offline, but each browser has to be
  told to trust it.

## Consequences

- Good: passwords and sessions travel locked, and certificates are renewed without anybody's help.
- Good: TheHive and Cortex can move behind the same door later with a few lines each.
- Bad: the private key of our authority is a new secret, and a powerful one.
- Bad: a second way in stays open, port 5678. We look at it again before the platform goes to a client.
