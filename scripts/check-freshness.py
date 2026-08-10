#!/usr/bin/env python3
"""
Flag claims that have gone stale, and inventory the numbers Roblox can change.

The original diagnosis of this site was that it asserted authority instead of
demonstrating it. The fix was to date every claim. The problem with dating a
claim is that the date silently becomes a lie — and the person who wrote it
is by then busy building games and will never re-read the page.

So this checks for them. Run it on a schedule and it will tell you.

    python3 scripts/check-freshness.py              # default: 120 days
    python3 scripts/check-freshness.py --days 60
    python3 scripts/check-freshness.py --rates      # just the rate inventory

Exit codes:  0 fresh · 1 something is stale
"""

from __future__ import annotations

import datetime
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOLD, DIM, RED, GRN, YEL, OFF = "\033[1m", "\033[2m", "\033[31m", "\033[32m", "\033[33m", "\033[0m"

MONTHS = {m: i for i, m in enumerate(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}

# "Verified 9 Aug 2026", "Rates as of 9 Aug 2026.", "checked 10 Aug 2026"
CLAIM_RE = re.compile(
    r"(Verified|Sourced|checked|Rates as of|Market data checked|as of)\s+"
    r"(\d{1,2})\s+([A-Z][a-z]{2})\s+(\d{4})", re.I)

# Numbers Roblox controls. If any of these move, every occurrence is wrong.
RATES = {
    "0.0038": "DevEx rate, standard",
    "0.0054": "DevEx rate, verified 18+",
    "30,000": "DevEx cashout minimum",
    "26.6": "share of player spend reaching you",
}

PAGES = ([ROOT / "index.html"]
         + sorted(ROOT.glob("pages/*.html"))
         + sorted(ROOT.glob("tools/*.html")))


def find_claims() -> list[tuple[pathlib.Path, str, datetime.date]]:
    out = []
    for p in PAGES:
        # Strip tags first: the markers are often split by markup, e.g.
        # "<b>Sourced</b> 9 Aug 2026", which no adjacency regex will catch.
        text = re.sub(r"<[^>]+>", " ", p.read_text(errors="replace"))
        text = re.sub(r"\s+", " ", text)
        for m in CLAIM_RE.finditer(text):
            _, day, mon, year = m.groups()
            key = mon.capitalize()
            if key not in MONTHS:
                continue
            try:
                out.append((p, m.group(0).strip(), datetime.date(int(year), MONTHS[key], int(day))))
            except ValueError:
                continue
    return out


def check_claims(max_age: int) -> int:
    today = datetime.date.today()
    claims = find_claims()

    print(f"\n{BOLD}Dated claims{OFF}  {DIM}({len(claims)} found, stale after {max_age} days){OFF}")
    print("-" * 76)
    if not claims:
        print(f"  {YEL}none found — has the dating habit been dropped?{OFF}")
        return 0

    stale = 0
    for path, text, when in sorted(claims, key=lambda c: c[2]):
        age = (today - when).days
        rel = path.relative_to(ROOT).as_posix()
        if age > max_age:
            stale += 1
            print(f"  {RED}STALE{OFF}  {age:>4}d  {rel:<28} {text}")
        else:
            print(f"  {GRN}ok{OFF}     {age:>4}d  {rel:<28} {DIM}{text}{OFF}")

    if stale:
        print(f"\n  {RED}{stale} claim(s) past {max_age} days.{OFF}")
        print(f"  {DIM}Re-verify against the source, then update the date. If it is still{OFF}")
        print(f"  {DIM}true, saying so on a fresh date is the whole point.{OFF}")
    return 1 if stale else 0


def rate_inventory() -> None:
    print(f"\n{BOLD}Platform numbers{OFF}  {DIM}(Roblox controls these; verify before relying on them){OFF}")
    print("-" * 76)
    for value, what in RATES.items():
        hits = []
        for p in PAGES + sorted(ROOT.glob("assets/js/*.js")):
            for i, line in enumerate(p.read_text(errors="replace").splitlines(), 1):
                if value in line:
                    hits.append(f"{p.relative_to(ROOT).as_posix()}:{i}")
        print(f"  {value:<9} {what:<38} {len(hits)} place(s)")
        for h in hits[:4]:
            print(f"      {DIM}{h}{OFF}")
        if len(hits) > 4:
            print(f"      {DIM}... and {len(hits) - 4} more{OFF}")
    print(f"\n  {DIM}The calculator takes these as editable inputs, so a rate change there{OFF}")
    print(f"  {DIM}is a default, not a rewrite. Prose is the part that goes wrong.{OFF}")


def check_log(max_quiet: int = 21) -> int:
    """A build log that stops getting entries is the failure mode this whole
    site was rebuilt to avoid. Nobody notices silence, so this does."""
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import log_data

    print(f"\n{BOLD}Build log{OFF}  {DIM}({len(log_data.LOG)} entries, quiet after {max_quiet} days){OFF}")
    print("-" * 76)
    if not log_data.LOG:
        print(f"  {RED}no entries at all{OFF}")
        return 1

    newest = None
    for e in log_data.LOG:
        for m in CLAIM_RE.finditer("checked " + e["date"]):
            _, d, mon, y = m.groups()
            key = mon.capitalize()
            if key in MONTHS:
                when = datetime.date(int(y), MONTHS[key], int(d))
                newest = when if newest is None else max(newest, when)

    if newest is None:
        print(f"  {YEL}could not parse any entry dates{OFF}")
        return 0

    quiet = (datetime.date.today() - newest).days
    if quiet > max_quiet:
        print(f"  {RED}QUIET{OFF}  {quiet} days since the last entry ({newest})")
        print(f"  {DIM}Add one to scripts/log_data.py and run build-home.py.{OFF}")
        print(f"  {DIM}An entry that says 'this broke and I do not know why' still counts —{OFF}")
        print(f"  {DIM}a log with gaps is worth more than a log that stops.{OFF}")
        return 1

    print(f"  {GRN}ok{OFF}     {quiet} days since the last entry ({newest})")
    return 0


def main() -> int:
    days = 120
    if "--days" in sys.argv:
        days = int(sys.argv[sys.argv.index("--days") + 1])

    if "--rates" in sys.argv:
        rate_inventory()
        return 0

    code = check_claims(days)
    code |= check_log()
    rate_inventory()
    print()
    return code


if __name__ == "__main__":
    raise SystemExit(main())
