--!strict
-- HUD: shows cash and the next goal. Reads attributes the server sets.

local Players = game:GetService("Players")

local player = Players.LocalPlayer :: Player

local gui = Instance.new("ScreenGui")
gui.Name = "Hud"
gui.ResetOnSpawn = false

local label = Instance.new("TextLabel")
label.AnchorPoint = Vector2.new(0.5, 0)
label.Position = UDim2.new(0.5, 0, 0, 8)
label.Size = UDim2.new(0.9, 0, 0, 56)
label.BackgroundColor3 = Color3.fromRGB(28, 26, 23)
label.BackgroundTransparency = 0.25
label.TextColor3 = Color3.new(1, 1, 1)
label.Font = Enum.Font.GothamBold
label.TextSize = 18
label.TextWrapped = true
label.Parent = gui

local corner = Instance.new("UICorner")
corner.Parent = label

local limit = Instance.new("UISizeConstraint")
limit.MaxSize = Vector2.new(520, 56)
limit.Parent = label

local function render()
	label.Text = `${player:GetAttribute("Cash") or 0}\n{player:GetAttribute("Goal") or ""}`
end

player:GetAttributeChangedSignal("Cash"):Connect(render)
player:GetAttributeChangedSignal("Goal"):Connect(render)
render()

gui.Parent = player:WaitForChild("PlayerGui")
print("[client] hud ready")
