# What may leave the house?

A discovery from a case can help others. This page says which ones may go to the noticeboard, and who decides.

## Five gates, in this order

| Gate | Question | If not |
|---|---|---|
| 1 Kind | Is it an address, a domain, a link, a sender or a file hash? | stays here. Accounts and machine names never leave |
| 2 Label | Is it amber or milder, for TLP and for PAP? | stays here |
| 3 Our own | Does it belong to somebody else, and not to us? | stays here (`cti/own-house.json`) |
| 4 A person | Has a person marked it as an IOC in the case? | stays here until somebody has looked at it |
| 5 News | Is it new to the board? | no second note: we report "seen again" |

## Who does what

| Step | Who | What for |
|---|---|---|
| Mark as IOC in the case | the analyst | "I've looked at it, and it belongs to the attack" |
| Propose | Tomas, with a reason and a confidence | the candidate, a note that only we can see |
| Release | Maja, never the person who proposed it | from then on it's used, and partners may see it |

## Never

- Names, numbers or accounts of members, in no field at all, not even in the reason.
- Our own addresses, domains and machines.
- Something that "looks odd". A rumour is a question for the case, not an indicator.
