--!strict
--[[
	Art styles as data. One entry holds everything that makes a style: how parts
	are shaped, their colours and materials, the lighting, and the UI tokens.
	Public API:
		Styles.Studs, Styles.Toy, Styles.Cinematic, Styles.Horror, Styles.LowPoly
		Styles[name].meshPrompt  -- append to any generate_mesh prompt

	Add a style by copying an entry. World and Interface need no changes.
]]

export type Surface = { color: Color3, material: Enum.Material }
export type Style = {
	title: string,
	shape: "Studs" | "Round" | "Plain" | "Facet",
	plant: "Cube" | "Bubble" | "Hedge" | "Dead" | "Pine",
	meshPrompt: string,
	surfaces: { [string]: Surface },
	lighting: { [string]: any },
	effects: { [string]: { [string]: any } },
	lamp: { color: Color3, brightness: number, range: number }?,
	ui: { [string]: any },
}

local M = Enum.Material
local rgb = Color3.fromRGB

local function surface(r: number, g: number, b: number, material: Enum.Material?): Surface
	return { color = rgb(r, g, b), material = material or M.SmoothPlastic }
end

local function fade(top: Color3, bottom: Color3): ColorSequence
	return ColorSequence.new(top, bottom)
end

-- The glossy look of simulator UI: a light half and a darker half with a hard edge.
local function gloss(top: Color3, bottom: Color3): ColorSequence
	return ColorSequence.new({
		ColorSequenceKeypoint.new(0, top),
		ColorSequenceKeypoint.new(0.48, top),
		ColorSequenceKeypoint.new(0.5, bottom),
		ColorSequenceKeypoint.new(1, bottom),
	})
end

local Styles: { [string]: Style } = {
	Studs = {
		title = "Bright studs",
		shape = "Studs",
		plant = "Cube",
		meshPrompt = "blocky chunky toy brick style, flat bright saturated colors, no texture detail",
		surfaces = {
			ground = surface(70, 200, 75, M.Plastic),
			floor = surface(235, 235, 240, M.Plastic),
			floorAlt = surface(190, 195, 205, M.Plastic),
			path = surface(215, 50, 50, M.Plastic),
			wall = surface(150, 95, 60, M.Plastic),
			trim = surface(255, 200, 40, M.Plastic),
			pedestal = surface(60, 130, 245, M.Plastic),
			leaf = surface(50, 170, 60, M.Plastic),
			trunk = surface(125, 75, 45, M.Plastic),
			glow = surface(190, 70, 255, M.Neon),
		},
		lighting = {
			LightingStyle = Enum.LightingStyle.Soft,
			ClockTime = 13.5,
			Brightness = 2.4,
			Ambient = rgb(140, 140, 150),
			OutdoorAmbient = rgb(150, 150, 160),
			EnvironmentDiffuseScale = 0.3,
			EnvironmentSpecularScale = 0,
			ShadowSoftness = 0.1,
		},
		effects = {
			Atmosphere = { Density = 0.18, Offset = 0.2, Color = rgb(190, 225, 255), Decay = rgb(120, 180, 255), Haze = 0, Glare = 0 },
			ColorCorrectionEffect = { Saturation = 0.2, Contrast = 0.06, Brightness = 0.02 },
		},
		ui = {
			Font = Font.fromEnum(Enum.Font.FredokaOne),
			Corner = UDim.new(0, 12),
			Stroke = 4,
			StrokeColor = rgb(0, 0, 0),
			TextColor = rgb(255, 255, 255),
			TextStroke = 3,
			TextStrokeColor = rgb(0, 0, 0),
			TextStrokeFade = 0,
			MoneyColor = rgb(95, 255, 95),
			Panel = fade(rgb(70, 175, 255), rgb(35, 115, 235)),
			PanelFade = 0,
			Header = gloss(rgb(255, 85, 85), rgb(225, 45, 45)),
			Card = fade(rgb(255, 255, 255), rgb(205, 225, 255)),
			CardFade = 0,
			Buy = gloss(rgb(110, 240, 90), rgb(60, 205, 55)),
			BuyLip = rgb(25, 125, 30),
			Menu = gloss(rgb(255, 215, 70), rgb(250, 175, 30)),
			MenuLip = rgb(175, 100, 10),
			Rarity = ColorSequence.new({
				ColorSequenceKeypoint.new(0, rgb(255, 80, 80)),
				ColorSequenceKeypoint.new(0.25, rgb(255, 220, 60)),
				ColorSequenceKeypoint.new(0.5, rgb(90, 255, 110)),
				ColorSequenceKeypoint.new(0.75, rgb(80, 180, 255)),
				ColorSequenceKeypoint.new(1, rgb(220, 90, 255)),
			}),
		},
	},

	Toy = {
		title = "Soft toy",
		shape = "Round",
		plant = "Bubble",
		meshPrompt = "cute soft rounded vinyl toy style, smooth plastic, candy colors, big eyes, simple shapes",
		surfaces = {
			ground = surface(150, 225, 130),
			floor = surface(255, 240, 225),
			floorAlt = surface(255, 222, 205),
			path = surface(255, 225, 160),
			wall = surface(180, 160, 255),
			trim = surface(255, 255, 255),
			pedestal = surface(255, 150, 190),
			leaf = surface(105, 205, 140),
			trunk = surface(190, 130, 100),
			glow = surface(120, 240, 255, M.Neon),
		},
		lighting = {
			LightingStyle = Enum.LightingStyle.Soft,
			ClockTime = 14.5,
			Brightness = 2.2,
			Ambient = rgb(165, 150, 175),
			OutdoorAmbient = rgb(175, 165, 190),
			EnvironmentDiffuseScale = 0.6,
			EnvironmentSpecularScale = 0.25,
			ShadowSoftness = 0.6,
		},
		effects = {
			Atmosphere = { Density = 0.26, Offset = 0.1, Color = rgb(255, 225, 240), Decay = rgb(170, 200, 255), Haze = 0.6, Glare = 0 },
			ColorCorrectionEffect = { Saturation = 0.12, Contrast = 0.02, TintColor = rgb(255, 250, 252) },
			BloomEffect = { Intensity = 0.35, Size = 24, Threshold = 1.6 },
		},
		ui = {
			Font = Font.fromEnum(Enum.Font.FredokaOne),
			Corner = UDim.new(0, 22),
			Stroke = 3,
			StrokeColor = rgb(80, 60, 125),
			TextColor = rgb(255, 255, 255),
			TextStroke = 2.5,
			TextStrokeColor = rgb(80, 60, 125),
			TextStrokeFade = 0,
			MoneyColor = rgb(255, 225, 110),
			Panel = fade(rgb(255, 255, 255), rgb(235, 228, 255)),
			PanelFade = 0,
			Header = fade(rgb(255, 165, 205), rgb(255, 125, 180)),
			Card = fade(rgb(255, 246, 250), rgb(255, 225, 238)),
			CardFade = 0,
			Buy = fade(rgb(135, 230, 175), rgb(85, 205, 145)),
			BuyLip = rgb(50, 150, 105),
			Menu = fade(rgb(185, 165, 255), rgb(150, 125, 245)),
			MenuLip = rgb(105, 80, 195),
			Rarity = fade(rgb(255, 235, 140), rgb(255, 175, 90)),
		},
	},

	Cinematic = {
		title = "Warm cinematic",
		shape = "Plain",
		plant = "Hedge",
		meshPrompt = "realistic weathered material, detailed PBR textures, subtle wear, museum quality",
		surfaces = {
			ground = surface(92, 104, 72, M.Grass),
			floor = surface(140, 104, 76, M.WoodPlanks),
			floorAlt = surface(122, 90, 66, M.WoodPlanks),
			path = surface(115, 105, 95, M.Cobblestone),
			wall = surface(142, 92, 78, M.Brick),
			trim = surface(92, 66, 48, M.Wood),
			pedestal = surface(165, 160, 150, M.Marble),
			leaf = surface(50, 75, 40, M.Grass),
			trunk = surface(80, 55, 40, M.Wood),
			glow = surface(255, 185, 95, M.Neon),
		},
		lighting = {
			LightingStyle = Enum.LightingStyle.Realistic,
			ClockTime = 17.35,
			Brightness = 2,
			Ambient = rgb(78, 72, 84),
			OutdoorAmbient = rgb(104, 100, 122),
			EnvironmentDiffuseScale = 1,
			EnvironmentSpecularScale = 1,
			ShadowSoftness = 0.3,
		},
		effects = {
			Atmosphere = { Density = 0.3, Offset = 0.15, Color = rgb(226, 196, 168), Decay = rgb(128, 108, 128), Haze = 1.4, Glare = 0.3 },
			ColorCorrectionEffect = { Saturation = -0.12, Contrast = 0.08, TintColor = rgb(255, 240, 222) },
			BloomEffect = { Intensity = 0.4, Size = 28, Threshold = 1.6 },
			SunRaysEffect = { Intensity = 0.08, Spread = 0.6 },
		},
		lamp = { color = rgb(255, 205, 150), brightness = 1.1, range = 22 },
		ui = {
			Font = Font.fromEnum(Enum.Font.BuilderSansBold),
			Corner = UDim.new(0, 8),
			Stroke = 1,
			StrokeColor = rgb(255, 225, 185),
			TextColor = rgb(255, 246, 232),
			TextStroke = 1,
			TextStrokeColor = rgb(20, 14, 10),
			TextStrokeFade = 0.6,
			MoneyColor = rgb(255, 205, 125),
			Panel = fade(rgb(48, 38, 32), rgb(26, 20, 18)),
			PanelFade = 0.12,
			Header = fade(rgb(84, 62, 46), rgb(62, 45, 34)),
			Card = fade(rgb(78, 63, 53), rgb(58, 46, 39)),
			CardFade = 0.1,
			Buy = fade(rgb(225, 150, 65), rgb(195, 120, 45)),
			BuyLip = rgb(120, 70, 25),
			Menu = fade(rgb(66, 52, 44), rgb(44, 34, 29)),
			MenuLip = rgb(20, 15, 12),
			Rarity = fade(rgb(255, 225, 150), rgb(230, 160, 75)),
		},
	},

	Horror = {
		title = "Dark survival",
		shape = "Plain",
		plant = "Dead",
		meshPrompt = "creepy dark cracked stone, hollow staring eyes, unsettling proportions, desaturated",
		surfaces = {
			ground = surface(58, 66, 54, M.Grass),
			floor = surface(92, 90, 90, M.Concrete),
			floorAlt = surface(76, 74, 76, M.Concrete),
			path = surface(78, 70, 64, M.Ground),
			wall = surface(88, 84, 84, M.Concrete),
			trim = surface(66, 52, 46, M.Wood),
			pedestal = surface(70, 70, 78, M.Slate),
			leaf = surface(30, 28, 26, M.Wood),
			trunk = surface(60, 54, 50, M.Wood),
			glow = surface(255, 45, 35, M.Neon),
		},
		lighting = {
			LightingStyle = Enum.LightingStyle.Realistic,
			ClockTime = 1.5,
			Brightness = 1,
			Ambient = rgb(44, 48, 62),
			OutdoorAmbient = rgb(62, 72, 98),
			EnvironmentDiffuseScale = 0.4,
			EnvironmentSpecularScale = 0.3,
			ShadowSoftness = 0.2,
		},
		effects = {
			Atmosphere = { Density = 0.42, Offset = 0.25, Color = rgb(62, 74, 98), Decay = rgb(28, 34, 48), Haze = 2.2, Glare = 0 },
			ColorCorrectionEffect = { Saturation = -0.35, Contrast = 0.1, TintColor = rgb(235, 240, 255) },
			BloomEffect = { Intensity = 0.8, Size = 30, Threshold = 1 },
		},
		lamp = { color = rgb(255, 225, 170), brightness = 2.2, range = 22 },
		ui = {
			Font = Font.fromEnum(Enum.Font.SpecialElite),
			Corner = UDim.new(0, 2),
			Stroke = 1.5,
			StrokeColor = rgb(150, 145, 138),
			TextColor = rgb(228, 222, 210),
			TextStroke = 1,
			TextStrokeColor = rgb(0, 0, 0),
			TextStrokeFade = 0.3,
			MoneyColor = rgb(228, 222, 210),
			Panel = fade(rgb(18, 17, 17), rgb(8, 8, 8)),
			PanelFade = 0.15,
			Header = fade(rgb(110, 18, 16), rgb(72, 10, 10)),
			Card = fade(rgb(36, 34, 33), rgb(24, 23, 22)),
			CardFade = 0.1,
			Buy = fade(rgb(150, 28, 24), rgb(112, 18, 16)),
			BuyLip = rgb(55, 8, 8),
			Menu = fade(rgb(34, 32, 31), rgb(20, 19, 19)),
			MenuLip = rgb(0, 0, 0),
			Rarity = fade(rgb(255, 90, 75), rgb(205, 35, 30)),
		},
	},

	LowPoly = {
		title = "Low poly",
		shape = "Facet",
		plant = "Pine",
		meshPrompt = "low poly faceted flat shaded style, few triangles, muted solid colors",
		surfaces = {
			ground = surface(128, 168, 98),
			floor = surface(214, 200, 172),
			floorAlt = surface(198, 182, 152),
			path = surface(206, 180, 136),
			wall = surface(160, 148, 138),
			trim = surface(118, 84, 62),
			pedestal = surface(146, 152, 160),
			leaf = surface(72, 122, 88),
			trunk = surface(112, 80, 60),
			glow = surface(120, 225, 205, M.Neon),
		},
		lighting = {
			LightingStyle = Enum.LightingStyle.Realistic,
			ClockTime = 16.2,
			Brightness = 2.6,
			Ambient = rgb(95, 100, 125),
			OutdoorAmbient = rgb(118, 125, 150),
			EnvironmentDiffuseScale = 0.5,
			EnvironmentSpecularScale = 0,
			ShadowSoftness = 0.15,
		},
		effects = {
			Atmosphere = { Density = 0.33, Offset = 0.15, Color = rgb(215, 222, 225), Decay = rgb(140, 165, 190), Haze = 1.4, Glare = 0.1 },
			ColorCorrectionEffect = { Saturation = -0.02, Contrast = 0.06, TintColor = rgb(255, 248, 236) },
		},
		ui = {
			Font = Font.fromEnum(Enum.Font.BuilderSansExtraBold),
			Corner = UDim.new(0, 6),
			Stroke = 2,
			StrokeColor = rgb(74, 58, 48),
			TextColor = rgb(255, 250, 238),
			TextStroke = 1.5,
			TextStrokeColor = rgb(74, 58, 48),
			TextStrokeFade = 0,
			MoneyColor = rgb(255, 224, 130),
			Panel = fade(rgb(240, 228, 202), rgb(228, 212, 180)),
			PanelFade = 0,
			Header = fade(rgb(84, 136, 140), rgb(70, 118, 124)),
			Card = fade(rgb(216, 198, 164), rgb(204, 184, 148)),
			CardFade = 0,
			Buy = fade(rgb(128, 168, 92), rgb(108, 148, 76)),
			BuyLip = rgb(74, 106, 50),
			Menu = fade(rgb(206, 138, 84), rgb(188, 118, 68)),
			MenuLip = rgb(132, 78, 42),
			Rarity = fade(rgb(255, 236, 160), rgb(240, 196, 96)),
		},
	},
}

return Styles
