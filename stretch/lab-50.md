# Lab 50 Stretch Challenge: solution

Goal: an instrument of your own for a link (`url`) that never opens the link.

`cortex/analyzers/LqLink/lq_link.py`:

```python
"""Reads a link like an address on an envelope. Never opens it."""
from urllib.parse import urlsplit

from cortexutils.analyzer import Analyzer


def look_at(url):
    parts = urlsplit(url)
    host = parts.hostname or ""
    real = ".".join(part.encode().decode("idna") for part in host.split("."))
    reasons = []
    if parts.username:
        reasons.append(f"Everything before the @ is decoration: the link really leads to {host}")
    if not real.isascii():
        reasons.append(f"There are hidden letters in the name: {real}")
    if not (host == "lindqvist.test" or host.endswith(".lindqvist.test")):
        reasons.append("That isn't one of our names")
    return {"leads_to": host, "reasons": reasons, "limits": ["The page itself hasn't been looked at"]}


class LqLink(Analyzer):
    def run(self):
        try:
            self.report(look_at(self.get_data()))
        except ValueError as problem:
            self.error(f"No answer: {problem}")

    def summary(self, raw):
        level, value = ("suspicious", "look closely") if raw["reasons"] else ("info", "ours")
        return {"taxonomies": [self.build_taxonomy(level, "Lindqvist", "Link", value)]}

    def artifacts(self, raw):
        return []


if __name__ == "__main__":
    LqLink().run()
```

The recipe and the label come from `LqReputation`, with a few words changed:

```bash
cd cortex/analyzers
cp LqReputation/requirements.txt LqLink/
sed 's/lq_lookup.py lq_judge.py lq_reputation.py/lq_link.py/; /COPY data/d; s/lq_reputation/lq_link/' LqReputation/Dockerfile > LqLink/Dockerfile
jq '.name = "LqLink" | .baseConfig = "LqLink" | .version = "1.0" | .dataTypeList = ["url"] | .dockerImage = "lq-link:1.0"
    | .description = "Where does this link really lead? Never opens it"' LqReputation/LqReputation.json > LqLink/LqLink.json
cd ../..
jq '.LqLink_1_0 = .LqReputation_1_1' cortex/enabled.json > tmp.json && mv tmp.json cortex/enabled.json
docker build -q -t lq-link:1.0 cortex/analyzers/LqLink
```

Three links to try it with:

```bash
for link in https://portal.lindqvist.test/login https://portal.lindqvist.test@203.0.113.45/login https://portal.xn--lndqvist-c2a.test/login; do
  bash tools/try-instrument.sh LqLink url "$link" | jq -c '[.labels[0], .report.leads_to, .report.reasons[0]]'
done
```

```text
["info Lindqvist:Link=ours","portal.lindqvist.test",null]
["suspicious Lindqvist:Link=look closely","203.0.113.45","Everything before the @ is decoration: the link really leads to 203.0.113.45"]
["suspicious Lindqvist:Link=look closely","portal.xn--lndqvist-c2a.test","There are hidden letters in the name: portal.líndqvist.test"]
```

The second link is the nasty one. At first sight, it begins with our own name. But everything before the `@` is a user
name, and the link leads to the attacker's address.

If you'd like to keep the instrument, `bash tools/cortex-shelf.sh` puts it on the shelf, and it deserves two lines in
`known-answers.tsv`. In the course, we go on without it: `git restore cortex` and `rm -r cortex/analyzers/LqLink`.
