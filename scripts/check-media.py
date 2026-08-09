#!/usr/bin/env python3
"""
BLOXFORGE media check.

Two jobs:

  1. Re-verify every third-party video in assets/media.json against
     YouTube's oEmbed endpoint. Catches deleted, privated and
     embedding-disabled videos before a reader finds them, and refreshes
     title / channel / thumbnail so the attribution is never hand-typed.

  2. Scan the HTML for declared-but-uncaptured media slots and print the
     outstanding shoot list, split by who can actually capture each one.

Usage:
    python3 scripts/check-media.py            # report only
    python3 scripts/check-media.py --write    # also refresh media.json

Exit codes:  0 all live · 1 a video is dead or unembeddable · 2 bad manifest
"""

from __future__ import annotations

import json
import pathlib
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "assets" / "media.json"
OEMBED = "https://www.youtube.com/oembed"
TIMEOUT = 15

BOLD, DIM, RED, GRN, YEL, OFF = "\033[1m", "\033[2m", "\033[31m", "\033[32m", "\033[33m", "\033[0m"


def oembed(video_id: str) -> dict | None:
    """Return oEmbed metadata, or None if the video is gone/unembeddable."""
    url = f"{OEMBED}?" + urllib.parse.urlencode(
        {"url": f"https://www.youtube.com/watch?v={video_id}", "format": "json"}
    )
    try:
        with urllib.request.urlopen(url, timeout=TIMEOUT) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        # 401/403 = embedding disabled, 404 = deleted or private
        return None
    except Exception as e:  # network, timeout, malformed
        print(f"  {YEL}! network error on {video_id}: {e}{OFF}")
        return None


def check_videos(write: bool) -> int:
    try:
        data = json.loads(MANIFEST.read_text())
    except Exception as e:
        print(f"{RED}Cannot read {MANIFEST}: {e}{OFF}")
        return 2

    videos = data.get("videos", {})
    if not videos:
        print(f"{YEL}No videos in manifest.{OFF}")
        return 0

    print(f"\n{BOLD}Third-party video references{OFF}  {DIM}({len(videos)} in manifest){OFF}")
    print("-" * 78)

    dead, drift = [], []
    today = date.today().isoformat()

    for key, v in videos.items():
        meta = oembed(v["id"])
        if meta is None:
            dead.append(key)
            print(f"  {RED}DEAD{OFF}  {key:<18} {v['id']}  {DIM}{v.get('title','')[:36]}{OFF}")
            continue

        changed = []
        if meta["title"] != v.get("title"):
            changed.append("title")
        if meta["author_name"] != v.get("channel"):
            changed.append("channel")
        if meta["author_url"] != v.get("channel_url"):
            changed.append("channel_url")

        if changed:
            drift.append((key, changed))
            print(f"  {YEL}DRIFT{OFF} {key:<18} {v['id']}  changed: {', '.join(changed)}")
        else:
            print(f"  {GRN}live{OFF}  {key:<18} {v['id']}  {DIM}{meta['author_name']}{OFF}")

        if write:
            v["title"] = meta["title"]
            v["channel"] = meta["author_name"]
            v["channel_url"] = meta["author_url"]
            v["thumb"] = meta["thumbnail_url"]
            v["verified"] = today

    if write:
        data["_verified"] = today
        MANIFEST.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
        print(f"\n  {GRN}manifest refreshed{OFF} — verified {today}")

    if dead:
        print(f"\n  {RED}{len(dead)} reference(s) dead:{OFF} {', '.join(dead)}")
        print(f"  {DIM}Remove them or find a replacement before publishing.{OFF}")
    if drift and not write:
        print(f"\n  {YEL}{len(drift)} reference(s) drifted.{OFF} Re-run with --write to refresh.")

    return 1 if dead else 0


SLOT_RE = re.compile(r'<figure[^>]*class="[^"]*m--slot[^"]*"[^>]*>', re.I)
ATTR_RE = re.compile(r'data-(need|fmt|who)="([^"]*)"', re.I)


def check_slots() -> None:
    """Report media slots declared in HTML but not yet captured."""
    pages = sorted(ROOT.glob("*.html")) + sorted(ROOT.glob("pages/*.html"))
    rows: list[tuple[str, str, str, str]] = []

    for page in pages:
        html = page.read_text(errors="replace")
        for tag in SLOT_RE.findall(html):
            attrs = dict((k.lower(), v) for k, v in ATTR_RE.findall(tag))
            rows.append(
                (
                    page.relative_to(ROOT).as_posix(),
                    attrs.get("who", "connor"),
                    attrs.get("fmt", "asset"),
                    attrs.get("need", ""),
                )
            )

    print(f"\n{BOLD}Outstanding media slots{OFF}  {DIM}({len(rows)} declared, 0 captured){OFF}")
    print("-" * 78)

    if not rows:
        print(f"  {GRN}none — every declared slot has an asset{OFF}")
        return

    for who, label in (("connor", "Only Connor can capture these"), ("claude", "Claude can capture these")):
        mine = [r for r in rows if r[1] == who]
        if not mine:
            continue
        colour = YEL if who == "connor" else GRN
        print(f"\n  {colour}{label}{OFF}  {DIM}({len(mine)}){OFF}")
        for page, _, fmt, need in mine:
            print(f"    {DIM}{page:<24}{OFF} [{fmt}] {need[:62]}")


def main() -> int:
    write = "--write" in sys.argv
    code = check_videos(write)
    check_slots()
    print()
    return code


if __name__ == "__main__":
    sys.exit(main())
