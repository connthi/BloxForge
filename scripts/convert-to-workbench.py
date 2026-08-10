#!/usr/bin/env python3
"""
Convert the v1 chapter pages to the Workbench surface.

Content is never rewritten — only the chrome around it and the class
names on it. The old pages already carry a .toc with in-page anchors,
which becomes the "on this page" rail for free.

Usage:
    python3 scripts/convert-to-workbench.py            # convert all
    python3 scripts/convert-to-workbench.py 05 07      # convert some
    python3 scripts/convert-to-workbench.py --rail-only   # refresh rails
"""

from __future__ import annotations

import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ROOT / "pages"

# number -> (short rail label, group)
CHAPTERS = [
    ("01", "Strategy", "Get started"),
    ("02", "Stack & Setup", "Get started"),
    ("03", "Vibecoding", "Get started"),
    ("05", "Game concepts", "Build"),
    ("06", "52-week timeline", "Build"),
    ("10", "Luau for reviewers", "Build"),
    ("04", "Prompt library", "Reference"),
    ("12", "Resources", "Reference"),
    ("07", "Money", "Business"),
    ("08", "Growth", "Business"),
    ("09", "The product", "Business"),
    ("11", "Costs", "Business"),
]

FILES = {
    "01": "01-strategy.html", "02": "02-setup.html", "03": "03-vibecoding.html",
    "04": "04-prompts.html", "05": "05-games.html", "06": "06-timeline.html",
    "07": "07-monetization.html", "08": "08-growth.html", "09": "09-backend.html",
    "10": "10-luau.html", "11": "11-costs.html", "12": "12-resources.html",
}

FAVICON = ("data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'>"
           "<rect width='100' height='100' rx='18' fill='%231C1A17'/>"
           "<path d='M30 72V28h40M30 50h30' stroke='%23E0A458' stroke-width='11' fill='none'/></svg>")


def esc(s: str) -> str:
    """Escape for HTML output, normalising input that may already be escaped.

    Text lifted out of the v1 pages arrives pre-escaped ("Money &amp; Robux").
    Escaping that again renders the entity literally, so unescape first.
    """
    return html.escape(html.unescape(str(s)), quote=False)


def extract_div(src: str, opener: str) -> str | None:
    """Return the full text of a <div> block, including nested children.

    Regex cannot do this: `<div class="x">.*?</div>` stops at the first
    closing tag, and making it lazier or greedier either truncates the
    block or runs past it into unrelated content.
    """
    i = src.find(opener)
    if i == -1:
        return None
    depth = 0
    for m in re.finditer(r"<div\b|</div>", src[i:]):
        depth += 1 if m.group(0) != "</div>" else -1
        if depth == 0:
            return src[i: i + m.end()]
    return None


def build_rail(current: str) -> str:
    out = ['  <nav class="rail" aria-label="Chapters">',
           '    <div class="grp">Before you build</div>',
           '    <a href="00-phase-zero.html"><span class="dot"></span>00 &#183; Phase 0 setup</a>']
    group = None
    for num, label, grp in CHAPTERS:
        if grp != group:
            out.append(f'    <div class="grp">{grp}</div>')
            group = grp
        cur = ' aria-current="page"' if num == current else ""
        out.append(
            f'    <a href="{FILES[num]}"{cur}><span class="dot"></span>{num} · {esc(label)}</a>'
        )
    out.append('\n    <div class="grp">Tools</div>')
    out.append('    <a href="../tools/robux-calculator.html"><span class="dot"></span>Robux &#8594; dollars</a>')
    out.append('    <a href="../tools/loot-simulator.html"><span class="dot"></span>Loot simulator</a>')
    out.append(
        '\n    <div class="progress">\n'
        '      <span class="lbl">Chapters on the new system</span>\n'
        '      <div class="bar"><i style="width:100%"></i></div>\n'
        '      <span class="lbl" style="margin-top:8px;display:block">12 of 12</span>\n'
        '    </div>'
    )
    out.append("  </nav>")
    return "\n".join(out)


# --------------------------------------------------------------------------
# component class remapping
# --------------------------------------------------------------------------
CALLOUT_MAP = [
    (r'class="callout warn"',   'class="note note--warn"'),
    (r'class="callout danger"', 'class="note note--fail"'),
    (r'class="callout win"',    'class="note"'),
    (r'class="callout note"',   'class="note"'),
    (r'class="callout"',        'class="note"'),
]


def remap(body: str) -> str:
    for pat, rep in CALLOUT_MAP:
        body = body.replace(pat, rep)
    body = body.replace('class="ctitle"', 'class="lbl"')
    body = body.replace('class="table-wrap"', 'class="tw"')

    # Class rewriting is token-exact. A substring rule here silently turned
    # `link-card` into `link-panel` and un-styled every link in ch.12 — the
    # attribute must be tokenised, never pattern-matched as text.
    ACCENTS = {"cyan", "violet", "lime", "pink", "amber", "red"}

    def rewrite_classes(m: re.Match) -> str:
        toks = m.group(1).split()
        out: list[str] = []
        for t in toks:
            if t == "card":
                out.append("panel")
            elif t.startswith("accent-"):
                continue  # colour rotation carried no meaning
            elif t in ACCENTS and "badge" in toks:
                continue
            else:
                out.append(t)
        return 'class="' + " ".join(out) + '"'

    body = re.sub(r'class="([^"]*)"', rewrite_classes, body)

    # gradient headline spans are unwrapped
    body = re.sub(r'<span class="gradient-text">(.*?)</span>', r'\1', body, flags=re.S)

    # code blocks
    body = re.sub(r'<pre(?![^>]*class=)', '<pre class="code"', body)
    body = body.replace('<pre class="labeled"', '<pre class="code"')

    # prompt blocks: head + body div -> head with copy button + <pre>
    def prompt_head(m: str) -> str:
        inner = m
        tag = ""
        tm = re.search(r'<span class="tag">(.*?)</span>', inner, re.S)
        if tm:
            tag = tm.group(1).strip()
            inner = re.sub(r'<span class="tag">.*?</span>', '', inner, flags=re.S)
        text = re.sub(r'<[^>]+>', '', inner).strip()
        pid, _, label = text.partition("·")
        pid, label = pid.strip(), label.strip()
        if not label:
            label, tag = tag, ""
        tag_html = f'<span class="tag">{esc(tag)}</span>' if tag else ""
        return (f'<div class="head"><span class="id">{esc(pid)}</span>'
                f'<span class="lbl">{esc(label)}</span>{tag_html}'
                f'<button class="copy" type="button">Copy</button></div>')

    body = re.sub(r'<div class="prompt-head">(.*?)</div>',
                  lambda m: prompt_head(m.group(1)), body, flags=re.S)
    body = re.sub(r'<div class="prompt-body">(.*?)</div>',
                  lambda m: '<pre>' + m.group(1) + '</pre>', body, flags=re.S)

    return body


def convert(num: str) -> str:
    path = PAGES / FILES[num]
    src = path.read_text()

    if 'css/docs.css' in src:
        return f"{FILES[num]}: already converted — refreshing rail only"

    title = re.search(r"<title>(.*?)</title>", src, re.S).group(1).strip()
    desc_m = re.search(r'<meta name="description" content="([^"]*)"', src)

    # hero
    hero = re.search(r'<header class="hero">(.*?)</header>', src, re.S)
    eyebrow = h1 = lede = ""
    if hero:
        h = hero.group(1)
        em = re.search(r'<span class="eyebrow">(.*?)</span>', h, re.S)
        if em:
            eyebrow = re.sub(r'<[^>]+>', '', em.group(1)).replace("◆", "").strip()
        hm = re.search(r"<h1>(.*?)</h1>", h, re.S)
        if hm:
            h1 = re.sub(r'<[^>]+>', '', hm.group(1)).strip()
        lm = re.search(r'<p class="lede">(.*?)</p>', h, re.S)
        if lm:
            lede = lm.group(1).strip()

    # toc -> right rail
    # NB: must be extracted by depth-counting, not regex. The block contains
    # nested divs, and a non-greedy `.*?</div>` silently swallows everything
    # up to the next balanced pair — which ate real chapter content.
    toc_block = extract_div(src, '<div class="toc">')
    items: list[tuple[str, str]] = []
    if toc_block:
        items = re.findall(r'<a href="(#[^"]+)">(.*?)</a>', toc_block, re.S)
    if not items:
        # Ch.12 has anchored sections titled with a .divider-label, not an h2.
        for sid, h2, dl in re.findall(
            r'<section id="([^"]+)">\s*(?:<h2[^>]*>(.*?)</h2>'
            r'|<div class="divider-label">(.*?)</div>)', src, re.S
        ):
            items.append(("#" + sid, h2 or dl))

    # Ch.06 (the 52-week timeline) has no anchors anywhere — the only ids in
    # the file are SVG gradients. Mint one per phase so a 3,000-word plan is
    # navigable and its phases are linkable.
    if not items and 'class="phase"' in src:
        phases = re.findall(r'<div class="phase">\s*<div class="phase-head">(.*?)</div>', src, re.S)
        for n, head in enumerate(phases, 1):
            h3 = re.search(r"<h3[^>]*>(.*?)</h3>", head, re.S)
            label = re.sub(r"<[^>]+>", "", h3.group(1)).strip() if h3 else f"Phase {n}"
            items.append((f"#phase-{n}", label))
        seq = iter(range(1, len(phases) + 1))
        src = re.sub(r'<div class="phase">',
                     lambda m: f'<div class="phase" id="phase-{next(seq)}">', src)

    onthis = ""
    if items:
        links = "\n".join(
            f'    <a href="{h}">{esc(re.sub(r"<[^>]+>", "", t).strip())}</a>'
            for h, t in items
        )
        onthis = ('  <aside class="onthis" aria-label="On this page">\n'
                  '    <span class="lbl">On this page</span>\n' + links + "\n  </aside>")

    # content: between the page wrapper open and the footer
    start = re.search(r'<div class="(?:narrow|wrap) page">', src)
    body = src[start.end():] if start else src
    body = body[: body.find('<footer class="foot">')]
    if toc_block:
        body = body.replace(toc_block, "", 1)
    body = re.sub(r"</div>\s*$", "", body.rstrip())  # the page wrapper's closer
    body = remap(body).strip()

    desc = desc_m.group(1) if desc_m else esc(re.sub(r"<[^>]+>", "", lede)[:180])

    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="../assets/css/core.css">
<link rel="stylesheet" href="../assets/css/docs.css">
<link rel="icon" href="{FAVICON}">
</head>
<body data-assets="../assets/">

<a class="skip" href="#main">Skip to content</a>

<header class="dtop">
  <a class="brand" href="../index.html">Bloxforge</a>
  <a class="back" href="../index.html">← Build log</a>
  <div class="right">
    <a class="ghlink" href="https://github.com/connthi/BloxForge">GitHub</a>
  </div>
</header>

<div class="shell">

{build_rail(num)}

  <main class="doc" id="main">
    <div class="crumb">{esc(eyebrow)}</div>
    <h1>{esc(h1)}</h1>
    <p class="standfirst">{lede}</p>

{body}
  </main>

{onthis}
</div>

<script src="../assets/js/media.js"></script>
</body>
</html>
"""
    path.write_text(out)
    return f"{FILES[num]}: converted ({len(out) // 1024} KB)"


def refresh_rail(num: str) -> str:
    """Replace the rail in an already-converted page."""
    path = PAGES / FILES[num]
    src = path.read_text()
    new = re.sub(r'  <nav class="rail".*?</nav>', build_rail(num), src, flags=re.S)
    if new == src:
        return f"{FILES[num]}: rail unchanged"
    path.write_text(new)
    return f"{FILES[num]}: rail refreshed"


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    rail_only = "--rail-only" in sys.argv
    nums = args or [c[0] for c in CHAPTERS]

    for num in nums:
        if num not in FILES:
            print(f"  unknown chapter {num}")
            continue
        src = (PAGES / FILES[num]).read_text()
        if rail_only or "css/docs.css" in src:
            print("  " + refresh_rail(num))
        else:
            print("  " + convert(num))
    return 0


if __name__ == "__main__":
    sys.exit(main())
