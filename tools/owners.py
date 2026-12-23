"""Who has to look at this change?

    uv run python tools/owners.py                 everything that's different from main
    uv run python tools/owners.py ai/model.md     only these files
"""

import subprocess
import sys
from pathlib import Path


def rules(text: str) -> list[tuple[str, list[str]]]:
    lines = [line.split("#")[0].split() for line in text.splitlines()]
    return [(parts[0], parts[1:]) for parts in lines if parts]


def fits(place: str, file: str) -> bool:
    return place in ("*", file) or (place.endswith("/") and file.startswith(place))


def owners(file: str, book: list[tuple[str, list[str]]]) -> list[str]:
    """The lowest line that fits decides, so the special cases stand below the general ones."""
    names: list[str] = []
    for place, people in book:
        if fits(place, file):
            names = people
    return names


def git(*words: str) -> list[str]:
    return subprocess.run(["git", *words], capture_output=True, text=True, check=True).stdout.splitlines()


def changed() -> list[str]:
    """What this branch has changed since it left main, saved or not, plus files Git doesn't know yet."""
    return sorted({*git("diff", "--name-only", "--merge-base", "main"), *git("ls-files", "-o", "--exclude-standard")})


def main() -> None:
    book = rules(Path("OWNERS").read_text(encoding="utf-8"))
    files = sys.argv[1:] or changed()
    for file in files:
        print(f"{', '.join(owners(file, book)):<14} {file}")
    if not files:
        print("Nothing is different from main.")


if __name__ == "__main__":
    main()
