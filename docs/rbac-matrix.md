# Who has which key?

The list behind this page is `policies/people.json`. `uv run python tools/rights.py` compares it with the real desks.

| Who | TheHive | n8n | Cortex | MISP | Wazuh |
|---|---|---|---|---|---|
| Maja Eriksson, SOC lead | org-admin | member | analyze, orgadmin, read | Org Admin | - |
| Tomas Berg, Tier 2 | analyst | member | - | User | - |
| Priya Nair, Tier 1 | read-only | - | - | - | - |
| Elin Strand, CISO | read-only | - | - | - | - |
| our colleagues at Nordvik and Aurora | - | - | - | Read Only | - |
| n8n, TheHive and other machines | analyst | - | analyze, read | Read Only | no role of its own |
| whoever looks after the platform, and nobody for daily work | - | owner | - | admin | admin |

## Rules

1. One person, one account, at every desk. Nobody works with somebody else's login.
2. Everybody gets the smallest key that lets them do their work.
3. If somebody needs more, the list changes first (Elin or Maja looks at it), and the desk second.
4. Whoever leaves gets locked on the same day, at every desk. Nobody gets deleted: their name must stay readable.
5. We compare the list with the desks every three months, and after everybody who comes or goes.

## Gaps we know about

| Where | What isn't good yet | Why, and what we do until then |
|---|---|---|
| Wazuh | everybody looks through the account `admin` | people of their own are possible, but nobody has set them up yet |
| n8n | only two kinds of keys: owner and member | the free edition has no more. Members only see their own things, so the post room stays with the owner |
| TheHive | n8n could also delete cases | a profile of our own needs a paid plan. We guard its key, and look at what the account does |
| checker | no login at all | only our own containers reach it |
| Approval of an action | the name of the approver is a tag that anybody in the case can set | the history of the case shows who set it |
