# Stretch solution, Lab 79: labels for the job images, too

One new line in `tools/parts.sh`, right below `IMAGES=(…)`:

```bash
[ $# -eq 0 ] || IMAGES=("$@")
```

If you write names behind the command, they take the place of the two in the list:

```bash
bash tools/parts.sh lq-reputation:1.1 lq-blocklist:1.0
bash tools/parts.sh lq-echo:1.0 lq-validateobservable:1.0 lq-fireholblocklists:1.0
```

```text
project: 49 ingredients
lq-reputation: 92 ingredients
lq-blocklist: 92 ingredients
```

Two or three at a time is a good number. Your computer unpacks each image completely, and it does that for all of them at once.

Now you can ask the whole house a question:

```bash
grep -H "  openssl  " reports/parts/*.txt
```
