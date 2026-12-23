# The platform on one page, for the review board

Meeting: 2026-12-23. Presented by Tomas Berg. The board: Elin Strand, Maja Eriksson, Jonas Lund.

## What it does

An alert about a payout server becomes a case with evidence in a few seconds. People decide, programs prepare.
Nothing is blocked without a second person, and nothing leaves the house without a label.

## The picture

```mermaid
flowchart LR
  people([Maja, Tomas, Priya]) --> hatch[hatch: the only way in]
  hatch --> soc
  subgraph soc["lq-soc: the desks"]
    wazuh --> n8n
    n8n --> checker
    n8n --> thehive
    n8n --> misp
    thehive --> cortex
  end
  subgraph rooms["The closed rooms behind them"]
    ai["lq-ai: the AI"]
    casedb["lq-case-db: the case files"]
    neurons["lq-neurons: referee and blocklist"]
    ctidb["lq-cti-db: the notes"]
  end
  checker --> ai
  thehive --> casedb
  cortex --> casedb
  cortex --> neurons
  misp --> ctidb
```

Each name that begins with `lq-` is a room. A program that breaks into one room isn't in the next one yet.

## What could go wrong

Six questions, asked at the whole house.

| Question | For example | What stops it today | How you can see that |
|---|---|---|---|
| Can somebody pretend to be somebody else? | a stolen session in n8n | accounts of their own, TLS at the front door | [rbac-matrix](rbac-matrix.md), [front-door](front-door.md) |
| Can somebody change something secretly? | one word in an old report | fingerprints, four eyes for rules | [index](../evidence/index.json), [detection-review](detection-review.md) |
| Can somebody say "It wasn't me"? | who approved the block? | the diary of the blocklist and the history of the case | [lab-blocklist](responders/lab-blocklist.md) |
| Can something leak out? | a member's number in a prompt or a bulletin | the black marker, sharing rules, a closed room | [boundary-policy](../ai/boundary-policy.md), [sharing](sharing.md), [data-flows](data-flows.md) |
| Can something stop working? | the case desk falls over at night | dead letters, detectors, restore drills | [monitors](monitors.md), [restore-drill](restore-drill.md) |
| Can somebody get more rights than they should? | a program that deletes cases | small keys, a referee that says no | [rbac-matrix](rbac-matrix.md), [rules](../policies/response.rego) |

## What we know isn't good

An honest list. Each line has somebody who looks after it, and a day on which we look again.

| Weak spot | Why we live with it for now | Who | Look again |
|---|---|---|---|
| Elasticsearch 8 gets no more repairs after 2027-01-15 | Cortex can't take version 9. See ADR-0005 | Tomas | 2027-01-11 |
| MISP 3.0.1 has a known hole on its web pages | we open no MISP links from mails or other pages. 3.0.2 comes first in the next patch round | Tomas | 2027-01-04 |
| Cortex may start containers, so it could put one into any room | its instruments need that. Only analysts may start one | Tomas | 2027-03-31 |
| Everybody uses the account `admin` at Wazuh | nobody has set up the others yet | Maja | 2027-01-29 |
| The checker has no login of its own | only our own containers reach it | Tomas | 2027-03-31 |
| Behind the front door, the desks talk without a lock | one computer, one closed network | Tomas | 2027-06-30 |
| The name of an approver is a tag | the history of the case shows who set it | Maja | 2027-03-31 |
| The smoke detectors stand in the house they watch | if the computer dies, nobody rings | Maja | 2027-03-31 |

## What we ask the board for

1. Yes to ADR-0005: how we get past the end of Elasticsearch 8.
2. Yes to the list above, with these names and dates.
3. A decision: do we make an impact assessment (GDPR Art. 35)? Jonas advises, the board decides.
