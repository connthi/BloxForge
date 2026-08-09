# Starter kit

Copy this whole folder into a fresh directory to begin a new game project with
the full agent setup already in place.

```bash
cp -r starter/ ~/projects/my-game
cd ~/projects/my-game
git init && git add . && git commit -m "chore: project skeleton"
mkdir -p src/server/Services src/client/Controllers src/shared/Config src/shared/Modules src/shared/Remotes packages
claude
```

Then, in Claude Code, run prompt **P08** from Chapter 04 to bootstrap the source
tree, and **P09** to build the data layer.

## What's here

- `CLAUDE.md` — the agent constitution. Edit the top section for your game.
- `.claude/agents/` — five subagents (architect, implementer, reviewer, QA,
  extractor)
- `.claude/commands/` — `/feature`, `/checkpoint`, `/session-report`, `/extract`
- `.claude/scripts/` — SessionEnd auto-capture and the PostToolUse guard
- `.claude/settings.json` — hook wiring
- `docs/spec.md` — game spec template
- `docs/decisions.md` — architecture decision log
- `docs/features/_TEMPLATE.md` — per-feature spec template
- `docs/sessions/_TEMPLATE.md` — session report template
- `default.project.json` — Rojo mapping

## First things to edit

1. `CLAUDE.md` — replace `[Game Name]` and `[genre]`, and the core loop line.
2. `default.project.json` — change `"name"`.
3. `docs/spec.md` — fill it in before writing any code.
