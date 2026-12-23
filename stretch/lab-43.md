# Lab 43 Stretch Challenge: solution

Goal: catch the instrument giving a wrong answer, and find out why.

```bash
cd ~/lindqvist-soc
SHELF=cortex/analyzers/FireHOLBlocklists
printf '# Addresses from a friendly company\n203.0.113.45\n' > $SHELF/lists/lq-friends.ipset
docker build -q -t lq-fireholblocklists:1.0 $SHELF
bash tools/try-instrument.sh FireHOLBlocklists ip 203.0.113.4 | jq -c '{labels, lists: [.report.hits[].list]}'
```

```json
{"labels":["suspicious Firehol:Blocklists=1 hit"],"lists":["lq-friends"]}
```

`203.0.113.4` isn't on any list. But in an `.ipset` file, this instrument compares *text*: is `203.0.113.4` somewhere
inside `203.0.113.45`? Yes, it is, at the beginning. As an address, that's nonsense.

In a `.netset` file it does real address maths. So the same line goes into the other kind of file, with `/32` at the end:

```bash
printf '# Addresses from a friendly company\n203.0.113.45/32\n' > $SHELF/lists/lq-friends.netset
rm $SHELF/lists/lq-friends.ipset
docker build -q -t lq-fireholblocklists:1.0 $SHELF
bash tools/try-instrument.sh FireHOLBlocklists ip 203.0.113.4 | jq -c '{labels, lists: [.report.hits[].list]}'
```

```json
{"labels":["safe Firehol:Blocklists=0 hit"],"lists":[]}
```

Clean up, so that the next lab starts from the shelf as it was:

```bash
rm $SHELF/lists/lq-friends.netset
bash tools/cortex-shelf.sh
```
