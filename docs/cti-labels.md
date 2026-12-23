# The coloured corner: labels for threat intelligence

Two labels go on every event, before anybody outside may see it. The first says who may **know** it, the
second says what they may **do** with it. The list for the tools is `cti/labels.json`.

| TLP | May be passed on to | Reach in our MISP | In TheHive |
|---|---|---|---|
| `tlp:red` | nobody but the people it was given to | only us (0) | 4 |
| `tlp:amber+strict` | colleagues in the same organisation who need it | only us (0) | 3 |
| `tlp:amber` | the same, and customers who need it to protect themselves | only us (0) or the group (4) | 2 |
| `tlp:green` | the whole community, but not the public | only us (0) or the group (4) | 1 |
| `tlp:clear` | everybody | only us (0) or the group (4) | 0 |

| PAP | May be done with it | Example | In TheHive |
|---|---|---|---|
| `PAP:RED` | look into your own logs, quietly | search last week's logins | 3 |
| `PAP:AMBER` | also ask others about it, without the attacker noticing | look it up in a public database | 2 |
| `PAP:GREEN` | also act against it | block the address | 1 |
| `PAP:CLEAR` | anything the law allows | write about it | 0 |

## Rules

1. Exactly one TLP label and exactly one PAP label for each event.
2. A label doesn't lock anything. The reach (distribution) decides who sees the event, so both have to agree.
   `tools/labelcheck.py` compares them, and Maja runs it before she publishes.
3. In doubt, take the stricter colour. Going from amber to green is easy. The way back doesn't exist.
4. Somebody else's label is their decision. We never make it milder without asking them.
