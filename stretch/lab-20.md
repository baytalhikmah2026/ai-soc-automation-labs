# Lab 20 Stretch Challenge: solution

Goal: a held payout run becomes an alert with level 10, and a finished run stays quiet.

The decoder, at the end of `detections/wazuh/decoders/lq_decoders.xml`:

```xml
<!-- The payout run writes: payout-run|day|clock|file|status|remark -->
<decoder name="lq-payout-run">
  <prematch>^payout-run\|</prematch>
</decoder>

<decoder name="lq-payout-run-fields">
  <parent>lq-payout-run</parent>
  <regex offset="after_parent">^(\d+-\d+-\d+)\|(\d+:\d+:\d+)\|(\S+.csv)\|(\w+)\|</regex>
  <order>day, clock, file, status</order>
</decoder>
```

`<prematch>` recognises the line by its beginning, because there's no program name. `offset="after_parent"` lets the
child go on reading right behind it.

The rules, in `detections/wazuh/lq_rules.xml`, above `</group>`:

```xml
  <!-- 100140-100149: the payout run -->
  <rule id="100140" level="0">
    <decoded_as>lq-payout-run</decoded_as>
    <description>Lindqvist: a line from the payout run</description>
  </rule>

  <rule id="100141" level="10">
    <if_sid>100140</if_sid>
    <status>^HELD$</status>
    <description>Lindqvist: payout run held: $(file)</description>
    <group>payout,</group>
  </rule>
```

`status` is one of the basic fields, like `user` in Lab 19, so it has a tag of its own. `<field name="status">` would
be refused with "Field 'status' is static".

Two cards for `data/samples/logtest-lines.txt`:

```text
# The payout run
none | payout-run|2026-11-17|03:30:04|batch-20261117.csv|DONE|checksum ok
100141 | payout-run|2026-11-18|03:30:05|batch-20261118.csv|HELD|checksum does not match
```

```bash
uv run tools/logtest.py data/samples/logtest-lines.txt | tail -n 3
```

```text
ok      none  level  0  status=DONE day=2026-11-17 clock=03:30:04 file=batch-20261117.csv
ok    100141  level 10  status=HELD day=2026-11-18 clock=03:30:05 file=batch-20261118.csv
0 wrong
```

**The same as with the portal:** first a decoder that names the parts, then a parent rule, then a child for the case
that matters. **Different:** how the line is recognised, and what separates the fields. **What carries over:** never
start with the rule. Ask first what the detective can read.

The course goes on without this: `git restore detections data/samples/logtest-lines.txt`.
