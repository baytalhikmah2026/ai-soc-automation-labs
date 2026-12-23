# Would we notice?

Ten small mistakes, and who catches each of them in our kitchen. We tried out eight of them ourselves. The first and the last are covered by a test.

| Somebody ... | Who notices? | When? |
|---|---|---|
| makes a new folder and tells nobody | `tests/test_house.py` | before the commit reaches `main` |
| commits a password | the hook with gitleaks | at the commit |
| pushes past the hook with `--no-verify` | `tools/secret-scan.sh history` | at the next scan |
| loosens a contract by one line | `tests/test_contracts.py` | `make check` |
| **switches off a rule that others build on** | **`make detect`** | **before the merge, and nobody else** |
| reviews their own change | `tests/test_reviews.py` | `make check` |
| presses one key in n8n | `make workflows` | at the next comparison |
| takes a shortcut past the approval | `tools/playbook.py` | `make check` |
| opens a door that isn't on the menu | `tests/test_openapi.py` | `make check` |
| cooks with a new package and an old label | `tests/test_parts.py` | `make check` |

## The proof: rule 100101 at level 0

| | With the quiet rule | With our rule |
|---|---|---|
| hooks and tests | green | green |
| stories (`make detect`) | 6 of 25 wrong | 25 of 25 right |
| break-in lines seen, at real speed | 1 of 12 | 9 of 12 |
| "five guesses" (100130) and "then somebody got in" (100133) | silent | level 10 and level 12 |

The one line in the first column came from the watchlist, because a partner had told us about this address.

## What still slips through

- `make detect` needs Wazuh. If it's asleep, a change can be merged without having been tried. The author has to say so.
- Hooks live on each computer. Whoever hasn't installed them has none.
- The stories know what we thought of. A new trick needs a new story.
