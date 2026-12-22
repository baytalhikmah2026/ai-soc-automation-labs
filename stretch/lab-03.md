# Lab 3 Stretch Challenge: solution

Goal: the toolkit check also watches the free disk space in your home folder.

Add two lines to the Docker part of `tools/check-toolkit.sh`, under the memory map limit:

```bash
free=$(df -Pk ~ | awk 'NR==2 {print int($4 / 1024 / 1024)}')
at_least "free disk" 30 "$free" GB
```

Run it:

```bash
bash tools/check-toolkit.sh
```

```text
...
ok       memory map limit 1048576
ok       free disk 64 GB

Toolkit ready.
```

Why it works: `df -Pk` prints one line per disk with the sizes in kilobytes. The fourth column of
the second line is the free space, and dividing twice by 1024 turns kilobytes into gigabytes.
On Windows, the number is the space inside the Linux disk, which can be larger than what drive C:
really has left, so look at Windows Explorer too.
