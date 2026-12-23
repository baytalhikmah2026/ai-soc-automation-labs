# Who may do what in TheHive

(All desks on one page: `docs/rbac-matrix.md`.)

Everybody gets the smallest profile that lets them do their work. If somebody needs more, this table changes
first, and the account second.

| Who | Login | Profile | May | May not | Seat |
|---|---|---|---|---|---|
| Caretaker | `admin@thehive.local` | `admin` | organisations, accounts, custom fields, licence | see a single case | free |
| Maja Eriksson, SOC lead | `maja@lindqvist.test` | `org-admin` | everything in the SOC: cases, templates, accounts | look after the platform | 1 |
| Tomas Berg, Tier 2 | `tomas@lindqvist.test` | `analyst` | open, work on and close cases | accounts, templates | 2 |
| Priya Nair, Tier 1 | `priya@lindqvist.test` | `read-only` | read every case | change anything | free |
| Elin Strand, CISO | `elin@lindqvist.test` | `read-only` | read every case | change anything | free |
| n8n post room | `n8n@lindqvist.test` | `analyst`, type Service | open and update cases by API key | sign in on the website | free |

## Rules

1. One person, one account. Nobody works with somebody else's login, and nobody works as `admin`.
2. The trial and the free Community licence have few seats. A seat goes to whoever changes cases every day.
3. Programs get an account of the type Service. In the history of a case you can then see that a program did it.
4. When somebody leaves the team, their account is locked on the same day, never deleted: their name must stay
   readable in old cases.

## A gap we know about

`analyst` is more than n8n needs: it could also delete cases. A profile of our own would be tighter, but own
profiles need a paid plan. Until then we protect n8n's key well (Lab 36) and look at what the account does.

# Who may do what at the noticeboard (MISP)

The list for the script is `cti/people.json`. This table says why.

| Who | Organisation | Role | May | May not |
|---|---|---|---|---|
| `misp-admin@lindqvist.test` | Lindqvist | `admin` | settings, organisations, accounts | write notes: nobody works as admin |
| `maja@lindqvist.test` | Lindqvist | `Org Admin` | write, publish, look after the sharing group | change settings |
| `tomas@lindqvist.test` | Lindqvist | `User` | write notes | publish them |
| `reader@nordvik.test` | Nordvik Pension | `Read Only` | read what is shared with Nordvik | write |
| `reader@aurora.test` | Aurora Mutual Pension | `Read Only` | read what is shared with everybody | write |

1. Tomas writes, Maja publishes. A note by Maja herself needs a second person, too.
   MISP doesn't enforce that, but our release tool checks it (Lab 59).
2. Partners join the sharing group "Nordic pension CTI" when they have signed the sharing rules. Aurora hasn't yet.
3. No member may bring in further members (`extend` is off).
