# Lab 91, Stretch: two ways out of the knot

**The knot.** Elasticsearch 8 gets no more repairs after 15 January 2027. TheHive takes versions 7.11 to 9.5. Cortex takes
only 8. Both share one Elasticsearch, because that saves memory on a small computer.

**Way A: wait for a Cortex that takes 9.**
- First step: move to the last 8.19 version, and look at the release page of Cortex on the first of each month.
- Risk: from the end date on, a new security hole stays open.
- What makes that bearable: Elasticsearch stands on `lq-case-db`, a network without a way out and without a door to the
  outside. Only TheHive and Cortex can talk to it.
- Way back: none needed, because nothing changes.

**Way B: two of them.** Cortex keeps a small 8 for itself, TheHive moves to 9.
- First step: `bash tools/backup.sh thehive`. Then try the move in the practice house from Lab 89, never on the original.
- Price: about 1 GB more memory, one more container in the matrix, and an evening.
- Risk: the old version is still there, but only the evidence lab depends on it, and no longer the cases.
- Way back: only by the copy. Elasticsearch doesn't return to an older version once it has touched the data. TheHive can
  build its index again from Cassandra, so the cases themselves aren't in danger.

**We choose A** as long as no serious hole in version 8 is known, and for three months at the most.
**We change to B** on the day such a hole appears, or when the three months are over.

A decision without a date for looking again isn't a decision. It's forgetting, with a signature.
