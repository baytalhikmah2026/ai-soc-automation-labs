# What we run

Looked at on 2026-12-23. The list behind this page is `docs/version-matrix.json`.

| Part | Version | Newest | Looked after until | Licence | To do |
|---|---|---|---|---|---|
| Wazuh | 4.14.11 | 4.14.12, 5.0.0 | no date | GPL-2.0, Apache-2.0 | 4.14.12 in the next patch round. 5.0 is a move, not a patch |
| Wazuh certificate helper | 0.0.5 | 0.0.5 | no date | GPL-2.0 | - |
| n8n | 3.6.8 | 3.7.5 | no date | Sustainable Use License 1.0 | 3.7 in the next patch round |
| TheHive | 6.0.0-3 | 6.0.0-3 | 2027-04-20 | proprietary (StrangeBee) | - |
| Cortex | 4.2.0 | 4.2.0-2 | no date | AGPL-3.0 | - |
| Cassandra | 4.1.12 | 4.1.12, 5.0.9 | no date | Apache-2.0 | - |
| Elasticsearch | 8.19.26 | 8.19.27, 9.6.0 | 2027-01-15 | Elastic License 2.0 | THE KNOT: version 8 ends, and Cortex can't take 9. Decision for the review board |
| MISP | v3.0.1 | 3.0.2 | no date | AGPL-3.0 | 3.0.2 FIRST: it closes a security hole on MISP's web pages. Until then: open no MISP links from mails or other pages |
| MISP modules | v3.1.9 | 3.1.9 | no date | AGPL-3.0 | - |
| MariaDB | 10.11.20 | 10.11.20 | 2028-02-16 | GPL-2.0 | - |
| Valkey | 7.2.17 | 9.2.2 | 2029-04-16 | BSD-3-Clause | - |
| Ollama | 0.40.25 | 0.40.25 | no date | MIT; the model: Apache-2.0 | - |
| OPA | 1.23.3 | 1.23.3 | no date | Apache-2.0 | - |
| Caddy | 2.11.9-alpine | 2.11.9 | no date | Apache-2.0 | - |
| Uptime Kuma | 2.5.13-slim | 2.5.13 | no date | MIT | - |
| Prometheus | v3.13.7 | 3.17.0 | 2027-07-31 | Apache-2.0 | - |
| Mailpit | v1.35.1 | 1.35.1 | no date | MIT | - |
| WireMock | 3.13.3 | 3.13.3 | no date | Apache-2.0 | - |
| Python | 3.14.11-slim | 3.14.11 | 2030-10-31 | PSF-2.0 | - |
| Ubuntu | 24.04 | 26.04 | 2029-05-31 | many, listed in reports/parts/ | - |
| Our checker | 1.0 | 1.0 | no date | ours | - |

## Licences to read twice

- **n8n:** Not open source. For our own house: fine. Selling n8n as a service: not allowed.
- **TheHive:** In the course: 14-day trial, then the free Community licence for learning. A real Lindqvist needs a paid edition.
- **Elasticsearch:** Not open source in this image. Running it for ourselves: fine. Offering it to others as a service: not allowed.

## What has to fit together

- Cortex takes Elasticsearch 8.0 to 8.99.
- TheHive takes Elasticsearch 7.11 to 9.5.
- TheHive takes Cassandra 4.0 to 4.1.
- TheHive takes Cortex 3.1 to 4.99.
