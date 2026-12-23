# Stretch solution, Lab 74: which detector has how many samples?

Save this as `tmp/sample_map.py`, and start it with `PYTHONPATH=tools uv run python tmp/sample_map.py`:

```python
"""Which rule has how many samples? One line for each of our rules."""

from collections import Counter
from pathlib import Path

import check_attack
from detect import read

files = [read(path.read_text(encoding="utf-8")) for path in Path("detections/tests").glob("*.txt")]
cases = [case for found, _ in files for case in found]
untested = {number for _, reasons in files for number in reasons}
rings = Counter(number for case in cases for number in {expected["rule"] for expected, _ in case.lines})
silent = Counter(number for case in cases for number in case.silent)

for path in sorted(Path("detections/wazuh").glob("*.xml")):
    for rule in check_attack.rules(path):
        number = rule.get("id")
        note = "no samples, on purpose" if number in untested else f"rings {rings[number]}, silent {silent[number]}"
        print(f"{number}  level {rule.get('level'):>2}  {note:<24} {rule.findtext('description')}")
```

```text
100200  level  0  rings 1, silent 1        Lindqvist: the web gate let somebody through
100201  level 10  rings 1, silent 1        Lindqvist: $(srcip) opened $(domain), which hangs on our noticeboard
100202  level 10  rings 1, silent 1        Lindqvist: $(srcip) opened a link that hangs on our noticeboard
100210  level 10  rings 1, silent 1        Lindqvist: login as $(dstuser) from $(srcip), which hangs on our noticeboard
100100  level 12  no samples, on purpose   Lindqvist: payout file changed: $(file)
100101  level  7  rings 5, silent 3        Lindqvist: failed login of service account $(dstuser) on the payout server
100110  level  3  rings 3, silent 1        Lindqvist: failed login on the member portal, account $(dstuser)
100120  level  3  rings 1, silent 1        Lindqvist: file changed by $(dstuser): $(file)
100121  level 12  rings 2, silent 2        Lindqvist: payout file changed by $(dstuser): $(file)
100122  level  0  rings 1, silent 2        Lindqvist: planned update
100130  level 10  rings 2, silent 2        Lindqvist: a service account guessed five times within five minutes from $(srcip)
100131  level 10  rings 1, silent 1        Lindqvist: five failed SSH logins within five minutes from $(srcip)
100132  level 10  rings 1, silent 1        Lindqvist: five failed portal logins within five minutes from $(srcip)
100133  level 12  rings 1, silent 1        Lindqvist: guessed passwords, and then a login from $(srcip) as $(dstuser)
```

A `1` isn't bad. But look at the rules with the highest level first: if one of them has a single sample that rings and a
single one that stays silent, that's where the next sample belongs.
