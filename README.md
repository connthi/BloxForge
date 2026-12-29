# BLOXFORGE — The Master Guide

A complete operating manual for building Roblox games with Claude, shipping them,
monetizing them, and turning the systems you build into a product line sold to
other developers.

**This repo is a website.** Open `index.html` locally, or run
`bash push-to-github.sh` to publish it to GitHub Pages at
**https://connthi.github.io/BloxForge/** — see [`DEPLOY.md`](DEPLOY.md).

---

## The chapters

| # | Chapter | What it covers |
|---|---------|----------------|
| 01 | [The Strategy](pages/01-strategy.html) | Business model, three revenue lines, honest math, decision gates |
| 02 | [The Stack & Setup](pages/02-setup.html) | Claude Code, Studio MCP, Rojo, git — full install guide from zero |
| 03 | [The Vibecoding Playbook](pages/03-vibecoding.html) | CLAUDE.md, subagents, hooks, session reports, unsupervised runs |
| 04 | [The Prompt Library](pages/04-prompts.html) | 45 copy-paste prompts covering every system |
| 05 | [Game Concepts](pages/05-games.html) | Genre data, scoring framework, eight specced concepts |
| 06 | [The 52-Week Timeline](pages/06-timeline.html) | Week by week for a year, with phase gates |
| 07 | [Money & Robux Economics](pages/07-monetization.html) | DevEx, passes vs products, pricing, payout tables |
| 08 | [Discovery & Growth](pages/08-growth.html) | The 2026 algorithm, the 60-second problem, TikTok vs paid ads |
| 09 | [The Product Business](pages/09-backend.html) | The product ladder, where to sell, pricing, launch sequence |
| 10 | [Luau for Reviewers](pages/10-luau.html) | 90-minute primer to review agent code competently |
| 11 | [Costs & Budget](pages/11-costs.html) | Every line item, three tiers, ad break-even |
| 12 | [Resource Library](pages/12-resources.html) | Every link and every source |
| 13 | [The Idea Bank](pages/13-idea-bank.html) | Scored game concepts |
| 14 | [The Fast Path](pages/14-fast-path.html) | Shortest route to a playable game, and what changed by December 2026 |
| 15 | [The First Build](pages/15-first-build.html) | Field notes: what building and playtesting the first game was actually like |
| 16 | [Art Styles](pages/16-art-styles.html) | What top games look like, and five styles rebuilt with full recipes |
| 17 | [Untapped Niches](pages/17-untapped-niches.html) | Which Roblox niches are crowded, which are nearly empty, which new games are breaking out and which types earn the most, from live data on 1,700 games. |
| 18 | [Getting Players](pages/18-getting-players.html) | How Roblox decides which games to recommend, what ads cost, how to use short video, and a launch plan for a solo developer on a small budget. |
| 19 | [The Build Lab](pages/19-build-lab.html) | How to make a Roblox game feel interactive: a playable prototype, a reusable game feel kit, and every bug that only showed up in a running game. |
| 20 | [What Top Games Sell](pages/20-what-top-games-sell.html) | Real game pass prices from 428 live Roblox games: what the top earners sell, how much they charge, and a starting shop for a small tycoon. |
| 21 | [Making It Feel Alive](pages/21-making-it-feel-alive.html) | How still screens in a Roblox game became living moments: reveals, midnight, fight endings, quiet music, and the bugs only real play exposed. |
| 22 | [Getting Ready to Launch](pages/22-getting-ready-to-launch.html) | The last steps before a Roblox launch: trailer, covers, shop icons, tracking, an eight-player test with one person, and which publishing steps only the owner can do. |
| 23 | [Clips, Codes and Community](pages/23-clips-codes-and-community.html) | What to prepare before anyone can play your Roblox game: short videos, codes, friend rewards, a banner, a community and a first group of testers. |
| 24 | [A Voice for the Videos](pages/24-a-voice-for-the-videos.html) | Two testers, wheels copied from the videos players already know, and a storyteller narrator made with a free voice model on a Mac. |
| 25 | [Forty New Monsters](pages/25-forty-new-monsters.html) | 40 new monsters drawn by an agent in eight drops overnight: a detail budget by rarity, story props kept out of fights, and cards drawn with the screen locked. |
| 26 | [A Christmas Update](pages/26-a-christmas-update.html) | Winter monsters unlocked by challenges, a fan vote run through narrated videos, and five weapons with one twist each. |
| 27 | [The Christmas Wheel](pages/27-the-christmas-wheel.html) | Challenges now give spins on a Christmas wheel; quests and money while away held for January; a simulation of the slow middle. |
| 28 | [A Graphics Update](pages/28-a-graphics-update.html) | Flat rectangles replaced with soft 3D light, real shards and chunky letters, built only from textures inside Roblox. |
| 29 | [From Shapes to Sculpted](pages/29-from-shapes-to-sculpted.html) | Two old demos rebuilt as full games, then given more than 200 sculpted models made by scripts in Blender. |

---

## Start here

**Fastest:** [Chapter 14, The Fast Path](pages/14-fast-path.html). `starter/` is a
working tycoon: `python3 tools/build_place.py`, open the file, press Play.

The long way:

1. Read **Chapter 01** end to end (~20 min). Decide if you're in.
2. Work through **Chapter 02** (~3 hours). Don't skip the git section.
3. Read **Chapter 03** before writing a single prompt. This is the chapter that
   determines whether the next year is productive or maddening.
4. Score concepts in **Chapter 05** using the table, not your gut.
5. Open **Chapter 06** at Week 1 and start.

---

## Starter files

The `starter/` folder contains the files referenced in Chapter 3, ready to copy
into your actual game repo:

```
starter/
├── CLAUDE.md                      # the agent constitution
├── .claude/
│   ├── settings.json              # hook configuration
│   ├── agents/                    # five subagents
│   │   ├── roblox-architect.md
│   │   ├── luau-implementer.md
│   │   ├── code-reviewer.md
│   │   ├── playtest-qa.md
│   │   └── product-extractor.md
│   ├── commands/                  # four slash commands
│   │   ├── feature.md
│   │   ├── checkpoint.md
│   │   ├── session-report.md
│   │   └── extract.md
│   └── scripts/
│       ├── session-end.sh
│       └── guard.sh
├── docs/
│   ├── spec.md                    # game spec template
│   ├── decisions.md               # architecture decision log
│   └── sessions/_TEMPLATE.md      # session report template
└── default.project.json           # Rojo mapping
```

Copy `starter/` into a fresh folder, `git init`, and you have a working project
skeleton with the full agent setup in place.

---

## Keeping it current

Rates, algorithms and platform rules change — the DevEx rate moved in 2025, an
18+ rate arrived in June 2026, cross-game sales were disabled in May 2026.
Compiled **August 2026**; platform rules re-checked **18 Dec 2026** (Chapter 14 lists what was not).

When something changes, fix it and commit. Chapter 12 lists every source so you
can verify figures against the primary reference.

---

## Licence

Private. This is your working document and, eventually, part of a product.

## Keeping the site current

Everything that changes is data. Edit the data, run the generator.

| To change | Edit | Then run |
|---|---|---|
| Build log entry, status strip | `scripts/log_data.py` | `build-home.py` |
| Phase 0 items and completions | `scripts/build-phase-zero.py` | `build-phase-zero.py` |
| Game ideas and scores | `scripts/build-idea-bank.py` | `build-idea-bank.py` |
| Pages, nav, share cards | `scripts/sitemap.py` | `build-nav.py`, `build-og.py`, `build-meta.py` |
| Video references | `assets/media.json` | `check-media.py --write` |

Rebuild everything:

```bash
python3 scripts/build-phase-zero.py && python3 scripts/build-idea-bank.py \
  && python3 scripts/build-home.py && python3 scripts/build-nav.py \
  && python3 scripts/build-meta.py
```

`build-nav.py` and `build-meta.py` run **last** — they rewrite the header
and share metadata on every page, including ones just regenerated.

The week number, Phase 0 progress and the chapter list are computed, so
they cannot drift. What is deliberately *not* automated is the writing: a
log generated from commit messages is a changelog, and a changelog is what
made this site read as machine-written in the first place.

### What tells you when it has rotted

`.github/workflows/rot-check.yml` runs monthly and opens an issue if a
video reference dies, a dated claim passes 120 days, or **the build log
goes quiet for three weeks**. Run the checks by hand any time:

```bash
python3 scripts/check-media.py
python3 scripts/check-freshness.py
```
