# Lab 45 Stretch Challenge: solution

Goal: the instrument also recognises our own names, and isn't fooled by look-alikes.

**1. A new page in the book** (`data/addresses.json`, one more entry; mind the comma before it):

```json
{
  "name": "lindqvist.test",
  "kind": "own",
  "story": "Lindqvist's own name",
  "source": "IT team"
}
```

**2. The thinking part** (`lq_lookup.py`). `find` skips entries without a network, and names get a function of their own:

```python
def find(address, book):
    ip = ipaddress.ip_address(address)
    return [entry for entry in book["entries"]
            if "network" in entry and ip in ipaddress.ip_network(entry["network"])]


def find_name(name, book):
    return [entry for entry in book["entries"]
            if "name" in entry and (name == entry["name"] or name.endswith("." + entry["name"]))]
```

The dot in `"." + entry["name"]` is the most important character here. Without it, `evil-lindqvist.test` would be ours, too.

**3. The outer part** (`lq_reputation.py`): one more name in the import, and two lines in `run`:

```python
from lq_lookup import find, find_name, read_book
```

```python
            look = find_name if self.data_type == "domain" else find
            hits = look(self.get_data(), book)
```

**4. The label** (`LqReputation.json`): `"dataTypeList": ["ip", "domain"]`

Then build, and ask:

```bash
bash tools/cortex-shelf.sh
for name in portal.lindqvist.test evil-lindqvist.test xn--lndqvist-c2a.test; do
  echo "$name  $(bash tools/try-instrument.sh LqReputation domain $name | jq -r '.labels[0]')"
done
```

```text
portal.lindqvist.test  info Lindqvist:Known=own
evil-lindqvist.test  info Lindqvist:Known=unknown
xn--lndqvist-c2a.test  info Lindqvist:Known=unknown
```

To go on with the course, put everything back: `git restore cortex`, then `bash tools/cortex-shelf.sh`.
