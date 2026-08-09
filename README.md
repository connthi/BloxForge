# BLOXFORGE — The Master Guide

A complete operating manual for building Roblox games with Claude, shipping them,
monetizing them, and turning the systems you build into a product line sold to
other developers.

**This repo is a website.** Open `index.html` locally, or run
`bash push-to-github.sh` to publish it to GitHub Pages at
**https://connthi.github.io/BloxForge/** — see [`DEPLOY.md`](DEPLOY.md).

---

## The twelve chapters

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

---

## Start here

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
Everything in here was compiled **August 2026**.

When something changes, fix it and commit. Chapter 12 lists every source so you
can verify figures against the primary reference.

---

## Licence

Private. This is your working document and, eventually, part of a product.
