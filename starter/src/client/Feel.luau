--!strict
--[[
	Game feel, reusable in any project. Public API:
		Feel.spring(value, speed, damping) -> Spring      spring:kick(v) spring.target spring.value
		Feel.shake(strength)        camera shake that dies away
		Feel.punch(degrees)         quick zoom kick
		Feel.sound(name, pitch?, volume?)
		Feel.burst(position, color, count, speed?)   chunky bits that fly out and fall
		Feel.sparkle(position, color, count)
		Feel.ring(position, color, size)             shockwave on the floor
		Feel.coins(from, getTarget, count, onEach)   coins that pop out, then fly home
		Feel.popText(position, text, color, font)
		Feel.button(guiButton, face)                 squash on hover and press
	Uses only sounds and textures that ship with Roblox, so nothing has to load.
]]

local Debris = game:GetService("Debris")
local RunService = game:GetService("RunService")
local SoundService = game:GetService("SoundService")
local TweenService = game:GetService("TweenService")

local Feel = {}

export type Spring = { value: number, target: number, velocity: number, speed: number, damping: number, kick: (Spring, number) -> () }

local springs: { [any]: boolean } = setmetatable({}, { __mode = "k" }) :: any
local shakeAmount, punch = 0, 0
local rng = Random.new()

local SOUNDS = {
	tick = "rbxasset://sounds/volume_slider.ogg",
	land = "rbxasset://sounds/action_jump_land.mp3",
	whoosh = "rbxasset://sounds/action_jump.mp3",
	boom = "rbxasset://sounds/impact_explosion_03.mp3",
	splash = "rbxasset://sounds/impact_water.mp3",
	rise = "rbxasset://sounds/action_get_up.mp3",
	fall = "rbxasset://sounds/action_falling.ogg",
	step = "rbxasset://sounds/action_footsteps_plastic.mp3",
}

local bits = Instance.new("Folder")
bits.Name = "FeelBits"
bits.Parent = workspace
type Bit = { part: Part, velocity: Vector3, spin: Vector3, ends: number }
local flying: { Bit } = {}

function Feel.spring(value: number, speed: number?, damping: number?): Spring
	local spring = {
		value = value,
		target = value,
		velocity = 0,
		speed = speed or 18,
		damping = damping or 0.45,
		kick = function(self: Spring, amount: number)
			self.velocity += amount
		end,
	}
	springs[spring] = true
	return spring
end

function Feel.shake(strength: number)
	shakeAmount = math.min(1.6, math.max(shakeAmount, strength))
end

function Feel.punch(degrees: number)
	punch = degrees
end

function Feel.sound(name: string, pitch: number?, volume: number?)
	local sound = Instance.new("Sound")
	sound.SoundId = (SOUNDS :: any)[name]
	sound.PlaybackSpeed = (pitch or 1) * rng:NextNumber(0.96, 1.04)
	sound.Volume = volume or 0.5
	sound.Parent = SoundService
	sound:Play()
	Debris:AddItem(sound, 4)
end

function Feel.burst(position: Vector3, color: Color3, count: number, speed: number?)
	for _ = 1, count do
		local part = Instance.new("Part")
		part.Size = Vector3.one * rng:NextNumber(0.3, 0.85)
		part.Color = color:Lerp(Color3.new(1, 1, 1), rng:NextNumber(0, 0.35))
		part.Material = Enum.Material.SmoothPlastic
		part.Anchored, part.CanCollide, part.CanQuery, part.CanTouch, part.CastShadow = true, false, false, false, false
		part.Position = position
		part.Parent = bits
		local out = rng:NextUnitVector() * (speed or 22) * rng:NextNumber(0.5, 1)
		table.insert(flying, { part = part, velocity = Vector3.new(out.X, math.abs(out.Y) + 14, out.Z), spin = rng:NextUnitVector() * 8, ends = os.clock() + rng:NextNumber(0.7, 1.2) })
	end
end

local function emitterAt(position: Vector3, life: number): (Part, ParticleEmitter)
	local holder = Instance.new("Part")
	holder.Size = Vector3.one
	holder.Transparency = 1
	holder.Anchored, holder.CanCollide, holder.CanQuery, holder.CanTouch = true, false, false, false
	holder.Position = position
	local emitter = Instance.new("ParticleEmitter")
	emitter.Enabled = false
	emitter.Parent = holder
	holder.Parent = bits
	Debris:AddItem(holder, life)
	return holder, emitter
end

function Feel.sparkle(position: Vector3, color: Color3, count: number)
	local _, emitter = emitterAt(position, 2)
	emitter.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	emitter.Color = ColorSequence.new(color)
	emitter.LightEmission = 0.8
	emitter.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.9), NumberSequenceKeypoint.new(1, 0) })
	emitter.Speed = NumberRange.new(8, 18)
	emitter.SpreadAngle = Vector2.new(180, 180)
	emitter.Lifetime = NumberRange.new(0.5, 1.1)
	emitter.Acceleration = Vector3.new(0, -14, 0)
	emitter:Emit(count)
end

function Feel.ring(position: Vector3, color: Color3, size: number)
	local ring = Instance.new("Part")
	ring.Shape = Enum.PartType.Cylinder
	ring.Material = Enum.Material.Neon
	ring.Color = color
	ring.Anchored, ring.CanCollide, ring.CanQuery, ring.CanTouch, ring.CastShadow = true, false, false, false, false
	ring.Size = Vector3.new(0.2, 1, 1)
	ring.CFrame = CFrame.new(position) * CFrame.Angles(0, 0, math.pi / 2)
	ring.Transparency = 0.25
	ring.Parent = bits
	TweenService:Create(ring, TweenInfo.new(0.45, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { Size = Vector3.new(0.05, size, size), Transparency = 1 }):Play()
	Debris:AddItem(ring, 0.5)
end

function Feel.coins(from: Vector3, getTarget: () -> Vector3?, count: number, onEach: (number, number) -> ())
	for index = 1, count do
		task.delay((index - 1) * 0.035, function()
			local coin = Instance.new("Part")
			coin.Shape = Enum.PartType.Cylinder
			coin.Size = Vector3.new(0.25, 1.1, 1.1)
			coin.Color = Color3.fromRGB(255, 205, 50)
			coin.Material = Enum.Material.Neon
			coin.Anchored, coin.CanCollide, coin.CanQuery, coin.CanTouch, coin.CastShadow = true, false, false, false, false
			coin.Parent = bits
			local out = rng:NextUnitVector()
			local peak = from + Vector3.new(out.X * 5, rng:NextNumber(4, 8), out.Z * 5)
			local start, last = os.clock(), from
			local connection: RBXScriptConnection
			connection = RunService.RenderStepped:Connect(function()
				local t = os.clock() - start
				local position
				if t < 0.32 then
					local k = 1 - (1 - t / 0.32) ^ 2
					position = from:Lerp(peak, k)
					last = position
				else
					local target = getTarget()
					local k = math.min(1, (t - 0.32) / 0.3)
					position = if target then last:Lerp(target, k * k) else last
					if k >= 1 then
						connection:Disconnect()
						coin:Destroy()
						onEach(index, count)
						return
					end
				end
				coin.CFrame = CFrame.new(position) * CFrame.Angles(t * 9, t * 13, 0)
			end)
		end)
	end
end

function Feel.popText(position: Vector3, text: string, color: Color3, font: Font)
	local holder = emitterAt(position, 1.5)
	local gui = Instance.new("BillboardGui")
	gui.Size = UDim2.fromScale(9, 2.4)
	gui.AlwaysOnTop = true
	gui.LightInfluence = 0
	local label = Instance.new("TextLabel")
	label.Size = UDim2.fromScale(1, 1)
	label.BackgroundTransparency = 1
	label.Text = text
	label.TextScaled = true
	label.TextColor3 = color
	label.FontFace = font
	label.Parent = gui
	local stroke = Instance.new("UIStroke")
	stroke.Thickness = 3
	stroke.Parent = label
	local scale = Instance.new("UIScale")
	scale.Scale = 0.2
	scale.Parent = label
	gui.Parent = holder
	TweenService:Create(scale, TweenInfo.new(0.25, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Scale = 1 }):Play()
	TweenService:Create(gui, TweenInfo.new(1.1, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { StudsOffset = Vector3.new(0, 4.5, 0) }):Play()
	task.delay(0.75, function()
		TweenService:Create(label, TweenInfo.new(0.35), { TextTransparency = 1 }):Play()
		TweenService:Create(stroke, TweenInfo.new(0.35), { Transparency = 1 }):Play()
	end)
end

function Feel.button(button: GuiButton, face: GuiObject)
	local scale = Instance.new("UIScale")
	scale.Parent = button
	local spring = Feel.spring(1, 26, 0.4)
	local rest = face.Position
	RunService.RenderStepped:Connect(function()
		scale.Scale = math.max(0.6, spring.value)
	end)
	button.MouseEnter:Connect(function()
		spring.target = 1.07
		Feel.sound("tick", 1.8, 0.15)
	end)
	button.MouseLeave:Connect(function()
		spring.target = 1
		face.Position = rest
	end)
	button.MouseButton1Down:Connect(function()
		spring.target = 0.92
		face.Position = rest + UDim2.fromOffset(0, 5)
		Feel.sound("tick", 1.2, 0.35)
	end)
	button.MouseButton1Up:Connect(function()
		spring.target = 1.07
		spring:kick(2)
		face.Position = rest
	end)
end

RunService.RenderStepped:Connect(function(delta)
	delta = math.min(delta, 1 / 20)
	for spring in springs do
		local s = spring :: Spring
		local force = (s.target - s.value) * s.speed * s.speed - 2 * s.damping * s.speed * s.velocity
		s.velocity += force * delta
		s.value += s.velocity * delta
	end
	for index = #flying, 1, -1 do
		local bit = flying[index]
		if os.clock() > bit.ends then
			bit.part:Destroy()
			table.remove(flying, index)
		else
			bit.velocity -= Vector3.new(0, 70, 0) * delta
			local position = bit.part.Position + bit.velocity * delta
			if position.Y < 1.4 and bit.velocity.Y < 0 then
				bit.velocity = Vector3.new(bit.velocity.X * 0.6, -bit.velocity.Y * 0.45, bit.velocity.Z * 0.6)
				position = Vector3.new(position.X, 1.4, position.Z)
			end
			bit.part.CFrame = CFrame.new(position) * bit.part.CFrame.Rotation * CFrame.Angles(bit.spin.X * delta, bit.spin.Y * delta, bit.spin.Z * delta)
		end
	end
end)

local baseFov = 70
RunService:BindToRenderStep("FeelCamera", Enum.RenderPriority.Camera.Value + 1, function(delta)
	local camera = workspace.CurrentCamera
	if shakeAmount > 0.005 then
		local t = os.clock() * 28
		local s = shakeAmount * shakeAmount
		camera.CFrame *= CFrame.new(math.noise(t, 1) * s, math.noise(t, 2) * s, 0) * CFrame.Angles(0, 0, math.noise(t, 3) * s * 0.06)
		shakeAmount *= math.exp(-delta * 5)
	end
	punch *= math.exp(-delta * 9)
	camera.FieldOfView = baseFov - punch
end)

function Feel.setFov(value: number)
	baseFov = value
end

return Feel
