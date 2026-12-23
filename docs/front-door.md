# Who comes in where?

People come in through the porter. Programs take the corridor behind the house. Everything else has no door at all.

    browser --https--> [ porter ] --http--> n8n          inside the network lq-soc
    (Maja, Tomas)      n8n.localhost         ^  |
                       ends the TLS          |  +--> TheHive, checker, MISP, mail
                                             |
    Wazuh's messenger --http-----------------+           never leaves the house

| Door | Who knocks | Address | Through the porter? |
|---|---|---|---|
| n8n, the pages and forms | people with a browser | `https://n8n.localhost` | yes |
| n8n, `/metrics` | the meter, from inside | `http://n8n:5678/metrics` | shut: 404 |
| n8n, the back door | our own tools on this computer | `http://localhost:5678` | no, `127.0.0.1` only |
| n8n, `/webhook/` | Wazuh's messenger, from inside | `http://n8n:5678` | no, it's in the house already |
| TheHive | people with a browser | `http://localhost:9000` | not yet |
| Cortex | people with a browser | `http://localhost:9001` | not yet |
| Uptime Kuma | you, and the wall screen in the office | `http://localhost:3001` | not yet |
| Prometheus | you, with a question | `http://localhost:9090` | no, `127.0.0.1` only |
| Mailpit | you, while practising | `http://localhost:8025` | no |
| WireMock | our own tests | `http://localhost:8089` | no |
| Wazuh dashboard | people with a browser | `https://localhost:8443` | no, it has a lock of its own |
| Wazuh API | our own tools | `https://localhost:55000` | no, it has a lock of its own |
| MISP | people with a browser | `https://localhost:8444` | no, it has a lock of its own |
| databases, lab blocklist, house rules, local AI | no person, ever | none | no door |

## The wall around it

Every address with `localhost` leads through the hatch (`tools/hatch.py`). It stands in two rooms: `lq-front`, with a
door to the street, and `lq-soc`, without one. All the others stand in closed rooms only. The rule for that is
`policies/egress.rego`, and the list of exceptions with their reasons is `policies/egress.json`.

What the wall doesn't do: Cortex holds the keys to Docker itself, so it could open a room of its own. And a person with
a browser can carry anything anywhere.

## What the porter doesn't do

- He doesn't know who you are. The login stays with n8n.
- Behind him, in the house, the services still talk to each other without a lock.
- As long as the back door on 5678 is there, he isn't the only way in.
