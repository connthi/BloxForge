#!/usr/bin/env python3
"""
Rewrite the header on every page so all of them reach all of the others.

One sitemap, one generated header, applied to the build log, the twelve
chapters, Phase 0 and the tools. Relative paths are computed per page, so
this works from the repo root and from pages/ and tools/ alike.

Run it last — after convert-to-workbench.py or build-phase-zero.py, which
own the rest of those pages.

    python3 scripts/build-nav.py
"""

from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sitemap  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent

ALL_PAGES = [p["path"] for p in sitemap.PAGES]


rel = sitemap.rel


def build_header(page: str, surface: str) -> str:
    """surface: 'top' for the build log, 'dtop' for Workbench pages."""
    root = rel("index.html", page)

    cols = []
    for group, items in sitemap.by_group():
        links = []
        for entry in items:
            path, label = entry["path"], entry["label"]
            cur = ' aria-current="page"' if path == page else ""
            links.append(f'        <a href="{rel(path, page)}"{cur}>{label}</a>')
        cols.append(
            '      <div class="jump-col">\n'
            f'        <span class="jump-h">{group}</span>\n'
            + "\n".join(links) +
            "\n      </div>"
        )
    panel = "\n".join(cols)

    if surface == "top":
        # build log: brand + its own section links + the jump menu
        left = (
            f'  <a class="brand" href="{root}">Bloxforge</a>\n'
            '  <nav class="quick">\n'
            f'    <a href="{root}" aria-current="page">Log</a>\n'
            f'    <a href="{rel("pages/00-phase-zero.html", page)}">Phase 0</a>\n'
            f'    <a href="{rel("pages/01-strategy.html", page)}">Chapters</a>\n'
            f'    <a href="{rel("tools/robux-calculator.html", page)}">Tools</a>\n'
            "  </nav>\n"
        )
    else:
        left = (
            f'  <a class="brand" href="{root}">Bloxforge</a>\n'
            f'  <a class="back" href="{root}">&#8592; Build log</a>\n'
        )

    return (
        f'<header class="{surface}">\n'
        f"{left}"
        '  <a class="ghlink" href="https://github.com/connthi/BloxForge">GitHub</a>\n'
        '  <details class="jump">\n'
        '    <summary aria-label="Jump to any page">All pages</summary>\n'
        '    <div class="jump-panel">\n'
        f"{panel}\n"
        "    </div>\n"
        "  </details>\n"
        "</header>"
    )


HEADER_RE = re.compile(r'<header class="(top|dtop)".*?</header>', re.S)


def ensure_script(html: str, page: str) -> str:
    src = rel("assets/js/nav.js", page)
    if 'js/nav.js' in html:
        return html
    return html.replace("</body>", f'<script src="{src}"></script>\n</body>', 1)


def main() -> int:
    changed, skipped = [], []
    for page in ALL_PAGES:
        p = ROOT / page
        if not p.exists():
            skipped.append(page + " (missing)")
            continue
        html = p.read_text()
        m = HEADER_RE.search(html)
        if not m:
            skipped.append(page + " (no header)")
            continue
        new = html[: m.start()] + build_header(page, m.group(1)) + html[m.end():]
        new = ensure_script(new, page)
        if new != html:
            p.write_text(new)
            changed.append(page)

    print(f"headers rewritten: {len(changed)}")
    for c in changed:
        print("  " + c)
    if skipped:
        print("skipped:")
        for s in skipped:
            print("  " + s)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
