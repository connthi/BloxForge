--!strict
--[[
	One UI, any style. Layout lives here; every colour, font, corner and outline
	comes from the style through Roblox's UI Styling (StyleSheets).
	Public API:
		Interface.sheet(style) -> StyleSheet
		Interface.hud(style, { cash, income, goal, menu }) -> ScreenGui
		Interface.shop(style, gui, title, items)
]]

local CollectionService = game:GetService("CollectionService")

local Styles = require(script.Parent)
type Style = Styles.Style

export type Item = { name: string, rarity: string, price: string, icon: Instance? }

local Interface = {}

-- selector -> properties. "$Name" reads a token from the style.
local RULES: { { any } } = {
	{ ".Text", { FontFace = "$Font", TextColor3 = "$TextColor", BackgroundTransparency = 1, TextScaled = true } },
	{ ".Text::UIStroke", { Color = "$TextStrokeColor", Thickness = "$TextStroke", Transparency = "$TextStrokeFade" } },
	{ ".Money", { TextColor3 = "$MoneyColor" } },
	{ ".Rarity::UIGradient", { Color = "$Rarity" } },
	{ ".Panel", { BackgroundColor3 = Color3.new(1, 1, 1), BackgroundTransparency = "$PanelFade", BorderSizePixel = 0 } },
	{ ".Panel::UIGradient", { Color = "$Panel", Rotation = 90 } },
	{ ".Header", { BackgroundColor3 = Color3.new(1, 1, 1), BorderSizePixel = 0 } },
	{ ".Header::UIGradient", { Color = "$Header", Rotation = 90 } },
	{ ".Card", { BackgroundColor3 = Color3.new(1, 1, 1), BackgroundTransparency = "$CardFade", BorderSizePixel = 0 } },
	{ ".Card::UIGradient", { Color = "$Card", Rotation = 90 } },
	{ ".Face", { BackgroundColor3 = Color3.new(1, 1, 1), BorderSizePixel = 0 } },
	{ ".Buy::UIGradient", { Color = "$Buy", Rotation = 90 } },
	{ ".Menu::UIGradient", { Color = "$Menu", Rotation = 90 } },
	{ ".BuyLip", { BackgroundColor3 = "$BuyLip", BorderSizePixel = 0 } },
	{ ".MenuLip", { BackgroundColor3 = "$MenuLip", BorderSizePixel = 0 } },
	{ ".Shaped::UICorner", { CornerRadius = "$Corner" } },
	{ ".Outlined::UIStroke", { Color = "$StrokeColor", Thickness = "$Stroke", ApplyStrokeMode = Enum.ApplyStrokeMode.Border } },
}

function Interface.sheet(style: Style): StyleSheet
	local sheet = Instance.new("StyleSheet")
	sheet.Name = style.title
	for token, value in style.ui do
		sheet:SetAttribute(token, value)
	end
	for priority, entry in RULES do
		local rule = Instance.new("StyleRule")
		rule.Selector = entry[1]
		rule.Priority = priority
		rule:SetProperties(entry[2])
		rule.Parent = sheet
	end
	return sheet
end

local function make(class: string, tags: string, position: UDim2, size: UDim2, parent: Instance): any
	local object = Instance.new(class :: any) :: any
	object.Position = position
	object.Size = size
	if class == "TextButton" then
		object.Text = ""
		object.AutoButtonColor = false
	end
	for tag in string.gmatch(tags, "%S+") do
		CollectionService:AddTag(object, tag)
	end
	object.Parent = parent
	return object
end

local function text(value: string, tags: string, position: UDim2, size: UDim2, parent: Instance, align: Enum.TextXAlignment?): TextLabel
	local label = make("TextLabel", "Text " .. tags, position, size, parent)
	label.Text = value
	label.TextXAlignment = align or Enum.TextXAlignment.Center
	return label
end

-- A pressable button: a dark lip underneath and a bright face on top.
local function button(kind: string, position: UDim2, size: UDim2, parent: Instance): (TextButton, Frame)
	local lip = make("TextButton", `{kind}Lip Shaped Outlined`, position, size, parent)
	local face = make("Frame", `Face {kind} Shaped`, UDim2.new(), UDim2.new(1, 0, 1, -6), lip)
	return lip, face
end

local function icon(model: Instance?, position: UDim2, size: UDim2, parent: Instance)
	if not model then
		return
	end
	local view = Instance.new("ViewportFrame")
	view.BackgroundTransparency = 1
	view.Position = position
	view.Size = size
	view.Ambient = Color3.fromRGB(215, 215, 225)
	view.LightColor = Color3.fromRGB(255, 250, 240)
	view.LightDirection = Vector3.new(-1, -1.5, -1)
	view.ZIndex = 3
	local copy = model:Clone()
	copy.Parent = view
	local centre, extents
	if copy:IsA("Model") then
		local cf, ext = copy:GetBoundingBox()
		centre, extents = cf.Position, ext
	else
		centre, extents = (copy :: BasePart).Position, (copy :: BasePart).Size
	end
	local camera = Instance.new("Camera")
	camera.FieldOfView = 30
	camera.CFrame = CFrame.lookAt(centre + Vector3.new(0.5, 0.35, 1).Unit * extents.Magnitude * 1.75, centre)
	camera.Parent = view
	view.CurrentCamera = camera
	view.Parent = parent
end

function Interface.hud(style: Style, info: { cash: string, income: string, goal: string, menu: { { name: string, icon: Instance? } } }): ScreenGui
	local gui = Instance.new("ScreenGui")
	gui.Name = "StyleHud"
	gui.ResetOnSpawn = false
	gui.IgnoreGuiInset = true
	local sheet = Interface.sheet(style)
	sheet.Parent = gui
	local link = Instance.new("StyleLink")
	link.StyleSheet = sheet
	link.Parent = gui

	for index, entry in info.menu do
		local y = UDim2.new(0, 26, 0.5, (index - (#info.menu + 1) / 2) * 116 - 48)
		local _, face = button("Menu", y, UDim2.fromOffset(92, 96), gui)
		icon(entry.icon, UDim2.fromScale(0.12, 0.02), UDim2.fromScale(0.76, 0.76), face)
		local label = text(entry.name, "", UDim2.fromScale(0.03, 0.68), UDim2.fromScale(0.94, 0.32), face)
		label.ZIndex = 4
	end

	text(info.cash, "Money", UDim2.new(0, 28, 1, -104), UDim2.fromOffset(330, 54), gui, Enum.TextXAlignment.Left)
	text(info.income, "", UDim2.new(0, 28, 1, -52), UDim2.fromOffset(330, 28), gui, Enum.TextXAlignment.Left)

	local goal = make("Frame", "Panel Shaped Outlined", UDim2.new(0.5, -230, 0, 24), UDim2.fromOffset(460, 54), gui)
	text(info.goal, "", UDim2.fromScale(0.04, 0.22), UDim2.fromScale(0.92, 0.56), goal)
	return gui
end

function Interface.shop(_style: Style, gui: ScreenGui, title: string, items: { Item })
	local height = 92 + #items * 118
	local panel = make("Frame", "Panel Shaped Outlined", UDim2.new(1, -432, 0.5, -height / 2), UDim2.fromOffset(400, height), gui)
	local header = make("Frame", "Header Shaped Outlined", UDim2.fromOffset(0, 0), UDim2.new(1, 0, 0, 64), panel)
	text(title, "", UDim2.new(0, 20, 0.2, 0), UDim2.new(1, -110, 0.6, 0), header, Enum.TextXAlignment.Left)
	local _, close = button("Buy", UDim2.new(1, -58, 0, 9), UDim2.fromOffset(46, 46), header)
	text("X", "", UDim2.fromScale(0.15, 0.12), UDim2.fromScale(0.7, 0.76), close)

	for index, item in items do
		local card = make("Frame", "Card Shaped Outlined", UDim2.fromOffset(16, 80 + (index - 1) * 118), UDim2.new(1, -32, 0, 104), panel)
		icon(item.icon, UDim2.fromOffset(6, 6), UDim2.fromOffset(92, 92), card)
		text(item.name, "", UDim2.fromOffset(106, 12), UDim2.new(1, -118, 0, 28), card, Enum.TextXAlignment.Left)
		text(item.rarity, "Rarity", UDim2.fromOffset(106, 42), UDim2.fromOffset(72, 22), card, Enum.TextXAlignment.Left)
		local _, face = button("Buy", UDim2.new(1, -132, 1, -46), UDim2.fromOffset(120, 38), card)
		text(item.price, "", UDim2.fromScale(0.08, 0.14), UDim2.fromScale(0.84, 0.72), face)
	end
end

return Interface
