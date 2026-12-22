# Evidence: nine wrong passwords on payout-01

| | |
|---|---|
| **When (UTC)** | 2026-12-22, 12:43:49 to 12:44:29 |
| **Machine** | `payout-01` |
| **Account** | `maja` (exists) |
| **From** | `172.24.0.6`, a container on our own network `lq-soc` |
| **Alert** | Wazuh rule 5763, level 10, alert number `1797943467.51170` |
| **Successful login afterwards?** | No |

## What happened

Three visits by SSH, three wrong passwords each, within 40 seconds. The eighth failure raised rule 5763
("brute force"). The single failures are alerts of rule 5760.

## Verdict

- **True positive:** yes. Passwords really were guessed.
- **Harmful:** no. It was our own exercise in Lab 13, run by the SOC team.

## What we learned

The log writer had folded repeated lines into one ("message repeated 2 times"), so the first nine failures
raised no big alert. It now writes every line in full.
