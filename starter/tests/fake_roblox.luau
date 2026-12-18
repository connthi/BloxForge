-- Just enough of the Roblox API to run the server code outside Studio.
-- It proves the game rules, not physics, UI layout or anything visual.

local now = 0
local os = { clock = function() return now end }

local function signal()
	local handlers = {}
	return {
		Connect = function(_, fn) table.insert(handlers, fn) end,
		Fire = function(_, ...) for _, fn in handlers do fn(...) end end,
	}
end

local Object = {}
local function new(class: string): any
	local data = { ClassName = class, Name = class, _children = {}, _attributes = {}, CanTouch = true, Touched = signal() }
	return setmetatable({ _data = data }, Object)
end
Object.__index = function(self, key)
	local method = Object[key]
	if method then return method end
	local value = self._data[key]
	if value ~= nil then return value end
	for _, child in self._data._children do
		if child.Name == key then return child end
	end
	return nil
end
Object.__newindex = function(self, key, value)
	if key == "Parent" then
		local old = self._data.Parent
		if old then
			table.remove(old._data._children, table.find(old._data._children, self))
		end
		if value then table.insert(value._data._children, self) end
	end
	self._data[key] = value
end
function Object:FindFirstChild(name)
	for _, child in self._data._children do
		if child.Name == name then return child end
	end
	return nil
end
function Object:FindFirstChildOfClass(class)
	for _, child in self._data._children do
		if child.ClassName == class then return child end
	end
	return nil
end
function Object:GetChildren() return table.clone(self._data._children) end
function Object:Destroy() self.Parent = nil end
function Object:SetAttribute(name, value) self._data._attributes[name] = value end
function Object:GetAttribute(name) return self._data._attributes[name] end

local Instance = { new = new }

local vector = {}
vector.__add = function(a, b) return setmetatable({ X = a.X + b.X, Y = a.Y + b.Y, Z = a.Z + b.Z }, vector) end
local Vector3 = { new = function(x, y, z) return setmetatable({ X = x, Y = y, Z = z }, vector) end }

local function stub() return {} end
local Color3 = { new = stub, fromRGB = stub }
local UDim2 = { new = stub, fromOffset = stub, fromScale = stub }

local function enum(name: string)
	return setmetatable({ Name = name }, { __index = function(t, k)
		local item = enum(k)
		rawset(t, k, item)
		return item
	end })
end
local Enum = enum("Enum")

local threads = {}
local task = {
	wait = function() coroutine.yield() end,
	spawn = function(fn, ...)
		local thread = coroutine.create(fn)
		table.insert(threads, thread)
		assert(coroutine.resume(thread, ...))
		return thread
	end,
}

-- Advance every waiting loop by one step.
local function tick()
	now += 1
	for _, thread in threads do
		if coroutine.status(thread) == "suspended" then
			assert(coroutine.resume(thread))
		end
	end
end

local Players = { PlayerAdded = signal(), PlayerRemoving = signal(), _list = {} }
function Players:GetPlayers() return table.clone(self._list) end
function Players:GetPlayerFromCharacter(character) return character and character._data._player end

local analytics = {
	LogOnboardingFunnelStepEvent = function() end,
	LogEconomyEvent = function() end,
}
local services = {
	Players = Players,
	AnalyticsService = analytics,
	Lighting = {},
	ReplicatedStorage = { Shared = { Config = "Config" } },
}
local game = { GetService = function(_, name) return assert(services[name], "unmocked service " .. name) end }
local workspace = new("Workspace")

local function join(name: string)
	local player = new("Player")
	player.Name = name
	local character = new("Model")
	local humanoid = new("Humanoid")
	humanoid.Health = 100
	humanoid.Parent = character
	local root = new("Part")
	root.Name = "HumanoidRootPart"
	root.Position = Vector3.new(0, 500, 0)
	root.Parent = character
	player._data.Character = character
	character._data._player = player
	player._data._root = root
	player._data._humanoid = humanoid
	table.insert(Players._list, player)
	Players.PlayerAdded:Fire(player)
	return player
end

local function leave(player)
	table.remove(Players._list, table.find(Players._list, player))
	Players.PlayerRemoving:Fire(player)
end

-- Put the player on a pad without firing Touched, as if they stayed there.
local function stand(player, pad)
	player._data._root.Position = if pad then pad.Position + Vector3.new(0, 4, 0) else Vector3.new(0, 500, 0)
end

local function touch(player, pad)
	now += 1
	if pad.CanTouch then
		pad.Touched:Fire(player._data._root)
	end
end
