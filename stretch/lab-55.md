# Lab 55 Stretch Challenge: solution

Goal: which techniques from the note would our own rules notice?

```bash
jq -r '.techniques[].id' cti/context/payoutphish.json | sort -u > /tmp/note.txt
grep -hoE '<id>T[0-9.]+' detections/wazuh/*.xml | cut -c5- | sort -u > /tmp/rules.txt
echo "covered:"; comm -12 /tmp/note.txt /tmp/rules.txt
echo "not covered:"; comm -23 /tmp/note.txt /tmp/rules.txt
```

```text
covered:
T1078
T1110.001
not covered:
T1566.002
```

`comm` compares two sorted lists. `-12` leaves only what's in both, and `-23` only what's in the first one.

The gap is honest: nobody in our SOC looks at e-mails or at the links people open. The watchlist in Lab 59 closes a part of it, because then we'll at least notice when somebody visits the fake page.

"Covered" is a careful word, too. It means that there's a rule for this technique. It doesn't mean that the rule catches every way of doing it.
