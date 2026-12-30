---
tipo: técnica
status: ativo
verificacao: n/a
criado: 2026-12-25
atualizado: 2026-12-25
resumo: Código Luau do kit de medição de fps como era na D-249 (guardado; a versão atual está nos arquivos da pasta Ferramentas)
tags: [roblox, tecnica]
---
# Kit de Medição de FPS - Código da D-249 (Luau)

Parte de [[10 - Performance/Kit de Medição de FPS (Luau)]] (separada em 2026-12-25 para a nota principal não passar de 16 KB).

## Código
```lua
-- KIT DE MEDIÇÃO DE FPS (Base Invaders). TEMPORÁRIO: apagar do lugar no fim, antes do Ctrl+S do usuário.
local S, RunS = game:GetService("Stats"), game:GetService("RunService")
local P = {}

-- câmeras fixas, sempre as mesmas, para comparar um dia com o outro
P.views = {
	base = CFrame.lookAt(Vector3.new(-60, 14, -30), Vector3.new(-90, 10, -30)),
	spawn = CFrame.lookAt(Vector3.new(26, 11, -22), Vector3.new(-60, 8, -22)),
	torreta = CFrame.lookAt(Vector3.new(-79, 13, -12), Vector3.new(-79, 9, -2)),
	mapa = CFrame.lookAt(Vector3.new(0, 20, 60), Vector3.new(-80, 5, -30)),
	chao = CFrame.lookAt(Vector3.new(-20, 6, 40), Vector3.new(60, 6, -60)),
	ceu = CFrame.lookAt(Vector3.new(-60, 90, -30), Vector3.new(-60.01, 400, -30)),
}

-- qualidade gráfica 1 a 21 (só no Studio). Voltar sempre para 1 no fim
function P.q(nivel)
	settings().Rendering.QualityLevel = Enum.QualityLevel[("Level%02d"):format(nivel)]
end

-- prende a câmera; P.cam(nil) solta
function P.cam(cf)
	pcall(function()
		RunS:UnbindFromRenderStep("TestCam")
	end)
	if cf then
		RunS:BindToRenderStep("TestCam", Enum.RenderPriority.Last.Value, function()
			workspace.CurrentCamera.CFrame = cf
		end)
	end
end

-- compara estados em ordem sorteada, na mesma câmera: { ["1 antes"] = function() ... end, ["2 agora"] = function() ... end }
-- devolve fps, tempo da placa de vídeo e o erro de cada um. Diferença menor que a soma dos erros = ruído
function P.ab(nome, estados, voltas, segundos, espera)
	local R = {}
	for k in estados do
		R[k] = {}
	end
	local rng = Random.new(os.clock() * 1000)
	for _ = 1, voltas do
		local ordem = {}
		for k in estados do
			table.insert(ordem, k)
		end
		rng:Shuffle(ordem)
		for _, k in ordem do
			estados[k]()
			task.wait(espera or 1)
			local n, soma, placa, desenhos, tri = 0, 0, 0, 0, 0
			local c = RunS.PreRender:Connect(function(dt)
				n += 1
				soma += dt
				placa += S.RenderGPUFrameTime * 1000
				desenhos += S.SceneDrawcallCount
				tri += S.SceneTriangleCount / 1000
			end)
			task.wait(segundos)
			c:Disconnect()
			table.insert(R[k], { n / soma, placa / n, desenhos / n, tri / n })
		end
	end
	local o, nomes = { nome }, {}
	for k in R do
		table.insert(nomes, k)
	end
	table.sort(nomes)
	for _, k in nomes do
		local T = R[k]
		local function conta(i)
			local s, v = 0, 0
			for _, x in T do
				s += x[i]
			end
			local m = s / #T
			for _, x in T do
				v += (x[i] - m) ^ 2
			end
			return m, math.sqrt(v / math.max(#T - 1, 1) / #T)
		end
		local f, fe = conta(1)
		local g, ge = conta(2)
		table.insert(o, ("  %-28s fps %.1f+-%.1f | placa %.1f+-%.1f ms | desenhos %.0f | triângulos %.0fk"):format(k, f, fe, g, ge, (conta(3)), (conta(4))))
	end
	return table.concat(o, "\n")
end

-- diferenças pequenas: pares seguidos A/B na câmera parada. A ordem troca a cada par e a variação lenta da placa se cancela
function P.par(a, b, pares, espera, mede)
	local D, A, B = {}, 0, 0
	local function um(f)
		f()
		task.wait(espera)
		local n, g, t = 0, 0, os.clock()
		while os.clock() - t < mede do
			RunS.PreRender:Wait()
			n += 1
			g += S.RenderGPUFrameTime * 1000
		end
		return g / n
	end
	for i = 1, pares do
		local x, y
		if i % 2 == 0 then
			x = um(a)
			y = um(b)
		else
			y = um(b)
			x = um(a)
		end
		A += x
		B += y
		table.insert(D, y - x)
	end
	local m, v = (B - A) / pares, 0
	for _, d in D do
		v += (d - m) ^ 2
	end
	return ("%.1f > %.1f ms | diferença %+.2f +- %.2f"):format(A / pares, B / pares, m, math.sqrt(v / (pares - 1) / pares))
end

-- a prova que vale: um Play NOVO por medida (ver o roteiro na nota). Mede as 5 vistas dentro da partida
function P.prova(qualidades, voltas)
	local t0 = os.clock()
	repeat
		task.wait(0.5)
	until game.ReplicatedStorage:GetAttribute("TESTE_PRONTO") or os.clock() - t0 > 60
	P.match()
	task.wait(5)
	local vistas = { "base", "spawn", "torreta", "mapa", "chao" }
	local o = {}
	for _, q in qualidades or { 21, 10 } do
		P.q(q)
		task.wait(2)
		for _ = 1, voltas or 3 do
			for _, v in vistas do
				P.cam(P.views[v])
				task.wait(0.9)
				local n, s, g, t = 0, 0, 0, os.clock()
				while os.clock() - t < 1.8 do
					s += RunS.PreRender:Wait()
					n += 1
					g += S.RenderGPUFrameTime * 1000
				end
				table.insert(o, ("%d,%s,%.1f,%.1f"):format(q, v, n / s, g / n))
			end
		end
	end
	P.cam(nil)
	P.q(1)
	return table.concat(o, "\n")
end

-- travadas: P.janela() zera e devolve os quadros acima de 24 ms desde a última chamada. Chamar antes e depois de cada acontecimento
local lentos, t0, ligado = {}, os.clock(), nil
function P.janela()
	ligado = ligado or RunS.PreRender:Connect(function(dt)
		if dt > 0.024 then
			table.insert(lentos, ("%.2fs:%.0fms"):format(os.clock() - t0, dt * 1000))
		end
	end)
	local r = if #lentos == 0 then "nenhum quadro acima de 24 ms" else table.concat(lentos, " ")
	table.clear(lentos)
	t0 = os.clock()
	return r
end

-- em que ordem o motor desenha os materiais: 1 parede do material X perto e 60 do Y atrás. Tempo baixo = X é desenhado antes de Y
-- e a placa recusa o que está atrás. Refazer quando o Roblox atualizar: os miolos e as placas dependem de o plástico vir primeiro
function P.order(xs, ys, segundos)
	local ceu = P.views.ceu
	local f = Instance.new("Folder")
	f.Name = "TESTE_paredes"
	f.Parent = workspace
	local function parede(material, d)
		local w = Instance.new("Part")
		w.Anchored = true
		w.CanCollide, w.CanQuery, w.CanTouch, w.CastShadow = false, false, false, false
		w.Color = Color3.fromRGB(120, 120, 120)
		w.Size = Vector3.new(60 + d * 3, 60 + d * 3, 0.2)
		w.CFrame = ceu * CFrame.new(0, 0, -d)
		w.Material = Enum.Material[material]
		w.Parent = f
	end
	local function placa(sec)
		local t, n, a = 0, 0, 0
		while t < sec do
			t += RunS.RenderStepped:Wait()
			n += 1
			a += S.RenderGPUFrameTime * 1000
		end
		return a / n
	end
	P.cam(ceu)
	task.wait(1)
	local o = { "na frente (linha) x 60 atrás (coluna), ms da placa: " .. table.concat(ys, " ") }
	for _, x in xs do
		local linha = {}
		for _, y in ys do
			if x == y then
				table.insert(linha, "  -  ")
			else
				f:ClearAllChildren()
				parede(x, 3)
				for i = 1, 60 do
					parede(y, 125 - i * 2)
				end
				task.wait(0.5)
				table.insert(linha, ("%5.1f"):format(placa(segundos or 0.5)))
			end
		end
		table.insert(o, ("%-14s %s"):format(x, table.concat(linha, " ")))
	end
	f:Destroy()
	P.cam(nil)
	return table.concat(o, "\n")
end

-- SERVIDOR: prepara uma partida de teste sozinho, sem gravar nada no save (religa MatchDirty sempre que o jogo desliga)
function P.server()
	local RS = game.ReplicatedStorage
	RS:SetAttribute("MatchDirty", true)
	RS:GetAttributeChangedSignal("MatchDirty"):Connect(function()
		if RS:GetAttribute("MatchDirty") ~= true then
			RS:SetAttribute("MatchDirty", true)
		end
	end)
	task.wait(8)
	_G.__valid = true
	game.ServerStorage.BaseValidatedCheck.OnInvoke = function()
		return _G.__valid
	end
	RS:SetAttribute("TestStartNow", true)
	RS:SetAttribute("TestKeepMatchOpen", true)
	RS:SetAttribute("TestMatchSeconds", 3600)
	return "servidor pronto"
end

-- CLIENTE: começa a partida (uns 17 s)
function P.match()
	local RS = game.ReplicatedStorage
	RS.MatchRemotes.StartMatch:FireServer()
	local t = os.clock()
	repeat
		task.wait(0.5)
	until RS:GetAttribute("MatchPlaying") == true or os.clock() - t > 45
	return ("partida: %s em %.0f s"):format(tostring(RS:GetAttribute("MatchPlaying")), os.clock() - t)
end

return P
```

## Script do servidor para a prova

`ServerScriptService/TEMP_SERVIDOR` (Script). Em Edit, gravar antes `ReplicatedStorage:SetAttribute("TESTE_VARIANTE", "agora")` ou `"antes"`; no fim, apagar o script e pôr o atributo em `nil`.
```lua
-- TEMP_SERVIDOR: prepara o Play da prova antes x agora. TEMPORÁRIO: apagar do lugar no fim
local RS = game.ReplicatedStorage
local variante = RS:GetAttribute("TESTE_VARIANTE")
if not game:GetService("RunService"):IsStudio() or not variante then
	return
end
if variante == "antes" then
	-- aqui entram as trocas da rodada. Exemplo, da D-249 (as cópias estão no backup):
	local B = game.ServerStorage.OldTemplates_Backup
	local function troca(atual, velho)
		local c, p = B[velho]:Clone(), atual.Parent
		c.Name = atual.Name
		atual:Destroy()
		c.Parent = p
	end
	troca(RS.Combat.Lib.BodyPoser, "BodyPoser_D249_before")
	troca(game.StarterPlayer.StarterPlayerScripts.CombatClient, "CombatClient_D249_before")
	workspace.MapIsland.HiddenFloor:Destroy()
end
local t = os.clock()
repeat
	task.wait(0.5)
until #workspace.PlacedItems:GetChildren() > 100 or os.clock() - t > 25
require(RS.TEMP_KIT).server()
RS:SetAttribute("TESTE_PRONTO", true)
```
O módulo novo de otimização de uma rodada sai do "antes" com `OptimizerConfig.Modules.Nome = false`, ou desligando a opção no Cliente: `game.Players.LocalPlayer:SetAttribute("SettingOptimization", false)`.

Conferido em 2026-12-23, numa partida de teste sem erro no console: o kit foi colado como está aqui, e deste script rodou o caminho "agora". O trecho "antes" é um resumo do que foi usado na prova da D-249 e não rodou nesta forma.

Relacionados: [[10 - Performance/_Índice]]
