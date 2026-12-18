--!strict
--[[
	Builds the map from code, so an empty place becomes a playable one. Public API:
		World.buildGround()
		World.buildPlot(index) -> PlotParts
		World.setLabel(part, text)
		World.addMachine(plot, slot, machine) -> Part
]]

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Lighting = game:GetService("Lighting")

local Config = require(ReplicatedStorage.Shared.Config)

export type PlotParts = { folder: Folder, origin: Vector3, claim: Part, collect: Part, buy: Part, rebirth: Part }

local World = {}
local COLUMNS = 3

local function part(name: string, size: Vector3, position: Vector3, color: Color3, parent: Instance): Part
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.Position = position
	p.Color = color
	p.Anchored = true
	p.TopSurface = Enum.SurfaceType.Smooth
	p.Parent = parent
	return p
end

function World.setLabel(target: Part, text: string)
	local gui = target:FindFirstChild("Label") :: BillboardGui?
	if not gui then
		local newGui = Instance.new("BillboardGui")
		newGui.Name = "Label"
		newGui.Size = UDim2.fromOffset(160, 44)
		newGui.StudsOffset = Vector3.new(0, 4, 0)
		newGui.MaxDistance = 90
		local textLabel = Instance.new("TextLabel")
		textLabel.Name = "Text"
		textLabel.Size = UDim2.fromScale(1, 1)
		textLabel.BackgroundTransparency = 1
		textLabel.TextColor3 = Color3.new(1, 1, 1)
		textLabel.TextStrokeTransparency = 0.2
		textLabel.TextScaled = true
		textLabel.Font = Enum.Font.GothamBold
		textLabel.Parent = newGui
		newGui.Parent = target
		gui = newGui
	end
	local label = (gui :: BillboardGui):FindFirstChild("Text") :: TextLabel
	label.Text = text
end

function World.buildGround()
	Lighting.ClockTime = 14
	Lighting.Brightness = 2
	part("Ground", Vector3.new(400, 2, 400), Vector3.new(0, -1, 0), Color3.fromRGB(90, 150, 90), workspace)

	local spawnPad = Instance.new("SpawnLocation")
	spawnPad.Size = Vector3.new(12, 1, 12)
	spawnPad.Position = Vector3.new(0, 0.5, 0)
	spawnPad.Anchored = true
	spawnPad.Parent = workspace
end

function World.buildPlot(index: number): PlotParts
	local spacing = Config.PLOT_SIZE + Config.PLOT_GAP
	local column = (index - 1) % COLUMNS
	local row = math.floor((index - 1) / COLUMNS)
	local x = (column - (COLUMNS - 1) / 2) * spacing
	local side = if row % 2 == 0 then -1 else 1
	local z = side * spacing * (math.floor(row / 2) + 1)
	local origin = Vector3.new(x, 0, z)

	local folder = Instance.new("Folder")
	folder.Name = "Plot" .. index
	folder.Parent = workspace

	local half = Config.PLOT_SIZE / 2
	part("Floor", Vector3.new(Config.PLOT_SIZE, 0.4, Config.PLOT_SIZE), origin + Vector3.new(0, 0.2, 0), Color3.fromRGB(70, 75, 90), folder)

	-- Pads sit on the edge facing the spawn.
	local front = -side * (half - 5)
	local function pad(name: string, dx: number, color: Color3): Part
		return part(name, Vector3.new(7, 0.6, 7), origin + Vector3.new(dx, 0.7, front), color, folder)
	end

	return {
		folder = folder,
		origin = origin,
		claim = pad("Claim", 0, Color3.fromRGB(255, 255, 255)),
		collect = pad("Collect", -12, Color3.fromRGB(60, 220, 90)),
		buy = pad("Buy", 0, Color3.fromRGB(60, 150, 255)),
		rebirth = pad("Rebirth", 12, Color3.fromRGB(230, 80, 180)),
	}
end

function World.addMachine(plot: PlotParts, slot: number, machine: Config.Machine): Part
	local count = #Config.MACHINES
	local width = (Config.PLOT_SIZE - 6) / count
	local dx = (slot - (count + 1) / 2) * width
	local block = part(machine.name, Vector3.new(width - 1, 3 + slot, 6), plot.origin + Vector3.new(dx, (3 + slot) / 2 + 0.4, 0), machine.color, plot.folder)
	World.setLabel(block, machine.name)
	-- Sized in studs, so neighbouring names shrink with distance and never overlap.
	local label = block:FindFirstChild("Label") :: BillboardGui
	label.Size = UDim2.fromScale(width - 1, 1.6)
	label.StudsOffset = Vector3.new(0, (3 + slot) / 2 + 1.2, 0)
	return block
end

return World
