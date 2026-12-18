-- One pass through the whole loop, including the ways a player might cheat.
local Tycoon = load("Tycoon")
local Profiles = load("Profiles")
local Config = load("Config")

local checks = 0
local function expect(actual, wanted, what: string)
	checks += 1
	if actual ~= wanted then
		error(`{what}: expected {wanted}, got {actual}`, 2)
	end
end

Tycoon.start()
local one, two = workspace:FindFirstChild("Plot1"), workspace:FindFirstChild("Plot2")
assert(one and two, "plots were not built")

local function machines(plot): number
	local count = 0
	for _, child in plot:GetChildren() do
		for _, machine in Config.MACHINES do
			if child.Name == machine.name then count += 1 end
		end
	end
	return count
end

local alice, bob = join("Alice"), join("Bob")
local wallet = Profiles.load(alice)
expect(alice:FindFirstChild("leaderstats") ~= nil, true, "leaderstats created")

touch(alice, one.Claim)
expect(machines(one), 1, "claim gives the free machine")
touch(bob, one.Claim)
touch(alice, two.Claim)
expect(machines(two), 0, "one plot per player")

for _ = 1, 20 do tick() end
touch(bob, one.Collect)
expect(Profiles.load(bob).cash, 0, "cannot collect another player's bank")
touch(alice, one.Collect)
expect(wallet.cash, 20, "collect pays one per tick")

touch(bob, one.Buy)
expect(machines(one), 1, "cannot buy on another player's plot")
touch(alice, one.Buy)
expect(wallet.cash, 5, "purchase deducts the price")
expect(machines(one), 2, "purchase adds a machine")
touch(alice, one.Buy)
expect(wallet.cash, 5, "cannot buy what you cannot afford")

wallet.cash = 100000
for _ = 1, 10 do touch(alice, one.Buy) end
expect(machines(one), #Config.MACHINES, "buys every machine exactly once")
expect(wallet.cash, 100000 - 60 - 250 - 1000, "charged once per machine")

wallet.cash = Config.REBIRTH_BASE_COST - 1
touch(alice, one.Rebirth)
expect(wallet.rebirths, 0, "rebirth needs the full price")
wallet.cash = Config.REBIRTH_BASE_COST
touch(alice, one.Rebirth)
expect(wallet.rebirths, 1, "rebirth counts")
expect(wallet.cash, 0, "rebirth resets cash")
expect(machines(one), 1, "rebirth resets machines")

for _ = 1, 10 do tick() end
touch(alice, one.Collect)
expect(wallet.cash, 15, "rebirth bonus applies")

stand(alice, one.Collect)
for _ = 1, 10 do tick() end
expect(wallet.cash, 30, "waiting on the pad keeps paying")
stand(bob, one.Collect)
stand(alice, nil)
tick()
expect(wallet.cash, 30, "stepping off stops it")
expect(Profiles.load(bob).cash, 0, "waiting on someone else's pad pays nothing")
touch(alice, one.Collect)
expect(wallet.cash, 31, "the rest is still collectable")

stand(alice, one.Collect)
alice._data._humanoid.Health = 0
for _ = 1, 4 do tick() end
touch(alice, one.Collect)
expect(wallet.cash, 31, "a dead character cannot use pads")

leave(alice)
expect(machines(one), 0, "leaving clears the plot")
touch(bob, one.Claim)
expect(machines(one), 1, "a freed plot can be claimed")

print(`smoke test passed: {checks} checks`)
