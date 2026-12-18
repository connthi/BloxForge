--!strict
--[[
	Builds world pieces in any style. Public API:
		World.applyLighting(style)
		World.block(style, role, size, cframe, parent) -> BasePart
		World.plant(style, position, scale, parent)
		World.lamp(style, position, parent, hidden?) -- no-op in unlit styles
		World.visitor(style, cframe, shirt, parent)  -- simple blocky character
		World.tag(target, text, style, height)       -- floating label
]]

local GeometryService = game:GetService("GeometryService")
local Lighting = game:GetService("Lighting")

local Styles = require(script.Parent)
type Style = Styles.Style

local World = {}

local STUDDED = { "TopSurface", "FrontSurface", "BackSurface", "LeftSurface", "RightSurface" }
local roundCache: { [string]: BasePart } = {}

function World.applyLighting(style: Style)
	for _, child in Lighting:GetChildren() do
		if child:IsA("PostEffect") or child:IsA("Atmosphere") then
			child:Destroy()
		end
	end
	for property, value in style.lighting do
		-- LightingStyle can only be set in Studio or the project file. A running
		-- game is not allowed to change it, so it must not stop the rest.
		pcall(function()
			(Lighting :: any)[property] = value
		end)
	end
	for class, properties in style.effects do
		local effect = Instance.new(class :: any) :: any
		for property, value in properties do
			effect[property] = value
		end
		effect.Parent = Lighting
	end
end

local function paint(part: BasePart, surface: Styles.Surface)
	part.Color = surface.color
	part.Material = surface.material
	part.Anchored = true
end

local function raw(shape: Enum.PartType, size: Vector3, cframe: CFrame): Part
	local part = Instance.new("Part")
	part.Shape = shape
	part.Size = size
	part.CFrame = cframe
	part.Anchored = true
	return part
end

-- A box with rounded edges, made once per size and then copied.
local function roundedBox(size: Vector3): BasePart
	local key = tostring(size)
	local cached = roundCache[key]
	if cached then
		return cached:Clone()
	end
	local r = math.min(0.8, math.min(size.X, size.Y, size.Z) * 0.35)
	local inner = size - Vector3.new(r, r, r) * 2
	local pieces: { Instance } = {
		raw(Enum.PartType.Block, Vector3.new(inner.X, size.Y, inner.Z), CFrame.identity),
		raw(Enum.PartType.Block, Vector3.new(inner.X, inner.Y, size.Z), CFrame.identity),
	}
	local base = raw(Enum.PartType.Block, Vector3.new(size.X, inner.Y, inner.Z), CFrame.identity)
	for _, a in { -1, 1 } do
		for _, b in { -1, 1 } do
			local half = inner / 2
			table.insert(pieces, raw(Enum.PartType.Cylinder, Vector3.new(inner.X, r * 2, r * 2), CFrame.new(0, a * half.Y, b * half.Z)))
			table.insert(pieces, raw(Enum.PartType.Cylinder, Vector3.new(inner.Y, r * 2, r * 2), CFrame.new(a * half.X, 0, b * half.Z) * CFrame.Angles(0, 0, math.pi / 2)))
			table.insert(pieces, raw(Enum.PartType.Cylinder, Vector3.new(inner.Z, r * 2, r * 2), CFrame.new(a * half.X, b * half.Y, 0) * CFrame.Angles(0, math.pi / 2, 0)))
			for _, c in { -1, 1 } do
				table.insert(pieces, raw(Enum.PartType.Ball, Vector3.new(r, r, r) * 2, CFrame.new(a * half.X, b * half.Y, c * half.Z)))
			end
		end
	end
	local ok, result = pcall(function()
		return GeometryService:UnionAsync(base, pieces)
	end)
	if not ok or not result[1] then
		return raw(Enum.PartType.Block, size, CFrame.identity) -- plain box beats a hole in the map
	end
	local union = result[1] :: PartOperation
	union.UsePartColor = true
	pcall(function()
		union.SmoothingAngle = 40 -- Studio only: running games may not set it
	end)
	roundCache[key] = union
	return union:Clone()
end

function World.block(style: Style, role: string, size: Vector3, cframe: CFrame, parent: Instance): BasePart
	local rounded = style.shape == "Round" and math.min(size.X, size.Y, size.Z) >= 0.5
	local part: BasePart = if rounded then roundedBox(size) else raw(Enum.PartType.Block, size, cframe)
	part.Name = role
	part.CFrame = cframe
	paint(part, style.surfaces[role])
	if style.shape == "Studs" and role ~= "glow" then
		for _, face in STUDDED do
			(part :: any)[face] = Enum.SurfaceType.Studs
		end
	end
	part.Parent = parent
	return part
end

local function pyramid(style: Style, width: number, height: number, base: CFrame, parent: Instance)
	for quarter = 0, 3 do
		local wedge = Instance.new("CornerWedgePart")
		wedge.Size = Vector3.new(width / 2, height, width / 2)
		-- The tall corner of each wedge meets in the middle.
		wedge.CFrame = base * CFrame.Angles(0, quarter * math.pi / 2, 0) * CFrame.new(-width / 4, height / 2, width / 4)
		paint(wedge, style.surfaces.leaf)
		wedge.Parent = parent
	end
end

function World.plant(style: Style, position: Vector3, scale: number, parent: Instance)
	local at = CFrame.new(position)
	if style.plant == "Cube" then
		World.block(style, "trunk", Vector3.new(2, 6, 2) * scale, at * CFrame.new(0, 3 * scale, 0), parent)
		World.block(style, "leaf", Vector3.new(8, 4, 8) * scale, at * CFrame.new(0, 7 * scale, 0), parent)
		World.block(style, "leaf", Vector3.new(5, 3, 5) * scale, at * CFrame.new(0, 10.5 * scale, 0), parent)
	elseif style.plant == "Bubble" then
		local trunk = raw(Enum.PartType.Cylinder, Vector3.new(6, 1.8, 1.8) * scale, at * CFrame.new(0, 3 * scale, 0) * CFrame.Angles(0, 0, math.pi / 2))
		paint(trunk, style.surfaces.trunk)
		trunk.Parent = parent
		for _, b in { { 0, 8, 0, 7 }, { 2.6, 6.8, 1, 5 }, { -2.6, 7, -0.6, 5.2 }, { 0.4, 10.4, 0.4, 4.6 } } do
			local ball = raw(Enum.PartType.Ball, Vector3.one * b[4] * scale, at * CFrame.new(b[1] * scale, b[2] * scale, b[3] * scale))
			paint(ball, style.surfaces.leaf)
			ball.Parent = parent
		end
	elseif style.plant == "Hedge" then
		World.block(style, "trim", Vector3.new(3.4, 2, 3.4) * scale, at * CFrame.new(0, scale, 0), parent)
		for _, b in { { 3.6, 3.8 }, { 6, 2.8 } } do
			local ball = raw(Enum.PartType.Ball, Vector3.one * b[2] * scale, at * CFrame.new(0, b[1] * scale, 0))
			paint(ball, style.surfaces.leaf)
			ball.Parent = parent
		end
	elseif style.plant == "Dead" then
		local rng = Random.new(math.floor(position.X * 7 + position.Z * 13))
		local function branch(from: CFrame, length: number, width: number, depth: number)
			local limb = raw(Enum.PartType.Cylinder, Vector3.new(length, width, width), from * CFrame.new(0, length / 2, 0) * CFrame.Angles(0, 0, math.pi / 2))
			paint(limb, style.surfaces.trunk)
			limb.Parent = parent
			if depth > 0 then
				for _ = 1, 3 do
					branch(from * CFrame.new(0, length * rng:NextNumber(0.65, 0.98), 0) * CFrame.Angles(0, rng:NextNumber(0, 6.28), 0) * CFrame.Angles(rng:NextNumber(0.5, 1.1), 0, 0), length * 0.6, width * 0.55, depth - 1)
				end
			end
		end
		branch(at, 8 * scale, 1.1 * scale, 2)
	else
		World.block(style, "trunk", Vector3.new(1.2, 3, 1.2) * scale, at * CFrame.new(0, 1.5 * scale, 0), parent)
		pyramid(style, 7 * scale, 5 * scale, at * CFrame.new(0, 2.4 * scale, 0), parent)
		pyramid(style, 5.4 * scale, 4.4 * scale, at * CFrame.new(0, 5 * scale, 0) * CFrame.Angles(0, 0.4, 0), parent)
		pyramid(style, 3.6 * scale, 3.8 * scale, at * CFrame.new(0, 7.6 * scale, 0) * CFrame.Angles(0, 0.9, 0), parent)
	end
end

function World.lamp(style: Style, position: Vector3, parent: Instance, hidden: boolean?)
	local lamp = style.lamp
	if not lamp then
		return
	end
	local bulb = raw(Enum.PartType.Ball, Vector3.one * 0.8, CFrame.new(position))
	bulb.Color = lamp.color
	bulb.Material = Enum.Material.Neon
	bulb.CastShadow = false
	bulb.Transparency = if hidden then 1 else 0
	bulb.CanCollide = not hidden
	bulb.Parent = parent
	local light = Instance.new("PointLight")
	light.Color = lamp.color
	light.Brightness = lamp.brightness
	light.Range = lamp.range
	light.Shadows = true
	light.Parent = bulb
end

function World.visitor(style: Style, cframe: CFrame, shirt: Color3, parent: Instance)
	local model = Instance.new("Model")
	model.Name = "Visitor"
	local skin, trousers = Color3.fromRGB(245, 205, 160), Color3.fromRGB(50, 60, 95)
	for _, limb in {
		{ Vector3.new(2, 2, 1), Vector3.new(0, 3, 0), shirt },
		{ Vector3.new(1, 2, 1), Vector3.new(-1.5, 3, 0), skin },
		{ Vector3.new(1, 2, 1), Vector3.new(1.5, 3, 0), skin },
		{ Vector3.new(0.96, 2, 1), Vector3.new(-0.5, 1, 0), trousers },
		{ Vector3.new(0.96, 2, 1), Vector3.new(0.5, 1, 0), trousers },
		{ Vector3.new(1.3, 1.2, 1.2), Vector3.new(0, 4.6, 0), skin },
	} :: { { any } } do
		local size: Vector3 = limb[1]
		local part: BasePart = if style.shape == "Round" then roundedBox(size) else raw(Enum.PartType.Block, size, CFrame.identity)
		part.CFrame = cframe * CFrame.new(limb[2])
		part.Color = limb[3]
		part.Material = Enum.Material.SmoothPlastic
		part.Anchored = true
		part.Parent = model
	end
	model.Parent = parent
end

function World.tag(target: BasePart, style: Style, height: number, lines: { { text: string, token: string } })
	local gui = Instance.new("BillboardGui")
	gui.Size = UDim2.fromScale(8, 0.95 * #lines)
	gui.StudsOffsetWorldSpace = Vector3.new(0, height, 0)
	gui.LightInfluence = 0
	local ui = style.ui
	for index, line in lines do
		local label = Instance.new("TextLabel")
		label.BackgroundTransparency = 1
		label.Size = UDim2.fromScale(1, 1 / #lines)
		label.Position = UDim2.fromScale(0, (index - 1) / #lines)
		label.Text = line.text
		label.TextScaled = true
		label.FontFace = ui.Font
		local value = ui[line.token]
		if typeof(value) == "ColorSequence" then
			label.TextColor3 = Color3.new(1, 1, 1)
			local gradient = Instance.new("UIGradient")
			gradient.Color = value
			gradient.Parent = label
		else
			label.TextColor3 = value
		end
		local stroke = Instance.new("UIStroke")
		stroke.Color = ui.TextStrokeColor
		stroke.Thickness = ui.TextStroke * 0.7
		stroke.Transparency = ui.TextStrokeFade
		stroke.Parent = label
		label.Parent = gui
	end
	gui.Parent = target
end

return World
