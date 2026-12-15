"""Print a Markdown observability snapshot of the agents in the current Scion project.

The table lists, for each agent, its template, phase and activity, when it was created,
when it last reported activity, and its active time (from creation to last activity).
Active time is the cost proxy used in this lab when the Hub's token usage ledger
(`scion usage`) is disabled.

Usage (inside a Scion project):
    python3 scripts/team_report.py              # all agents
    python3 scripts/team_report.py lead- eng-   # only agents whose name starts with a prefix
    scion list --format json | python3 scripts/team_report.py --stdin
"""

from __future__ import annotations

import json
import subprocess
import sys
from datetime import datetime


def parse_ts(value: str | None) -> datetime | None:
    if not value or value.startswith("0001-"):
        return None
    value = value.replace("Z", "+00:00")
    if "." in value:  # trim nanoseconds to microseconds for fromisoformat
        head, tail = value.split(".", 1)
        frac, _, tz = tail.partition("+")
        value = f"{head}.{frac[:6]}+{tz}" if tz else f"{head}.{frac[:6]}"
    return datetime.fromisoformat(value)


def fmt_duration(seconds: float | None) -> str:
    if seconds is None:
        return "-"
    minutes, secs = divmod(int(seconds), 60)
    return f"{minutes}m{secs:02d}s"


def load_agents(use_stdin: bool) -> list[dict]:
    if use_stdin:
        raw = sys.stdin.read()
    else:
        raw = subprocess.run(
            ["scion", "list", "--format", "json"], capture_output=True, text=True, check=True
        ).stdout
    data = json.loads(raw[raw.index("[") :])
    return data if isinstance(data, list) else data.get("agents", [])


def build_rows(agents: list[dict], prefixes: list[str]) -> list[dict]:
    rows = []
    for a in agents:
        name = a.get("name", "?")
        if prefixes and not any(name.startswith(p) for p in prefixes):
            continue
        created = parse_ts(a.get("created"))
        last = parse_ts(a.get("lastActivityEvent")) or parse_ts(a.get("lastSeen"))
        active = (last - created).total_seconds() if created and last else None
        rows.append(
            {
                "name": name,
                "template": a.get("template", "-"),
                "phase": a.get("phase", "-"),
                "activity": a.get("activity", "-"),
                "created": created.strftime("%H:%M:%S") if created else "-",
                "last": last.strftime("%H:%M:%S") if last else "-",
                "active": active,
            }
        )
    return sorted(rows, key=lambda r: r["created"])


def render(rows: list[dict]) -> str:
    lines = [
        "| Agent | Template | Phase | Activity | Created (UTC) | Last activity | Active time |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append(
            f"| {r['name']} | {r['template']} | {r['phase']} | {r['activity']} | "
            f"{r['created']} | {r['last']} | {fmt_duration(r['active'])} |"
        )
    total = sum(r["active"] or 0 for r in rows)
    lines.append(f"\n{len(rows)} agent(s), total active agent-time: {fmt_duration(total)}")
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    use_stdin = "--stdin" in argv
    prefixes = [a for a in argv if not a.startswith("--")]
    print(render(build_rows(load_agents(use_stdin), prefixes)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
