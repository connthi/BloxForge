--!strict
--[[
	Every tunable number in the game. Public API: the returned table.
	Change values here; no other file should need editing to rebalance.
]]

export type Machine = { name: string, cost: number, income: number, color: Color3 }

local Config = {
	PLOT_COUNT = 6,
	PLOT_SIZE = 40,
	PLOT_GAP = 12,
	INCOME_INTERVAL = 1, -- seconds between income ticks
	TOUCH_COOLDOWN = 0.75, -- seconds before the same pad reacts to you again

	REBIRTH_BASE_COST = 3000,
	REBIRTH_COST_GROWTH = 2, -- cost multiplier per rebirth
	REBIRTH_BONUS = 0.5, -- +50% income per rebirth

	-- Bought in order. The first is free and arrives with the plot, so income
	-- starts immediately and the first purchase lands inside 30 seconds.
	MACHINES = {
		{ name = "Dropper", cost = 0, income = 1, color = Color3.fromRGB(120, 200, 255) },
		{ name = "Conveyor", cost = 15, income = 2, color = Color3.fromRGB(130, 230, 140) },
		{ name = "Press", cost = 60, income = 6, color = Color3.fromRGB(250, 220, 100) },
		{ name = "Furnace", cost = 250, income = 20, color = Color3.fromRGB(255, 150, 90) },
		{ name = "Reactor", cost = 1000, income = 70, color = Color3.fromRGB(200, 130, 255) },
	} :: { Machine },
}

return Config
