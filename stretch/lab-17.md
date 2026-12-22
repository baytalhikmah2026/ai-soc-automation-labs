# Lab 17 Stretch Challenge: solution

Goal: a decoder that catches the name of the slow service.

Add this at the end of `detections/wazuh/decoders/lq_decoders.xml`:

```xml
<!-- The health check writes: ... answered slowly -->
<decoder name="lq-health">
  <program_name>^healthcheck$</program_name>
</decoder>

<decoder name="lq-health-slow">
  <parent>lq-health</parent>
  <regex>^(\S+) answered slowly</regex>
  <order>service</order>
</decoder>
```

`service` is our own invention. For logins we took Wazuh's names, because its rules know them. For a slow service
there's no such name, so we may choose a clear one.

```bash
uv run tools/logtest.py data/samples/logtest-lines.txt
```

```text
...
ok      none  level  0  service=portal
0 wrong
```

The answer is still `none`: a decoder only reads. Whether something deserves an alert is the job of a rule.

The course goes on without this decoder: `git restore detections/wazuh/decoders/lq_decoders.xml`.
