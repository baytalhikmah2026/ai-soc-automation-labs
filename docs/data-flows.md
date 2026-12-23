# Where our data goes

Looked at on 2026-12-23. The list behind this page is `docs/data-flows.json`. It shows the ways our data takes. Most health checks, and doors only for looking in, aren't on it.

```mermaid
flowchart LR
  makers([makers])
  partners([partners])
  endpoint --> wazuh.manager
  wazuh.manager --> wazuh.indexer
  wazuh.dashboard --> wazuh.indexer
  wazuh.manager --> n8n
  you --> hatch
  hatch --> caddy
  hatch --> thehive
  hatch --> misp-nginx
  hatch --> wazuh.dashboard
  caddy --> n8n
  n8n --> n8n-runners
  n8n --> checker
  checker --> ollama
  n8n --> thehive
  thehive --> cassandra
  thehive --> elasticsearch
  thehive --> cortex
  cortex --> elasticsearch
  cortex --> blocklist
  blocklist --> opa
  n8n --> misp-nginx
  misp-nginx --> misp-core
  misp-core --> misp-db
  misp-core --> misp-cache
  misp-core --> misp-modules
  n8n --> mailpit
  n8n --> wiremock
  kuma --> caddy
  prometheus --> n8n
  misp-nginx ==> partners
  makers ==> you
```

| From | To | What | About whom | Why |
|---|---|---|---|---|
| endpoint | wazuh.manager | log lines | staff, members | to notice an attack |
| wazuh.manager | wazuh.indexer | alerts | staff, members | to search in them |
| wazuh.dashboard | wazuh.indexer | questions about alerts | staff, members | people look here |
| wazuh.manager | n8n | alerts | staff, members | somebody has to carry them on |
| you | hatch | everything that people click and send | staff, members | the only opening in the outer wall |
| hatch | caddy | practice alerts, and clicks in n8n | staff | the front door |
| hatch | thehive | what people write in cases | staff, members | people decide there |
| hatch | misp-nginx | findings | staff | the noticeboard |
| hatch | wazuh.dashboard | searches | staff, members | the detective's desk |
| caddy | n8n | the same, unpacked | staff | the front door |
| n8n | n8n-runners | the alert that is being worked on | staff, members | code runs next door |
| n8n | checker | alerts | staff, members | check the form, take names out |
| checker | ollama | alerts without names | nobody | a draft for the notes |
| n8n | thehive | cases | staff, members | people decide here |
| thehive | cassandra | cases | staff, members | the archive |
| thehive | elasticsearch | the card index of the cases | staff, members | to find them again |
| thehive | cortex | single addresses, names and fingerprints | staff | to have them examined |
| cortex | elasticsearch | reports of the laboratory | staff | to read them later |
| cortex | blocklist | one address, and who said yes | staff | the lab blocklist |
| blocklist | opa | the question: may I? | staff | the house rules |
| n8n | misp-nginx | single addresses | nobody | do we know this one? |
| misp-nginx | misp-core | everything for MISP | staff | its front door |
| misp-core | misp-db | findings and accounts | staff | its archive |
| misp-core | misp-cache | who is signed in | staff | its short memory |
| misp-core | misp-modules | single findings | nobody | its helpers |
| n8n | mailpit | letters to the shift | staff | practice mail, it never leaves |
| n8n | wiremock | practice cases | staff | a stand-in for the case desk |
| kuma | caddy | are you there? | nobody | smoke detector |
| prometheus | n8n | numbers | nobody | the meter |
| misp-nginx | partners | findings that were released | nobody | sharing helps everybody |
| makers | you | images, packages, the AI model | nobody | setting up and updating |

## Ways that lead outside

- **misp-nginx to partners:** findings that were released. Decided by: maja.
- **makers to you:** images, packages, the AI model. Decided by: tomas.
