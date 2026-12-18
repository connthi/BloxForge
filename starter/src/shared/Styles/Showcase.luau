--!strict
--[[
	The same small museum in any style, for comparing looks side by side.
	Demo only: delete this file from a real game. Public API:
		Showcase.build(styleName, heroModel?) -> Folder
]]

local StarterGui = game:GetService("StarterGui")

local Styles = require(script.Parent)
local World = require(script.Parent.World)
local Interface = require(script.Parent.Interface)

local Showcase = {}

local function gem(style: Styles.Style, at: CFrame, parent: Instance): Model
	local model = Instance.new("Model")
	model.Name = "Gem"
	for _, shard in { { 0, 0, 1.3, 3.6 }, { 1, -0.6, 0.9, 2.4 }, { -1, -0.7, 0.9, 2 }, { 0.2, -0.9, 0.8, 1.6 } } do
		local part = World.block(style, "glow", Vector3.new(shard[3], shard[4], shard[3]), at * CFrame.new(shard[1], shard[2], 0) * CFrame.Angles(0, 0.7, -shard[1] * 0.4), model)
		part.Transparency = 0.05
	end
	model.Parent = parent
	return model
end

local function urn(style: Styles.Style, at: CFrame, parent: Instance): Model
	local model = Instance.new("Model")
	model.Name = "Urn"
	for _, ring in { { -1.4, 1.2, 0.6 }, { -0.4, 2.4, 1.6 }, { 0.8, 1.6, 0.9 }, { 1.5, 2.1, 0.5 } } do
		World.block(style, "trim", Vector3.new(ring[2], ring[3], ring[2]), at * CFrame.new(0, ring[1], 0), model)
	end
	World.block(style, "glow", Vector3.new(1.3, 0.5, 1.3), at * CFrame.new(0, 1.8, 0), model)
	model.Parent = parent
	return model
end

local function idol(style: Styles.Style): Model
	local model = Instance.new("Model")
	model.Name = "Idol"
	local function add(role: string, w: number, h: number, d: number, x: number, y: number, z: number)
		World.block(style, role, Vector3.new(w, h, d), CFrame.new(x, y, z), model)
	end
	add("pedestal", 4, 5, 3, 0, 2.5, 0)
	add("trim", 4.6, 0.9, 3.4, 0, 3.9, 0.1)
	add("trim", 3, 1.2, 2.4, 0, 5.4, 0)
	add("trim", 1, 1.6, 0.9, 0, 2.9, 1.7)
	for _, side in { -1, 1 } do
		add("glow", 0.9, 0.7, 0.5, side * 1.05, 3.1, 1.45)
		add("trim", 0.8, 2, 1.2, side * 2.3, 2.6, 0)
	end
	add("glow", 2.9, 0.9, 0.5, 0, 1.2, 1.4)
	for tooth = -2, 2 do
		add("floor", 0.42, 0.9, 0.6, tooth * 0.6, 1.2, 1.45)
	end
	return model
end

local function gift(style: Styles.Style): Model
	local model = Instance.new("Model")
	World.block(style, "path", Vector3.new(3, 2.4, 3), CFrame.new(0, 0, 0), model)
	World.block(style, "trim", Vector3.new(3.4, 0.8, 3.4), CFrame.new(0, 1.5, 0), model)
	World.block(style, "trim", Vector3.new(0.7, 2.5, 3.1), CFrame.new(0, 0, 0), model)
	return model
end

local function crown(style: Styles.Style): Model
	local model = Instance.new("Model")
	World.block(style, "trim", Vector3.new(3.6, 1.2, 1), CFrame.new(0, -0.6, 0), model)
	for index, x in { -1.4, 0, 1.4 } do
		World.block(style, "trim", Vector3.new(0.8, if index == 2 then 2.6 else 2, 1), CFrame.new(x, 0.7, 0), model)
	end
	World.block(style, "glow", Vector3.new(0.8, 0.8, 0.4), CFrame.new(0, -0.6, 0.6), model)
	return model
end

function Showcase.build(name: string, hero: Instance?): Folder
	local style = Styles[name]
	World.applyLighting(style)
	local old = workspace:FindFirstChild("Showcase")
	if old then
		old:Destroy()
	end
	local oldGui = StarterGui:FindFirstChild("StyleHud")
	if oldGui then
		oldGui:Destroy()
	end
	local folder = Instance.new("Folder")
	folder.Name = "Showcase"
	local function block(role: string, size: Vector3, position: Vector3): BasePart
		return World.block(style, role, size, CFrame.new(position), folder)
	end

	block("ground", Vector3.new(400, 2, 400), Vector3.new(0, -1, 0))
	for x = -2, 2 do
		for z = -1, 1 do
			block(if (x + z) % 2 == 0 then "floor" else "floorAlt", Vector3.new(10, 1, 10), Vector3.new(x * 10, 0.5, z * 10 - 4))
		end
	end
	block("path", Vector3.new(10, 0.6, 30), Vector3.new(0, 0.3, 26))

	-- Back wall, columns, sign
	block("wall", Vector3.new(50, 16, 2), Vector3.new(0, 9, -19))
	for _, x in { -25, -8.5, 8.5, 25 } do
		block("trim", Vector3.new(3, 18, 3), Vector3.new(x, 10, -18))
	end
	block("trim", Vector3.new(54, 2, 4), Vector3.new(0, 18, -18))
	local board = block("pedestal", Vector3.new(26, 5, 1), Vector3.new(0, 21.5, -17))
	local sign = Instance.new("SurfaceGui")
	sign.Face = Enum.NormalId.Back
	sign.CanvasSize = Vector2.new(540, 104)
	sign.LightInfluence = 0
	local label = Instance.new("TextLabel")
	label.Size = UDim2.fromScale(1, 1)
	label.BackgroundTransparency = 1
	label.FontFace = style.ui.Font
	label.Text = "CURSED MUSEUM"
	label.TextScaled = true
	label.TextColor3 = style.ui.MoneyColor
	local outline = Instance.new("UIStroke")
	outline.Color = style.ui.TextStrokeColor
	outline.Thickness = style.ui.TextStroke * 1.5
	outline.Parent = label
	label.Parent = sign
	sign.Parent = board

	-- Exhibits
	local shown: { Instance } = {}
	for index, x in { -16.5, 0, 16.5 } do
		local tall = if index == 2 then 4 else 3
		block("trim", Vector3.new(7, 1, 7), Vector3.new(x, 1.5, -9))
		local stand = block("pedestal", Vector3.new(5, tall, 5), Vector3.new(x, 2 + tall / 2, -9))
		local top = CFrame.new(x, 2 + tall, -9)
		local lines
		if index == 2 then
			local statue = (if hero then hero:Clone() else idol(style)) :: any
			local _, extents = statue:GetBoundingBox()
			statue:ScaleTo(statue:GetScale() * 6.5 / extents.Y)
			local box = statue:GetBoundingBox()
			statue:PivotTo(statue:GetPivot() + (top * CFrame.new(0, 3.25, 0)).Position - box.Position)
			for _, part in statue:GetDescendants() do
				if part:IsA("BasePart") then
					part.Anchored = true
				end
			end
			statue.Parent = folder
			table.insert(shown, statue)
			lines = { { text = "Grinning Idol", token = "TextColor" }, { text = "SECRET", token = "Rarity" }, { text = "$450/s", token = "MoneyColor" } }
		elseif index == 1 then
			table.insert(shown, urn(style, top * CFrame.new(0, 1.9, 0), folder))
			lines = { { text = "Whispering Urn", token = "TextColor" }, { text = "$25/s", token = "MoneyColor" } }
		else
			table.insert(shown, gem(style, top * CFrame.new(0, 2, 0), folder))
			lines = { { text = "Hex Crystal", token = "TextColor" }, { text = "$90/s", token = "MoneyColor" } }
		end
		World.tag(stand, style, tall / 2 + (if index == 2 then 8.6 else 5.8), lines)
		World.lamp(style, Vector3.new(x + 5.5, 14.5, -15.5), folder)
		World.lamp(style, Vector3.new(x, 13, 0), folder, true)
	end

	for _, spot in { { -36, -10, 1.3 }, { 37, -12, 1.4 }, { -33, 14, 1 }, { 34, 12, 1.1 }, { -52, -30, 1.6 }, { 54, -34, 1.7 }, { -17, 20, 0.7 }, { 17, 20, 0.7 } } do
		World.plant(style, Vector3.new(spot[1], 0, spot[2]), spot[3], folder)
	end
	for _, x in { -8, 8 } do
		World.lamp(style, Vector3.new(x, 6, 16), folder)
		if style.lamp then
			block("trim", Vector3.new(0.6, 6, 0.6), Vector3.new(x, 3, 16))
		end
	end
	World.visitor(style, CFrame.new(-5, 1, 2) * CFrame.Angles(0, 0.3, 0), Color3.fromRGB(230, 80, 70), folder)
	World.visitor(style, CFrame.new(6, 1, 4) * CFrame.Angles(0, -0.4, 0), Color3.fromRGB(60, 150, 235), folder)
	World.visitor(style, CFrame.new(2, 0.6, 18), Color3.fromRGB(250, 190, 60), folder)
	folder.Parent = workspace

	local gui = Interface.hud(style, {
		cash = "$12,480",
		income = "+$565/s",
		goal = "Next exhibit: Haunted Mirror $15K",
		menu = { { name = "Shop", icon = gift(style) }, { name = "Index", icon = shown[3] }, { name = "Rebirth", icon = crown(style) } },
	})
	Interface.shop(style, gui, "Exhibits", {
		{ name = "Grinning Idol", rarity = "Secret", price = "$45K", icon = shown[2] },
		{ name = "Hex Crystal", rarity = "Epic", price = "$9K", icon = shown[3] },
		{ name = "Whispering Urn", rarity = "Rare", price = "$2.5K", icon = shown[1] },
	})
	gui.Parent = StarterGui
	return folder
end

return Showcase
