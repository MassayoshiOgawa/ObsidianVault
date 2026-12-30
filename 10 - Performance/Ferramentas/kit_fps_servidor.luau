-- Vai em ServerScriptService/TEMP_SERVIDOR (Script). TEMPORÁRIO: apagar no fim. Argumentos: ver a nota do kit.
-- TEMPORÁRIO (medição de fps): só age quando o teste é aberto com StudioTestService { Medir = true }. Apagar do lugar no fim.
local RS = game.ReplicatedStorage
if not game:GetService("RunService"):IsStudio() then return end
local ok, args = pcall(function() return game:GetService("StudioTestService"):GetTestArgs() end)
if not ok or type(args) ~= "table" or not args.Medir then return end
-- Sem = { "HiddenGround" }: tira módulos do otimizador; Antes = true: põe de volta tudo o que tem cópia *_D271_before (atributo Alvo = caminho)
local function acha(caminho) local at = game for nome in caminho:gmatch("[^/]+") do at = at and at:FindFirstChild(nome) end return at end
for _, nome in args.Sem or {} do local m = RS.Optimization.Modules:FindFirstChild(nome) if m then m.Name = "TEMP_" .. nome m.Parent = RS end end
-- Troca = { CombatClient = "TEMP_CombatClient" }: usa a cópia de ServerStorage no lugar do script do jogador
for nome, copia in args.Troca or {} do
	local x = game.StarterPlayer.StarterPlayerScripts:FindFirstChild(nome)
	local n = game.ServerStorage[copia]:Clone() n.Name = nome n.Enabled = true
	if x then x:Destroy() end n.Parent = game.StarterPlayer.StarterPlayerScripts
end
-- MapaAntigo = true: a ilha de antes do poço (D-255). SemLocais = { "SkyClouds" }: tira LocalScripts do jogador
if args.MapaAntigo then local novo = game.ServerStorage.MapIsland_BeforePit_D255:Clone() workspace.MapIsland:Destroy() novo.Name = "MapIsland" novo.Parent = workspace end
for _, nome in args.SemLocais or {} do
	local x = game.StarterPlayer.StarterPlayerScripts:FindFirstChild(nome) if x then x:Destroy() end
	for _, pl in game:GetService("Players"):GetPlayers() do local y = pl:FindFirstChild("PlayerScripts") and pl.PlayerScripts:FindFirstChild(nome) if y then y:Destroy() end end
end
if args.Antes then
	for _, c in game.ServerStorage.OldTemplates_Backup:GetChildren() do
		local alvo = c.Name:find("_D271_before$") and c:GetAttribute("Alvo")
		local x = alvo and acha(alvo)
		if x then local n = c:Clone() n.Name = x.Name if n:IsA("BaseScript") then n.Enabled = x.Enabled end local pai = x.Parent x:Destroy() n.Parent = pai end
	end
	for _, nome in { "HiddenGround", "HiddenFootprints" } do local m = RS.Optimization.Modules:FindFirstChild(nome) if m then m:Destroy() end end
end
local Players = game:GetService("Players")
local p = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
if args.Base ~= false then
	local S = require(game.ServerScriptService.BaseSerializer)
	task.wait(3)
	local data = S.decode(require(game.ServerStorage[args.BaseNome or "TEMP_BASE"]))
	local made, skipped = S.replace(p.UserId, data, function() return true end)
	RS:SetAttribute("TESTE_BASE", made .. " itens, " .. skipped .. " pulados")
end
require(RS.TEMP_KIT).server()
RS:SetAttribute("TESTE_PRONTO", true)
if args.Multi then
	local rf = Instance.new("RemoteFunction") rf.Name = "TEMP_CMD" rf.Parent = RS
	rf.OnServerInvoke = function(pl, cmd, a, b)
		if cmd == "atacante" then game.ServerStorage.AttackerArrived:Fire(pl) return "ok" end
		if cmd == "poe" then pl.Character:PivotTo(a) return "ok" end
		if cmd == "vida" then local h = pl.Character:FindFirstChildOfClass("Humanoid") h.MaxHealth = a h.Health = a return "ok" end
		if cmd == "estado" then
			local t = {}
			for _, p2 in Players:GetPlayers() do local h = p2.Character and p2.Character:FindFirstChildOfClass("Humanoid") t[#t + 1] = p2.Name .. " " .. p2.UserId .. " papel=" .. tostring(p2:GetAttribute("Role")) .. " vida=" .. tostring(h and h.Health) .. " mun=" .. tostring(p2:GetAttribute("Ammo")) .. " pos=" .. tostring(p2.Character and p2.Character:GetPivot().Position) end
			return table.concat(t, "\n") .. "\nplaying=" .. tostring(RS:GetAttribute("MatchPlaying")) .. " over=" .. tostring(RS:GetAttribute("MatchOver"))
		end
		if cmd == "fim" then game:GetService("StudioTestService"):EndTest("done") return "ok" end
	end
end
