# Lab 97, Stretch: the same receipts, another rule

`docs/compliance-nis2.md`:

```markdown
# NIS2, Article 21(2): what we could reuse

For Lindqvist itself, DORA goes first (NIS2, Article 4). This table is for the sister company. Not legal advice.

| NIS2 Art. 21(2) | In our words | Same proof as |
|---|---|---|
| (b) | what do you do when something happens? | DORA Art. 17 |
| (c) | backups, and going on in a crisis | DORA Art. 12 |
| (d) | can you trust your suppliers? | DORA Art. 8, and the gap of Art. 28(3) |
| (f) | do you check whether your protection works? | DORA Art. 24 |
| (g) | does everybody know the basics, and is there training? | nothing yet |
| (h) | how do you use encryption? | [front-door](front-door.md), [ADR-0004](adr/0004-one-front-door-for-people.md) |
| (i) | who may get in where? | [rbac-matrix](rbac-matrix.md) |
```

The nice thing about it: good evidence doesn't belong to one rule. A restore with a stopwatch answers GDPR, DORA and NIS2
at the same time. Collect proofs, not paragraphs.
