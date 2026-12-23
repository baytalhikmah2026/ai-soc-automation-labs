# Lab 60 Stretch Challenge: solution

Goal: a warning that only Aurora can read, with `tlp:amber+strict`. Nordvik must not see that it exists.

**1. The rule first.** Until now, `tlp:amber+strict` may only stay in our own house. In a group with a *single* partner it's fine, too. So the last line of `docs/cti-labels.md` gets a neighbour:

```text
5. `tlp:amber+strict` may go into a group, if this group has exactly one partner in it.
```

And the list for the tools follows it:

```bash
jq '.tlp["tlp:amber+strict"].distribution = ["0", "4"]' cti/labels.json > tmp.json && mv tmp.json cti/labels.json
```

**2. A group for two.** Us and Aurora, nobody else:

```bash
misp() { WHO=maja bash tools/misp.sh "$@"; }
GROUP="Lindqvist and Aurora"
misp POST sharing_groups/add "$(jq -nc --arg n "$GROUP" '{name: $n, releasability: "Only Aurora, nobody else", active: true}')" > /dev/null
group=$(misp GET sharing_groups/index | jq -r --arg n "$GROUP" '.response[].SharingGroup | select(.name == $n) | .id')
aurora=$(misp GET organisations/index/scope:all | jq -r '.[].Organisation | select(.name == "Aurora Mutual Pension") | .id')
misp POST "sharing_groups/addOrg/$group/$aurora" '{"extend": false}' > /dev/null
```

**3. The warning**, in `cti/events/aurora-warning.json`:

```json
{
  "uuid": "5ad1c0de-0060-4000-8000-000000000001",
  "info": "A fake page with Aurora's name is being prepared (synthetic)",
  "date": "2026-12-01",
  "threat_level_id": "2",
  "analysis": "1",
  "distribution": "0",
  "Attribute": [
    {
      "uuid": "5ad1c0de-0060-4000-8000-000000000011",
      "type": "domain",
      "category": "Network activity",
      "value": "aurora-members.test",
      "to_ids": true,
      "comment": "Found while we looked into our own fake page",
      "last_seen": "today"
    }
  ]
}
```

**4. Pin, label, release.** The release tool only knows one group so far. One small change, and it takes another one if you name it:

```bash
sed -i.bak 's/"$(jq -r .sharing_group.name cti\/people.json)"/"${GROUP:-$(jq -r .sharing_group.name cti\/people.json)}"/' tools/misp-release.sh && rm tools/misp-release.sh.bak

event=5ad1c0de-0060-4000-8000-000000000001
uv run python tools/misp-event.py cti/events/aurora-warning.json
bash tools/misp-label.sh $event tlp:amber+strict PAP:AMBER
bash tools/misp-label.sh 5ad1c0de-0060-4000-8000-000000000011 'estimative-language:confidence-in-analytic-judgment="high"'
GROUP="$GROUP" bash tools/misp-release.sh $event
```

**5. The proof**, with everybody's own key:

```bash
bash tools/misp-who-sees.sh $event
uv run python tools/bulletin.py aurora --out cti/bulletins/aurora.md
head -5 cti/bulletins/aurora.md
```

```text
maja     sees: A fake page with Aurora's name is being prepared (synthetic)
nordvik  sees nothing
aurora   sees: A fake page with Aurora's name is being prepared (synthetic)
written: cti/bulletins/aurora.md
**TLP:AMBER+STRICT** (only for colleagues in your own organisation who need it)

# Bulletin from the Lindqvist Pension Fund

For: Aurora · Date: 2026-12-23
```

**One test disagrees now**, and it's right to do so: `tests/test_labelcheck.py` still says that `tlp:amber+strict` may never go into a group. Take it out of the list above `test_secret_note_in_the_group`. Our checker doesn't count the partners in a group, so Maja has to look at that herself.

Just trying it out? `git restore cti/labels.json tools/misp-release.sh docs/cti-labels.md tests/test_labelcheck.py` takes everything back.

The bulletin tool didn't need a single change. It asks with Aurora's key, so it finds exactly what Aurora may see, and it takes the label from there.
