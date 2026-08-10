#!/usr/bin/env python3
"""
Generate index.html from scripts/log_data.py.

Everything mechanical is computed so it cannot go stale:

  · the week number, from START_DATE
  · Phase 0 progress, read out of the generated checklist page
  · the chapter list, from the shared sitemap

Add an entry to LOG in log_data.py and re-run:

    python3 scripts/build-home.py
"""

from __future__ import annotations

import datetime
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import log_data  # noqa: E402
import sitemap  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "index.html"

TAGCLASS = {"ok": "tag--ok", "fail": "tag--fail", "open": "tag--open"}


def week_number() -> int:
    return max(0, (datetime.date.today() - log_data.START_DATE).days // 7)


def phase_zero_progress() -> tuple[int, int]:
    """Read the checklist rather than duplicating its count here."""
    p = ROOT / "pages" / "00-phase-zero.html"
    if not p.exists():
        return (0, 0)
    html = p.read_text()
    total = len(re.findall(r'type="checkbox"', html))
    done = len(re.findall(r'data-default="1"', html))
    return (done, total)


def render_entry(e: dict) -> str:
    day, mon = e["date"].split(" ")[0], " ".join(e["date"].split(" ")[1:])
    tags = "".join(
        f'<span class="tag {TAGCLASS.get(e["status"], "")}">{t}</span>' if i == 0
        else f'<span class="tag">{t}</span>'
        for i, t in enumerate(e["tags"])
    )
    body = "".join(f"        <p>{p}</p>\n" for p in e["body"])

    cast = ""
    if e.get("cast"):
        c = e["cast"]
        lines = "\n".join(t for t, _ in c["lines"])
        cast = (
            '        <figure class="m m--cast">\n'
            '          <div class="m-inner">\n'
            f'            <div class="bar">{c["bar"]}</div>\n'
            f"<pre>{lines}\n</pre>\n"
            "          </div>\n"
            f'          <figcaption><span class="n">{c["caption"][0]}</span> {c["caption"][1]}</figcaption>\n'
            "        </figure>\n"
        )

    proof = ""
    if e.get("proof"):
        items = []
        for href, label in e["proof"]:
            if href == "missing":
                items.append(f'<span class="missing">{label}</span>')
            elif href == "done":
                items.append(f"<span>{label}</span>")
            else:
                items.append(f'<a href="{href}">{label}</a>')
        proof = '        <div class="proof">' + "".join(items) + "</div>\n"

    return (
        f'    <article class="entry" id="e-{e["id"]}">\n'
        f'      <div class="when">{day} {mon.split(" ")[0]}<br>{mon.split(" ")[-1]}</div>\n'
        "      <div class=\"body\">\n"
        f'        <div class="tags">{tags}</div>\n'
        f'        <h3><a href="#e-{e["id"]}">{e["title"]}</a></h3>\n'
        f"{body}{cast}{proof}"
        "      </div>\n"
        "    </article>\n"
    )


def main() -> None:
    week = week_number()
    done, total = phase_zero_progress()

    status = "\n".join(
        f'    <div>\n'
        f'      <span class="k lbl">{k}</span>\n'
        f'      <span class="v {cls}">{v}</span>\n'
        f'      <span class="note">{note}</span>\n'
        f"    </div>"
        for k, v, cls, note in log_data.STATUS
    )

    entries = "\n".join(render_entry(e) for e in log_data.LOG)

    def chapter_row(p: dict) -> str:
        label = p["label"]
        # Labels look like "07 &#183; Money", but Phase 0 has no separator —
        # splitting unconditionally printed its name twice.
        if "&#183;" in label:
            num, _, title = label.partition("&#183;")
            num, title = num.strip(), title.strip()
        else:
            num, title = "&mdash;", label.strip()
        # First sentence, but "CLAUDE.md" must not count as a sentence end.
        blurb = p["desc"].split(". ")[0].rstrip(".")
        if len(blurb) > 72:
            blurb = blurb[:69].rsplit(" ", 1)[0] + "&hellip;"
        return (f'    <a href="{p["path"]}"><span class="no">{num}</span>'
                f'<span class="t">{title}<span>{blurb}.</span></span></a>')

    chapters = "\n".join(
        chapter_row(p) for p in sitemap.PAGES if p["path"].startswith("pages/")
    )

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>BLOXFORGE &#8212; building a Roblox studio in public</title>
<meta name="description" content="A year-long build log: shipping Roblox games with Claude, and packaging every system built along the way into products sold to other developers. Filmed from day zero, including the parts that break.">
<link rel="stylesheet" href="assets/css/core.css">
<link rel="stylesheet" href="assets/css/log.css">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='18' fill='%231C1A17'/><path d='M30 72V28h40M30 50h30' stroke='%23E0A458' stroke-width='11' fill='none'/></svg>">
</head>
<body data-assets="assets/">

<a class="skip" href="#main">Skip to content</a>

<header class="top"></header>

<main id="main" class="wrap">

  <section class="hero">
    <div>
      <span class="eyebrow lbl">Week {week:02d} &#183; started {log_data.START_DATE.strftime('%-d %B %Y')}</span>
      <h1>Building a Roblox studio in public.</h1>
      <p class="dek">
        One year. Ship small games with Claude, let retention pick the winner, and sell every
        system built along the way to the developers who quit in week one because the
        infrastructure beat them.
      </p>
      <p class="dek" style="margin-top:16px">
        Filmed from day zero &mdash; including the weeks where nothing works.
      </p>
      <a class="cta" href="#log">Read the log</a>
    </div>

    <figure class="m m--slot"
            data-fmt="video &#183; 4 min"
            data-who="connor"
            data-need="Devlog 01 &#8212; screen capture of the first part appearing in Studio via the MCP bridge, plus a face-to-camera intro. This is the single highest-value asset on the site.">
      <figcaption><span class="n">Hero</span> The film that makes this a build log rather than a blog.</figcaption>
    </figure>
  </section>

  <section class="status" aria-label="Current status">
{status}
  </section>

  <div class="shead">
    <h2 id="log">The log</h2>
    <span class="lbl">Newest first &#183; every entry carries its evidence</span>
  </div>

  <div class="log">

{entries}
  </div>

  <div class="shead">
    <h2>Phase 0</h2>
    <a class="more" href="pages/00-phase-zero.html">The whole checklist &rarr;</a>
  </div>
  <p style="color:var(--ink-2);max-width:60ch">
    <strong>{done} of {total}</strong> done. The rest is tracked with the evidence attached, and
    the items that genuinely cannot be deferred are tagged so they stay separate from the ones
    that must not stop the build.
  </p>

  <div class="shead">
    <h2>The reference</h2>
    <a class="more" href="pages/12-resources.html">All sources &rarr;</a>
  </div>

  <nav class="chapters" aria-label="Chapters">
{chapters}
  </nav>

</main>

<footer class="foot">
  <div class="wrap">
    <span>BLOXFORGE &mdash; built in public by Connor</span>
    <span>Week {week:02d}</span>
    <span style="margin-left:auto"><a href="https://github.com/connthi/BloxForge">Source on GitHub</a></span>
  </div>
</footer>

<script src="assets/js/media.js"></script>
</body>
</html>
"""
    OUT.write_text(page)
    print(f"wrote index.html")
    print(f"  week {week:02d} &middot; {len(log_data.LOG)} log entries &middot; Phase 0 {done}/{total}")
    print("  run build-nav.py and build-meta.py next — this file writes a bare <header>")


if __name__ == "__main__":
    main()
