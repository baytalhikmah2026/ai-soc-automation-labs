# Lab 27 Stretch Challenge: solution

Goal: the same alert at 09:15, 10:15 and 11:15 counts as one.

Without a change, all three answers are 202: with 60 minutes, each hour is a window of its own. In
`Work out the key`, make the window longer:

```js
const WINDOW_MINUTES = 240;
```

Publish, and knock. If you've already tried it with 60 minutes, take another machine name, so that the book
doesn't know the alerts yet:

```text
{"status":"accepted","correlation_id":"LQ-20261117-0001"}  202
{"status":"duplicate","correlation_id":"LQ-20261117-0001"}  200
{"status":"duplicate","correlation_id":"LQ-20261117-0001"}  200
```

The windows of four hours start at 00:00, 04:00, 08:00 and 12:00 UTC. All three times lie between 08:00 and
12:00. An alert at 12:15 would be reported again.

The price of a long window: if something new happens that looks the same, you hear about it later. That's why
the course stays with 60 minutes. Set it back and publish.
