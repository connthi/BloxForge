#!/usr/bin/env python3
"""
Inject share metadata into every page, and write sitemap.xml + robots.txt.

Before this, all 16 pages had zero og:, zero twitter: and zero canonical
tags — so posting the calculator anywhere rendered a naked URL. The tools
are meant to be free marketing; that only works if the links look like
something.

Idempotent: the block between the markers is replaced, not appended.

    python3 scripts/build-meta.py
"""

from __future__ import annotations

import datetime
import pathlib
import re
import sys
import xml.sax.saxutils as sax

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sitemap  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
START = "<!-- share:start -->"
END = "<!-- share:end -->"

BLOCK_RE = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)


def plain(s: str) -> str:
    """Entity-bearing display text -> plain text safe inside an attribute."""
    s = (s.replace("&#183;", "·").replace("&middot;", "·")
           .replace("&#8594;", "→").replace("&amp;", "&")
           .replace("&#8212;", "—").replace("&#8211;", "–"))
    return sax.escape(s, {'"': "&quot;"})


def block_for(page: dict) -> str:
    url = f"{sitemap.SITE_URL}/{page['path']}".replace("/index.html", "/")
    img = f"{sitemap.SITE_URL}/assets/og/{sitemap.slug(page['path'])}.png"
    title = plain(page["title"])
    desc = plain(page["desc"])
    return "\n".join([
        START,
        f'<link rel="canonical" href="{url}">',
        f'<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="{sitemap.SITE_NAME}">',
        f'<meta property="og:title" content="{title}">',
        f'<meta property="og:description" content="{desc}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{img}">',
        f'<meta property="og:image:width" content="1200">',
        f'<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{title}">',
        f'<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{title}">',
        f'<meta name="twitter:description" content="{desc}">',
        f'<meta name="twitter:image" content="{img}">',
        f'<meta name="theme-color" content="#1C1A17">',
        END,
    ])


def inject(html: str, block: str) -> str:
    if BLOCK_RE.search(html):
        return BLOCK_RE.sub(lambda _: block, html, count=1)
    # Place it right after the description, or failing that before </head>.
    m = re.search(r'<meta name="description"[^>]*>', html)
    if m:
        return html[: m.end()] + "\n" + block + html[m.end():]
    return html.replace("</head>", block + "\n</head>", 1)


def write_sitemap_xml() -> int:
    today = datetime.date.today().isoformat()
    rows = []
    for page in sitemap.PAGES:
        loc = f"{sitemap.SITE_URL}/{page['path']}".replace("/index.html", "/")
        # The log and the tools are the pages worth crawling most often.
        priority = "1.0" if page["path"] == "index.html" else (
            "0.9" if page["group"] == "Tools" else "0.7")
        rows.append(
            "  <url>\n"
            f"    <loc>{loc}</loc>\n"
            f"    <lastmod>{today}</lastmod>\n"
            f"    <priority>{priority}</priority>\n"
            "  </url>"
        )
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "\n".join(rows) + "\n</urlset>\n")
    (ROOT / "sitemap.xml").write_text(xml)
    return len(rows)


def write_robots() -> None:
    (ROOT / "robots.txt").write_text(
        "User-agent: *\n"
        "Allow: /\n\n"
        f"Sitemap: {sitemap.SITE_URL}/sitemap.xml\n"
    )


def main() -> int:
    changed = 0
    for page in sitemap.PAGES:
        p = ROOT / page["path"]
        if not p.exists():
            print(f"  MISSING {page['path']}")
            continue
        html = p.read_text()
        new = inject(html, block_for(page))
        if new != html:
            p.write_text(new)
            changed += 1

    n = write_sitemap_xml()
    write_robots()
    print(f"share metadata written to {changed} page(s)")
    print(f"sitemap.xml: {n} urls")
    print("robots.txt: written")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
