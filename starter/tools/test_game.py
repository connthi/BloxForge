#!/usr/bin/env python3
"""
Run the server rules without Studio. Needs the `luau` command on PATH
(github.com/luau-lang/luau/releases).

    python3 tools/test_game.py

Bundles the fake Roblox API, the game modules and the scenario into one file,
because the Luau CLI cannot follow `require(script.Parent.X)`.
"""

import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MODULES = {
    "Config": "src/shared/Config/init.luau",
    "World": "src/server/World.luau",
    "Profiles": "src/server/Profiles.luau",
    "Tycoon": "src/server/Tycoon.luau",
}
PREAMBLE = """
local loaded = {}
local modules = {}
local function load(name)
	if loaded[name] == nil then
		local script = { Parent = setmetatable({}, { __index = function(_, k) return k end }) }
		loaded[name] = modules[name](script, load)
	end
	return loaded[name]
end
"""


def main() -> int:
    parts = [(ROOT / "tests/fake_roblox.luau").read_text(), PREAMBLE]
    for name, path in MODULES.items():
        source = re.sub(r"^export type", "type", (ROOT / path).read_text(), flags=re.M)
        parts.append(f'modules["{name}"] = function(script, require)\n{source}\nend')
    parts.append((ROOT / "tests/scenario.luau").read_text())

    bundle = ROOT / "build" / "test_bundle.luau"
    bundle.parent.mkdir(exist_ok=True)
    bundle.write_text("\n".join(parts))
    if not shutil.which("luau"):
        print("luau is not installed; wrote build/test_bundle.luau but did not run it")
        return 2
    return subprocess.run(["luau", str(bundle)]).returncode


if __name__ == "__main__":
    sys.exit(main())
