# Lab 52 Stretch Challenge: solution

Goal: a list of all keys that still work, with their owners and whether they only read, without showing a single key.

```bash
bash tools/misp.sh GET auth_keys/index \
  | jq -r '.[] | select(.AuthKey.expiration == "0") | [.User.email, .AuthKey.comment, (if .AuthKey.read_only then "read only" else "read and write" end)] | @tsv' \
  | awk -F '\t' '{printf "%-28s %-10s %s\n", $1, $2, $3}'
```

```text
misp-admin@lindqvist.test               read and write
maja@lindqvist.test          Lab 52     read and write
tomas@lindqvist.test         Lab 52     read and write
reader@nordvik.test          Lab 52     read only
reader@aurora.test           Lab 52     read only
```

The caretaker's key has no comment: it comes from your `.env`.

MISP can't show you the keys themselves, not even as the admin. It only keeps a fingerprint of each key, so a lost key can't be looked up. You end it and make a new one:

```bash
bash tools/misp.sh POST auth_keys/revoke/ID '{}'
bash tools/misp-people.sh
```

The first line ends the key with the number `ID`. The second one notices that the key in `.env` no longer works, and makes a new one.
