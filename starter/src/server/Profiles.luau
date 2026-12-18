--!strict
--[[
	Player progress. Public API:
		Profiles.load(player) -> Profile
		Profiles.release(player)

	IN MEMORY ONLY: progress is lost when the player leaves. Before you publish,
	replace the body of this module with ProfileStore (prompt P09). Nothing else
	needs to change, because this is the only file that knows where data lives.
]]

export type Profile = { cash: number, rebirths: number }

local Profiles = {}
local active: { [Player]: Profile } = {}

function Profiles.load(player: Player): Profile
	local profile = active[player]
	if not profile then
		profile = { cash = 0, rebirths = 0 }
		active[player] = profile
	end
	return profile :: Profile
end

function Profiles.release(player: Player)
	active[player] = nil
end

return Profiles
