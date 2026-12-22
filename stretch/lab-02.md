# Lab 2 Stretch Challenge: solution

Goal: the toolkit check also looks after `tree`, which draws folders as a diagram.

1. Install it: `sudo apt install -y tree` (Ubuntu, WSL) or `brew install tree` (macOS).

2. Add one line to `tools/check-toolkit.sh`, under the `openssl` line:

```bash
check tree    1.8  tree --version
```

3. Run the check:

```bash
bash tools/check-toolkit.sh
```

```text
...
ok       openssl 3.0.13
ok       tree 2.1.1
...
Toolkit ready.
```

Why it works: `check` takes a name, a minimum and the command that prints the version. It keeps
the first number that looks like a version, so one helper serves every tool.
