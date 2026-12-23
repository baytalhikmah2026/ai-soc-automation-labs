# Stretch solution, Lab 72: a station for Bash files

One more entry below `secret-scan`, in the part `repo: local` of `.pre-commit-config.yaml`:

```yaml
      - id: bash-grammar
        name: no Bash file with a grammar mistake
        entry: bash -c 'for file; do bash -n "$file" || exit 1; done' --
        language: unsupported
        types: [shell]
```

`bash -n` reads a file without running it, and complains about its grammar. Try it out with a mistake:

```bash
echo "if true; then" >> tools/hive.sh
uv run pre-commit run bash-grammar --all-files
git restore tools/hive.sh
```

```text
no Bash file with a grammar mistake......................................Failed
- hook id: bash-grammar
- exit code: 1

tools/hive.sh: line 13: syntax error: unexpected end of file
```

**The trap:** `entry: bash -n` looks right and is always green. pre-commit hands over many files at once, but
`bash -n` only reads the first one. With the others, it does nothing and says nothing. That's why there's a loop. And
that's why you put a mistake into a file *on purpose* before you trust a new station.
