# PROJECT: [Game Name] — a Roblox experience

## What this project is
A [genre] game on Roblox. Core loop: [one sentence].
Full spec lives in docs/spec.md — read it before any feature work.
Architecture decisions live in docs/decisions.md — append, never rewrite.

## THE PRIME DIRECTIVE
Every system in src/shared/Modules must be written as if it will be sold to
another developer as a standalone product. That means: no hardcoded values, no
dependencies on this specific game, a clear public API at the top of the file,
and a comment block explaining configuration.
This is a business requirement, not a style preference.

## Hard rules — never violate
1. NEVER write game logic directly into Studio via MCP. All logic lives in files
   under src/. Use MCP for inspection, world objects, and playtesting.
2. NEVER put a tunable number outside src/shared/Config. Prices, cooldowns,
   multipliers, drop rates, XP curves — all of it, config only.
3. NEVER trust the client. Every currency change, purchase and inventory
   mutation is validated server-side. Assume every RemoteEvent is being called
   by an exploiter with arbitrary arguments.
4. NEVER write a custom DataStore layer. Use ProfileStore in packages/.
5. NEVER use `wait()`, `spawn()` or `delay()`. Use `task.wait()`,
   `task.spawn()`, `task.defer()`.
6. NEVER leave a connection unmanaged. Every :Connect() must be tracked and
   disconnected on cleanup.
7. NEVER install a free Toolbox model without reading its scripts.

## Always
- Use `--!strict` at the top of every Luau file. Type your function signatures
  and module tables.
- One system per ModuleScript. If a file passes ~300 lines, propose a split.
- Public API first: every module starts with a comment block listing its public
  functions and what they do.
- After any gameplay change, run a playtest through MCP and report what you
  observed in the Output window — do not claim something works without having
  seen it work.
- Commit at every working checkpoint with a conventional commit message.

## Working in this repo
- Build the place file: `python3 tools/build_place.py` (writes build/game.rbxlx).
- Test the rules without Studio: `python3 tools/test_game.py` (needs `luau`).
- With Studio MCP connected: call `list_roblox_studios` first (every call needs
  a `studio_id`), then `start_stop_play`, `get_console_output`,
  `screen_capture` and `character_navigation` to playtest what you changed.
- Order matters: close the place in Studio, build, then open it. Closing saves
  Studio's old copy over the file. `studio_id` changes when a place closes.
- The place file is generated. Anything built by hand in Studio is lost on the
  next build, so the map is made by code in src/.

## Art style
- Looks live in `src/shared/Styles/init.luau`. Build the world with `World` and
  menus with `Interface`. Never hard-code a colour, material or font elsewhere.
- Match a style, never copy another game's characters, logo or assets.

## Roblox rules that affect design
- Paid random items (eggs, crates, spins): show numeric odds that total 100%
  before purchase, and gate with PolicyService
  `ArePaidRandomItemsRestricted`. Ask me before adding one.
- No playable or simulated gambling.
- Keep content at Minimal or Mild unless I say otherwise: higher ratings lose
  the youngest players.

## Naming
- Modules and files: PascalCase (EconomyService.luau)
- Functions and locals: camelCase
- Config constants: SCREAMING_SNAKE
- RemoteEvents: Verb_Noun (Request_Purchase, Notify_LevelUp)
- Server systems end in Service, client systems end in Controller

## Definition of done
A feature is NOT done until all of these are true:
- [ ] It runs in a playtest without errors in Output
- [ ] Player data survives a leave/rejoin cycle
- [ ] All tunables are in Config
- [ ] The exploit surface has been considered and noted
- [ ] The module has a public API comment block
- [ ] It's committed

## When compacting context
Always preserve: the current feature spec, the list of files modified this
session, any unresolved bugs, and any decision recorded in docs/decisions.md.

## Reporting
At the end of every session, write docs/sessions/YYYY-MM-DD-HHMM.md using the
template in docs/sessions/_TEMPLATE.md. Be specific and be honest about what is
untested or shaky. I am not a Luau expert — I am relying on your report to know
what to check.
