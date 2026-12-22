# Lab 28 Stretch Challenge: solution

Goal: the delivery gives up after three tries.

In `What now?`:

```js
const MAX_ATTEMPTS = 3;
```

First the sum: between three tries there are two pauses, 2 and 4 seconds, each with up to one second of chance.
So after six to eight seconds it's over. Publish, and send a letter to the broken desk:

```bash
bash tools/desk.sh broken
knock three.csv 0205
sleep 12
bash tools/desk.sh count
```

```text
17:58:02	500	LQ-20261117-0205
17:58:04	500	LQ-20261117-0205
17:58:09	500	LQ-20261117-0205
```

In the table `lq_seen`, the row for `LQ-20261117-0205` has the status `dead`.

Set it back to 5 and publish: with five tries, the post room survives half a minute of silence. Then wake up
the desk with `bash tools/desk.sh awake`.
