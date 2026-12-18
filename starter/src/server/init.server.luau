--!strict
-- Server bootstrap. Systems live in sibling modules and are started from here.

local Tycoon = require(script.Tycoon)

Tycoon.start()
print("[server] tycoon ready")
