# Starter kit

Copy this whole folder into a fresh directory to begin a new game project with
the full agent setup already in place.

```bash
cp -r starter/ ~/projects/my-game
cd ~/projects/my-game
git init && git add . && git commit -m "chore: project skeleton"
claude
```

Then, in Claude Code, run prompt **P09** from Chapter 04 to build the data layer.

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

## It already runs

`src/` holds a small tycoon: claim a plot, collect, buy five machines, rebirth.

```bash
python3 tools/build_place.py
```

Open `build/game.rbxlx` in Roblox Studio and press Play. Close it in Studio before
you build again, or Studio saves the old version over the new one. Nothing to install
beyond Python and Studio. All the numbers are in `src/shared/Config`.

**Progress is not saved yet.** Replace `src/server/Profiles.luau` with
ProfileStore (prompt P09) before you publish.

## Change how it looks

`src/shared/Styles` holds five art styles as settings: Studs, Toy, Cinematic,
Horror and LowPoly. The tycoon does not use them yet. Chapter 16 of the guide
explains each one, and prompt F03 applies one to a game. `Showcase.luau` is a
demo scene, so delete it before you publish.

## First things to edit

1. `CLAUDE.md` — replace `[Game Name]` and `[genre]`, and the core loop line.
2. `default.project.json` — change `"name"`.
3. `docs/spec.md` — fill it in before writing any code.
