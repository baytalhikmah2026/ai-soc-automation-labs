"""The front desk: check alerts against the contract before any automation sees them.

Usage: uv run tools/validate.py FILE [--rejects FILE]
FILE is one alert (.json) or one alert per line (.jsonl). Exit code 0 means every alert fits.
"""

import argparse
import json
from pathlib import Path

from jsonschema import Draft202012Validator

SCHEMA = json.loads(Path("schemas/alert.schema.json").read_text(encoding="utf-8"))
CHECKER = Draft202012Validator.FORMAT_CHECKER
if "date-time" not in CHECKER.checkers:
    raise SystemExit("The time check is missing. Run: uv add 'jsonschema[format-nongpl]==4.26.0'")
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=CHECKER)


def problems(alert: dict) -> list[str]:
    """Return every reason why this alert does not fit. An empty list means it fits."""
    found = sorted(VALIDATOR.iter_errors(alert), key=lambda error: error.json_path)
    return [f"{error.json_path} {error.message}" for error in found]


def read_alerts(path: Path) -> list[tuple[str, dict | None, list[str]]]:
    """Return (label, alert, problems) for every alert in the file."""
    text = path.read_text(encoding="utf-8")
    chunks = text.splitlines() if path.suffix == ".jsonl" else [text]
    results = []
    for n, chunk in enumerate(chunks, 1):
        try:
            alert = json.loads(chunk)
        except json.JSONDecodeError as error:
            results.append((f"line {n}", None, [f"not readable as JSON: {error}"]))
            continue
        label = alert.get("alert_id", f"line {n}") if isinstance(alert, dict) else f"line {n}"
        results.append((label, alert, problems(alert)))
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", type=Path)
    parser.add_argument("--rejects", type=Path, help="write the rejected alerts and their reasons here")
    args = parser.parse_args()

    results = read_alerts(args.file)
    rejected = [(label, alert, why) for label, alert, why in results if why]
    for label, _, why in rejected:
        print(f"REJECTED {label}")
        for reason in why:
            print(f"  {reason}")
    print(f"{len(results) - len(rejected)} valid, {len(rejected)} rejected")

    if args.rejects:
        args.rejects.parent.mkdir(parents=True, exist_ok=True)
        with args.rejects.open("w", encoding="utf-8", newline="\n") as out:
            for label, alert, why in rejected:
                out.write(json.dumps({"label": label, "why": why, "alert": alert}) + "\n")
    return 1 if rejected else 0


if __name__ == "__main__":
    raise SystemExit(main())
