# Lab 96, Stretch: Aurora comes, and goes

First the look at what's already hanging there. Everything that has been released to the group is visible to a new member
at once:

```bash
uv run python tools/shareable.py look 4
uv run python tools/shareable.py look 9
bash tools/misp-who-sees.sh 9          # aurora sees nothing
```

Then they join. In `cti/people.json`:

```json
    "members": ["Nordvik Pension", "Aurora Mutual Pension"]
```

```bash
bash tools/misp-group.sh | head -3
bash tools/misp-who-sees.sh 9          # aurora sees the title
```

And in spring, they leave. The list first, then the desk:

```bash
git restore cti/people.json
group=$(WHO=maja bash tools/misp.sh GET sharing_groups/index |
  jq -r '.response[].SharingGroup | select(.name == "Nordic pension CTI") | .id')
aurora=$(WHO=maja bash tools/misp.sh GET organisations/index/scope:all |
  jq -r '.[].Organisation | select(.name == "Aurora Mutual Pension") | .id')
WHO=maja bash tools/misp.sh POST "sharing_groups/removeOrg/$group/$aurora" '{}' | jq -r .message
bash tools/misp-who-sees.sh 9          # aurora sees nothing
```

```text
Organisation removed from the sharing group.
maja     sees: Fake member portal, linked in mails (synthetic)
nordvik  sees: Fake member portal, linked in mails (synthetic)
aurora   sees nothing
```

What Aurora has read in the meantime, they know. Taking somebody out only closes the door for tomorrow.
