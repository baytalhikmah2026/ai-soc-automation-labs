"""Invent security alerts for Lindqvist: one alert, or a whole night shift.

Usage: uv run tools/alertgen.py one
       uv run tools/alertgen.py night [--seed 101] [--out data/alert-day]
       uv run tools/alertgen.py night --surprise 2027 --out data/last-night     a night that nobody knows yet
"""

import argparse
import hashlib
import ipaddress
import json
import random
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path

# Part 1: the world. Everything in it is made up.
NIGHT_START = datetime(2026, 11, 17, 22, 0, tzinfo=UTC)
EXAMPLE_RANGES = ["192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24"]

ASSETS = {
    "payout-01": ("LQ-SRV-001", "192.0.2.10"),
    "portal-01": ("LQ-SRV-002", "192.0.2.20"),
    "files-01": ("LQ-SRV-003", "192.0.2.30"),
    "monitor-01": ("LQ-SRV-004", "192.0.2.40"),
    "laptop-07": ("LQ-LAP-007", "198.51.100.207"),
    "laptop-12": ("LQ-LAP-012", "198.51.100.212"),
}

# kind: (title, level, groups, ATT&CK technique and tactic, log line)
KINDS = {
    "payout-login-failed": (
        "Failed login on the payout server", 10, ["authentication_failed", "payout"],
        ("T1110.001", "credential-access"),
        "sshd[2101]: Failed password for {user} from {ip} port 40122 ssh2"),
    "payout-login-ok": (
        "Login on the payout server from an unknown address", 12, ["authentication_success", "payout"],
        ("T1078.003", "initial-access"),
        "sshd[2101]: Accepted password for {user} from {ip} port 40188 ssh2"),
    "admin-command": (
        "Command run with administrator rights", 8, ["sudo"],
        ("T1548.003", "privilege-escalation"),
        "sudo: {user} : TTY=pts/0 ; PWD=/home/{user} ; USER=root ; COMMAND={file}"),
    "payout-file-changed": (
        "Payout file changed outside the payout run", 15, ["syscheck", "payout"],
        ("T1565.001", "impact"),
        "filewatch[77]: {file} modified by {user}"),
    "planned-change": (
        "File changed by an update", 7, ["syscheck"], None,
        "filewatch[77]: {file} modified by {user}"),
    "member-login-failed": (
        "Failed login on the member portal", 5, ["authentication_failed", "portal"], None,
        "portal[812]: login failed user={user} src={ip}"),
    "laptop-notice": (
        "USB drive connected to a staff laptop", 3, ["usb"], None,
        "kernel: usb 1-2: new device connected, user {user}"),
    "service-health": (
        "Service answered slowly", 3, ["health"], None,
        "healthcheck[90]: {file} answered slowly"),
}


# Part 2: one alert.
def safe_ip(ip: str) -> str:
    """Stop unless the address is reserved for examples, so no real machine is ever named."""
    if not any(ipaddress.ip_address(ip) in ipaddress.ip_network(r) for r in EXAMPLE_RANGES):
        raise SystemExit(f"{ip} is not an example address. Use one from {', '.join(EXAMPLE_RANGES)}")
    return ip


def severity(level: int) -> str:
    if level >= 15:
        return "critical"
    if level >= 12:
        return "high"
    return "medium" if level >= 7 else "low"


def make(kind: str, when: datetime, asset: str, user: str, ip: str = "", file: str = "") -> dict:
    title, level, groups, technique, log = KINDS[kind]
    asset_id, asset_ip = ASSETS[asset]
    seen = [{"type": "user", "value": user, "role": "account"}]
    if ip:
        seen.insert(0, {"type": "ip", "value": safe_ip(ip), "role": "source"})
    if file:
        seen.append({"type": "filename", "value": file, "role": "related"})
    alert = {
        "schema_version": "1.0",
        "correlation_id": "",
        "alert_id": "",
        "source": "synthetic",
        "timestamp": when.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "title": title,
        "severity": severity(level),
        "rule": {"id": kind, "name": title, "level": level, "groups": groups},
        "asset": {"name": asset, "id": asset_id, "ip": safe_ip(asset_ip)},
        "observables": seen,
        "member_data": user.startswith("LPM-"),
        "synthetic": True,
        "raw": {"full_log": f"{when:%b %d %H:%M:%S} {asset} " + log.format(user=user, ip=ip, file=file)},
    }
    if technique:
        alert["mitre"] = [{"technique_id": technique[0], "tactic": technique[1]}]
    return alert


# Part 3: a whole night. Each function returns a list of alerts.
@dataclass(frozen=True)
class Plot:
    """What makes one night different from another."""
    begins: datetime = NIGHT_START
    break_in: timedelta = timedelta(hours=4, minutes=17)
    intruder: str = "203.0.113.45"
    account: str = "svc-payout"
    name: str = "alert-day-v1"


def surprise(number: int) -> Plot:
    """The number decides everything, so everybody gets the same night. But it doesn't tell you what's in it."""
    dice = random.Random(f"surprise {number}")
    return Plot(
        begins=NIGHT_START + timedelta(days=dice.randint(14, 34)),
        break_in=timedelta(minutes=dice.randint(30, 400)),
        intruder=f"203.0.113.{dice.randint(101, 250)}",
        account=dice.choice(["svc-archive", "svc-print", "svc-transfer"]),
        name="last-night",
    )


def noise(rng: random.Random, begins: datetime) -> dict[str, list]:
    def at(first_hour: float = 0, last_hour: float = 8) -> datetime:
        return begins + timedelta(seconds=rng.randint(int(first_hour * 3600), int(last_hour * 3600) - 1))

    def member() -> str:
        return f"LPM-{rng.randint(100000, 999999)}"

    return {
        # A forgotten old password in a nightly job: the same alert, every 12 minutes.
        "repeated": [make("payout-login-failed", begins + timedelta(minutes=12 * n, seconds=5),
                          "payout-01", "svc-report", "192.0.2.30") for n in range(40)],
        "member_logins": [make("member-login-failed", at(), "portal-01", member(),
                               f"198.51.100.{rng.randint(1, 199)}") for _ in range(190)],
        "laptops": [make("laptop-notice", at(), rng.choice(["laptop-07", "laptop-12"]),
                         rng.choice(["a.nyberg", "l.sand"])) for _ in range(60)],
        # The update window is from 01:00 to 02:00 UTC.
        "planned_changes": [make("planned-change", at(3, 4), rng.choice(["files-01", "portal-01"]),
                                 "svc-update", file=f"/etc/app/part-{n:02d}.conf") for n in range(50)],
        "health": [make("service-health", at(), "monitor-01", "svc-monitor",
                        file=rng.choice(["portal", "mail", "backup"])) for _ in range(26)],
        "admin_work": [make("admin-command", at(), rng.choice(["files-01", "portal-01"]), "a.nyberg",
                            file=rng.choice(["/usr/bin/systemctl", "/usr/bin/apt-get"])) for _ in range(16)],
        # These six are still healthy here. spoil() breaks them once they have their numbers.
        "damaged": [make("member-login-failed", at(n + 1, n + 2), "portal-01", member(), "198.51.100.77")
                    for n in range(6)],
    }


def break_in(plot: Plot) -> list[dict]:
    """Eight guesses, one success, two commands, one changed payout file."""
    start, intruder = plot.begins + plot.break_in, plot.intruder
    story = [("payout-login-failed", 20 * n, intruder, "") for n in range(8)]
    story += [
        ("payout-login-ok", 190, intruder, ""),
        ("admin-command", 400, "", "/usr/bin/id"),
        ("admin-command", 455, "", "/usr/bin/cat"),
        ("payout-file-changed", 720, "", f"/srv/payouts/batch-{start:%Y%m%d}.csv"),
    ]
    return [make(kind, start + timedelta(seconds=s), "payout-01", plot.account, ip, file)
            for kind, s, ip, file in story]


def spoil(alerts: list[dict]) -> None:
    """Break six alerts, each in a different way."""
    alerts[0]["severity"] = "urgent"
    alerts[1]["timestamp"] = "yesterday"
    del alerts[2]["asset"]
    alerts[3]["observables"][0]["value"] = "not-an-address"
    alerts[4]["member_name"] = "Karin Holm"
    alerts[5]["rule"]["level"] = 99


def night(seed: int, plot: Plot, out: Path) -> None:
    rng = random.Random(seed)
    groups = noise(rng, plot.begins) | {"break_in": break_in(plot)}
    alerts = [alert for group in groups.values() for alert in group]
    alerts.sort(key=lambda alert: alert["timestamp"])

    counter = {f"{plot.begins:%Y%m%d}": 1}  # number 1 of the first day belongs to a sample (data/samples/payout-test.json)
    for n, alert in enumerate(alerts, 1):
        day = alert["timestamp"][:10].replace("-", "")
        counter[day] = counter.get(day, 0) + 1
        alert["correlation_id"] = f"LQ-{day}-{counter[day]:04d}"
        alert["alert_id"] = f"night-{seed}-{n:04d}"
    spoil(groups["damaged"])

    text = "".join(json.dumps(alert) + "\n" for alert in alerts)
    manifest = {
        "seed": seed,
        "alerts": len(alerts),
        "sha256": hashlib.sha256(text.encode()).hexdigest(),
        "counts": {name: len(group) for name, group in groups.items()},
        "break_in": [alert["correlation_id"] for alert in groups["break_in"]],
        "damaged": [alert["alert_id"] for alert in groups["damaged"]],
    }
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{plot.name}.jsonl").write_text(text, encoding="utf-8", newline="\n")
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(alerts)} alerts written to {(out / plot.name).as_posix()}.jsonl")
    print(f"sha256 {manifest['sha256']}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("what", choices=["one", "night"])
    parser.add_argument("--seed", type=int, default=101)
    parser.add_argument("--intruder", default="203.0.113.45")
    parser.add_argument("--surprise", type=int, metavar="NUMBER", help="another day, hour, account and address")
    parser.add_argument("--out", type=Path, default=Path("data/alert-day"))
    args = parser.parse_args()
    if args.what == "one":
        alert = make("payout-login-failed", NIGHT_START, "payout-01", "svc-payout", args.intruder)
        alert |= {"correlation_id": "LQ-20261117-0001", "alert_id": "one-0001"}
        print(json.dumps(alert, indent=2))
    else:
        plot = surprise(args.surprise) if args.surprise else Plot(intruder=args.intruder)
        night(args.surprise or args.seed, plot, args.out)


if __name__ == "__main__":
    main()
