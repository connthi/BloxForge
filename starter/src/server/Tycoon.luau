--!strict
--[[
	The whole loop: claim a plot, earn, collect, buy, rebirth. Public API:
		Tycoon.start()

	No RemoteEvents: every action is a server-side Touched on a pad, and the
	server checks who owns it. The client only reads attributes to draw text.
]]

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local AnalyticsService = game:GetService("AnalyticsService")

local Config = require(ReplicatedStorage.Shared.Config)
local World = require(script.Parent.World)
local Profiles = require(script.Parent.Profiles)

type Plot = {
	parts: World.PlotParts,
	owner: Player?,
	bank: number,
	unreported: number, -- collected since the last analytics event
	owned: number,
	machines: { Part },
}

local Tycoon = {}
local plots: { Plot } = {}
local plotOf: { [Player]: Plot } = {}
local lastTouch: { [Player]: { [Part]: number } } = {}
local funnelStep: { [Player]: number } = {}

-- Analytics must never break the game, so every call is wrapped.
local function funnel(player: Player, step: number, name: string)
	if step <= (funnelStep[player] or 0) then
		return
	end
	funnelStep[player] = step
	pcall(function()
		AnalyticsService:LogOnboardingFunnelStepEvent(player, step, name)
	end)
end

local function economy(player: Player, flow: Enum.AnalyticsEconomyFlowType, amount: number, balance: number, kind: Enum.AnalyticsEconomyTransactionType, sku: string)
	pcall(function()
		AnalyticsService:LogEconomyEvent(player, flow, "Cash", amount, balance, kind.Name, sku)
	end)
end

-- Collecting can happen every second, which would hit the analytics rate limit.
-- Earnings are added up and reported when the player spends.
local function reportEarnings(plot: Plot, player: Player, balance: number)
	if plot.unreported > 0 then
		economy(player, Enum.AnalyticsEconomyFlowType.Source, plot.unreported, balance, Enum.AnalyticsEconomyTransactionType.Gameplay, "collect")
		plot.unreported = 0
	end
end

local function incomeOf(plot: Plot, rebirths: number): number
	local total = 0
	for i = 1, plot.owned do
		total += Config.MACHINES[i].income
	end
	return total * (1 + Config.REBIRTH_BONUS * rebirths)
end

local function rebirthCost(rebirths: number): number
	return Config.REBIRTH_BASE_COST * Config.REBIRTH_COST_GROWTH ^ rebirths
end

local function refresh(plot: Plot)
	local player = plot.owner
	local parts = plot.parts
	parts.claim.Transparency = if player then 1 else 0
	parts.claim.CanTouch = player == nil
	parts.claim.CanCollide = player == nil
	for _, pad in { parts.collect, parts.buy, parts.rebirth } do
		pad.Transparency = if player then 0 else 1
		pad.CanTouch = player ~= nil
		pad.CanCollide = player ~= nil
		local gui = pad:FindFirstChild("Label") :: BillboardGui?
		if gui then
			gui.Enabled = player ~= nil
		end
	end
	World.setLabel(parts.claim, if player then "" else "CLAIM")
	if not player then
		return
	end

	local profile = Profiles.load(player)
	local nextMachine = Config.MACHINES[plot.owned + 1]
	local goal: string
	if nextMachine then
		World.setLabel(parts.buy, `{nextMachine.name} ${nextMachine.cost}`)
		goal = if profile.cash >= nextMachine.cost
			then `Buy the {nextMachine.name} on the blue pad`
			else `Collect on the green pad. Next: {nextMachine.name} ${nextMachine.cost}`
	else
		World.setLabel(parts.buy, "All built")
		goal = `Rebirth on the pink pad at ${rebirthCost(profile.rebirths)}`
	end
	World.setLabel(parts.collect, `Collect ${math.floor(plot.bank)}`)
	World.setLabel(parts.rebirth, `Rebirth ${rebirthCost(profile.rebirths)}`)

	player:SetAttribute("Cash", math.floor(profile.cash))
	player:SetAttribute("Goal", goal)
	local stats = player:FindFirstChild("leaderstats")
	if stats then
		(stats:FindFirstChild("Cash") :: IntValue).Value = math.floor(profile.cash);
		(stats:FindFirstChild("Rebirths") :: IntValue).Value = profile.rebirths
	end
end

local function clearMachines(plot: Plot)
	for _, machine in plot.machines do
		machine:Destroy()
	end
	table.clear(plot.machines)
	plot.owned = 0
	plot.bank = 0
end

local function addNext(plot: Plot)
	plot.owned += 1
	table.insert(plot.machines, World.addMachine(plot.parts, plot.owned, Config.MACHINES[plot.owned]))
end

local function claim(plot: Plot, player: Player)
	if plot.owner or plotOf[player] then
		return
	end
	plot.owner = player
	plotOf[player] = plot
	addNext(plot)
	funnel(player, 2, "Claimed plot")
	refresh(plot)
end

local function collect(plot: Plot, player: Player)
	local amount = math.floor(plot.bank)
	if plot.owner ~= player or amount <= 0 then
		return
	end
	local profile = Profiles.load(player)
	plot.bank -= amount
	profile.cash += amount
	funnel(player, 3, "First collect")
	plot.unreported += amount
	refresh(plot)
end

local function buy(plot: Plot, player: Player)
	local machine = Config.MACHINES[plot.owned + 1]
	local profile = Profiles.load(player)
	if plot.owner ~= player or not machine or profile.cash < machine.cost then
		return
	end
	reportEarnings(plot, player, profile.cash)
	profile.cash -= machine.cost
	addNext(plot)
	funnel(player, 4, "First purchase")
	economy(player, Enum.AnalyticsEconomyFlowType.Sink, machine.cost, profile.cash, Enum.AnalyticsEconomyTransactionType.Shop, machine.name)
	refresh(plot)
end

local function rebirth(plot: Plot, player: Player)
	local profile = Profiles.load(player)
	if plot.owner ~= player or plot.owned < #Config.MACHINES or profile.cash < rebirthCost(profile.rebirths) then
		return
	end
	reportEarnings(plot, player, profile.cash)
	profile.rebirths += 1
	profile.cash = 0
	clearMachines(plot)
	addNext(plot)
	refresh(plot)
end

-- Touched fires once when a player steps on, so someone who waits on the pad
-- would never be paid. The income loop uses this to keep collecting.
local function isStandingOn(player: Player, pad: Part): boolean
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not root or not humanoid or humanoid.Health <= 0 then
		return false
	end
	local dx, dz = root.Position.X - pad.Position.X, root.Position.Z - pad.Position.Z
	local height = root.Position.Y - pad.Position.Y
	return math.abs(dx) <= pad.Size.X / 2 and math.abs(dz) <= pad.Size.Z / 2 and height > 0 and height < 8
end

local function onPad(plot: Plot, pad: Part, action: (Plot, Player) -> ())
	pad.Touched:Connect(function(hit: BasePart)
		local character = hit.Parent
		local player = character and Players:GetPlayerFromCharacter(character)
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		if not player or not humanoid or humanoid.Health <= 0 then
			return
		end
		local times = lastTouch[player]
		if not times or os.clock() - (times[pad] or 0) < Config.TOUCH_COOLDOWN then
			return
		end
		times[pad] = os.clock()
		action(plot, player)
	end)
end

local function onJoin(player: Player)
	lastTouch[player] = {}
	local profile = Profiles.load(player)

	local stats = Instance.new("Folder")
	stats.Name = "leaderstats"
	for _, name in { "Cash", "Rebirths" } do
		local value = Instance.new("IntValue")
		value.Name = name
		value.Parent = stats
	end
	stats.Parent = player

	player:SetAttribute("Cash", profile.cash)
	player:SetAttribute("Goal", "Step on a white CLAIM pad")
	funnel(player, 1, "Joined")
end

local function onLeave(player: Player)
	local plot = plotOf[player]
	if plot then
		plot.owner = nil
		plotOf[player] = nil
		clearMachines(plot)
		plot.unreported = 0
		refresh(plot)
	end
	lastTouch[player] = nil
	funnelStep[player] = nil
	Profiles.release(player)
end

function Tycoon.start()
	World.buildGround()
	for index = 1, Config.PLOT_COUNT do
		local plot: Plot = { parts = World.buildPlot(index), owner = nil, bank = 0, unreported = 0, owned = 0, machines = {} }
		table.insert(plots, plot)
		onPad(plot, plot.parts.claim, claim)
		onPad(plot, plot.parts.collect, collect)
		onPad(plot, plot.parts.buy, buy)
		onPad(plot, plot.parts.rebirth, rebirth)
		refresh(plot)
	end

	Players.PlayerAdded:Connect(onJoin)
	Players.PlayerRemoving:Connect(onLeave)
	for _, player in Players:GetPlayers() do
		task.spawn(onJoin, player)
	end

	task.spawn(function()
		while true do
			task.wait(Config.INCOME_INTERVAL)
			for _, plot in plots do
				local player = plot.owner
				if player then
					plot.bank += incomeOf(plot, Profiles.load(player).rebirths)
					World.setLabel(plot.parts.collect, `Collect ${math.floor(plot.bank)}`)
					if isStandingOn(player, plot.parts.collect) then
						collect(plot, player)
					end
				end
			end
		end
	end)
end

return Tycoon
