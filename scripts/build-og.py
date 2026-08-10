#!/usr/bin/env python3
"""
Render a 1200x630 share card for every page.

Without these, posting a link to Discord, X or Slack renders a bare URL with
no title and no image — which defeats the point of the tools being free
marketing. Cards are rendered with headless Chrome from the project's own
HTML and fonts, so they look like the site rather than like a stock template.

    python3 scripts/build-og.py            # all pages
    python3 scripts/build-og.py home       # one, by slug

Output: assets/og/<slug>.png
"""

from __future__ import annotations

import base64
import pathlib
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sitemap  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "og"
FONTS = ROOT / "assets" / "fonts"

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

TEMPLATE = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Archivo';src:url(data:font/woff2;base64,{archivo}) format('woff2-variations');font-weight:100 900;font-stretch:62% 125%;}}
@font-face{{font-family:'JBMono';src:url(data:font/woff2;base64,{mono}) format('woff2-variations');font-weight:400 700;}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;background:#1C1A17;color:#EDE9E1;
  font-family:'Archivo',sans-serif;display:flex;flex-direction:column;
  justify-content:space-between;padding:70px 76px;overflow:hidden;position:relative}}
.rule{{position:absolute;left:0;top:0;width:100%;height:6px;
  background:linear-gradient(90deg,#E0A458 0%,#E0A458 62%,#7FA893 62%,#7FA893 100%)}}
.kicker{{font-family:'JBMono',monospace;font-size:22px;letter-spacing:.18em;
  text-transform:uppercase;color:#E0A458}}
h1{{font-weight:700;font-stretch:70%;font-size:{size}px;line-height:.98;
  letter-spacing:-.01em;max-width:15ch}}
p{{font-size:26px;line-height:1.45;color:#B5AC9E;max-width:52ch;margin-top:26px}}
.foot{{display:flex;align-items:center;gap:18px;font-family:'JBMono',monospace;
  font-size:21px;letter-spacing:.1em;text-transform:uppercase;color:#857C6E}}
.mark{{width:44px;height:44px;border-radius:9px;background:#232019;
  display:grid;place-items:center;flex:0 0 44px}}
.mark svg{{width:26px;height:26px}}
.spacer{{flex:1}}
</style></head><body>
<div class="rule"></div>
<div>
  <div class="kicker">{kicker}</div>
</div>
<div class="spacer"></div>
<div>
  <h1>{title}</h1>
  <p>{desc}</p>
</div>
<div class="spacer"></div>
<div class="foot">
  <span class="mark"><svg viewBox="0 0 100 100" fill="none"><path d="M30 72V28h40M30 50h30" stroke="#E0A458" stroke-width="11"/></svg></span>
  <span>bloxforge</span>
  <span style="color:#4A443A">&#47;&#47;</span>
  <span>connthi.github.io&#47;BloxForge</span>
</div>
</body></html>"""


def b64(name: str) -> str:
    return base64.b64encode((FONTS / name).read_bytes()).decode()


def headline_size(title: str) -> int:
    """Longer headlines step down so they never wrap past three lines."""
    n = len(title)
    return 84 if n <= 26 else 72 if n <= 40 else 62 if n <= 56 else 54


def render(page: dict, archivo: str, mono: str, tmp: pathlib.Path) -> pathlib.Path:
    slug = sitemap.slug(page["path"])
    html = TEMPLATE.format(
        archivo=archivo, mono=mono,
        kicker=page["kicker"], title=page["title"], desc=page["desc"],
        size=headline_size(page["title"]),
    )
    src = tmp / f"{slug}.html"
    src.write_text(html)
    dst = OUT / f"{slug}.png"
    subprocess.run(
        [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
         f"--screenshot={dst}", "--window-size=1200,630", f"file://{src}"],
        check=True, capture_output=True,
    )
    return dst


def main() -> int:
    if not pathlib.Path(CHROME).exists():
        print(f"Chrome not found at {CHROME}")
        return 2
    OUT.mkdir(parents=True, exist_ok=True)

    wanted = set(sys.argv[1:])
    pages = [p for p in sitemap.PAGES if not wanted or sitemap.slug(p["path"]) in wanted]

    archivo, mono = b64("archivo-var-latin.woff2"), b64("jetbrainsmono-var-latin.woff2")
    tmp = pathlib.Path(tempfile.mkdtemp())
    try:
        total = 0
        for page in pages:
            dst = render(page, archivo, mono, tmp)
            kb = dst.stat().st_size // 1024
            total += kb
            print(f"  {dst.relative_to(ROOT)}  {kb} KB")
        print(f"\n{len(pages)} cards, {total} KB total")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
