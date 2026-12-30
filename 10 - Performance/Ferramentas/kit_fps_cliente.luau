--!native
-- KIT DE MEDIÇÃO DE FPS, lado do cliente (Base Invaders, D-249 e D-271).
-- Como usar: nota "10 - Performance/Kit de Medição de FPS (Luau)", seção "Versão da D-271 (arquivos)".
-- Vai em ReplicatedStorage/TEMP_KIT (ModuleScript). TEMPORÁRIO: apagar do lugar no fim, antes do Ctrl+S do usuário.
local S, RunS = game:GetService("Stats"), game:GetService("RunService")
local P = {}
P.views = {
	base = CFrame.lookAt(Vector3.new(-60, 14, -30), Vector3.new(-90, 10, -30)),
	spawn = CFrame.lookAt(Vector3.new(26, 11, -22), Vector3.new(-60, 8, -22)),
	torreta = CFrame.lookAt(Vector3.new(-79, 13, -12), Vector3.new(-79, 9, -2)),
	mapa = CFrame.lookAt(Vector3.new(0, 20, 60), Vector3.new(-80, 5, -30)),
	chao = CFrame.lookAt(Vector3.new(-20, 6, 40), Vector3.new(60, 6, -60)),
	ceu = CFrame.lookAt(Vector3.new(-60, 90, -30), Vector3.new(-60.01, 400, -30)),
}
function P.q(nivel)
	settings().Rendering.QualityLevel = Enum.QualityLevel[("Level%02d"):format(nivel)]
end
function P.cam(cf)
	pcall(function() RunS:UnbindFromRenderStep("TestCam") end)
	if cf then
		RunS:BindToRenderStep("TestCam", Enum.RenderPriority.Last.Value, function()
			workspace.CurrentCamera.CFrame = cf
		end)
	end
end
-- uma janela de medida: fps, placa, processador, desenhos, triângulos
function P.janelaMedida(seg)
	local n, s, g, c, d, t, sd, st, ui = 0, 0, 0, 0, 0, 0, 0, 0, 0
	local t0 = os.clock()
	while os.clock() - t0 < seg do
		s += RunS.PreRender:Wait()
		n += 1
		g += S.RenderGPUFrameTime * 1000
		c += S.RenderCPUFrameTime * 1000
		d += S.SceneDrawcallCount
		t += S.SceneTriangleCount / 1000
		sd += S.ShadowsDrawcallCount
		st += S.ShadowsTriangleCount / 1000
		ui += S.UI2DDrawcallCount + S.UI3DDrawcallCount
	end
	return { fps = n / s, gpu = g / n, cpu = c / n, des = d / n, tri = t / n, sdes = sd / n, stri = st / n, ui = ui / n }
end
function P.vistas(nomes, qualidades, seg, espera)
	local o = {}
	for _, q in qualidades do
		P.q(q)
		task.wait(1.5)
		for _, v in nomes do
			P.cam(if typeof(v) == "CFrame" then v else P.views[v])
			task.wait(espera or 0.8)
			local r = P.janelaMedida(seg or 1.5)
			table.insert(o, ("q%d %-9s fps %.1f | placa %.1f | cpu desenho %.1f | desenhos %.0f tri %.0fk | sombra %.0f/%.0fk | tela %.0f"):format(q, tostring(v):sub(1, 9), r.fps, r.gpu, r.cpu, r.des, r.tri, r.sdes, r.stri, r.ui))
		end
	end
	P.cam(nil)
	P.q(1)
	return table.concat(o, "\n")
end
-- compara estados em ordem sorteada, na mesma câmera
function P.ab(nome, estados, voltas, segundos, espera)
	local R = {}
	for k in estados do R[k] = {} end
	local rng = Random.new(os.clock() * 1000)
	for _ = 1, voltas do
		local ordem = {}
		for k in estados do table.insert(ordem, k) end
		rng:Shuffle(ordem)
		for _, k in ordem do
			estados[k]()
			task.wait(espera or 1)
			local r = P.janelaMedida(segundos)
			table.insert(R[k], { r.fps, r.gpu, r.des, r.tri, r.cpu })
		end
	end
	local o, nomes = { nome }, {}
	for k in R do table.insert(nomes, k) end
	table.sort(nomes)
	for _, k in nomes do
		local T = R[k]
		local function conta(i)
			local s, v = 0, 0
			for _, x in T do s += x[i] end
			local m = s / #T
			for _, x in T do v += (x[i] - m) ^ 2 end
			return m, math.sqrt(v / math.max(#T - 1, 1) / #T)
		end
		local f, fe = conta(1)
		local g, ge = conta(2)
		local c, ce = conta(5)
		table.insert(o, ("  %-28s fps %.1f+-%.1f | placa %.1f+-%.1f ms | cpu des %.1f+-%.1f | desenhos %.0f | tri %.0fk"):format(k, f, fe, g, ge, c, ce, (conta(3)), (conta(4))))
	end
	return table.concat(o, "\n")
end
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
		if i % 2 == 0 then x = um(a) y = um(b) else y = um(b) x = um(a) end
		A += x
		B += y
		table.insert(D, y - x)
	end
	local m, v = (B - A) / pares, 0
	for _, d in D do v += (d - m) ^ 2 end
	return ("%.1f > %.1f ms | diferença %+.2f +- %.2f"):format(A / pares, B / pares, m, math.sqrt(v / (pares - 1) / pares))
end
local lentos, t0, ligado = {}, os.clock(), nil
function P.janela(limite)
	ligado = ligado or RunS.PreRender:Connect(function(dt)
		if dt > 0.024 then table.insert(lentos, ("%.2fs:%.0fms"):format(os.clock() - t0, dt * 1000)) end
	end)
	local r = if #lentos == 0 then "nenhum quadro acima de 24 ms" else table.concat(lentos, " ")
	table.clear(lentos)
	t0 = os.clock()
	return r
end
function P.server()
	local RS = game.ReplicatedStorage
	RS:SetAttribute("MatchDirty", true)
	RS:GetAttributeChangedSignal("MatchDirty"):Connect(function()
		if RS:GetAttribute("MatchDirty") ~= true then RS:SetAttribute("MatchDirty", true) end
	end)
	_G.__valid = true
	game.ServerStorage.BaseValidatedCheck.OnInvoke = function() return _G.__valid end
	RS:SetAttribute("TestStartNow", true)
	RS:SetAttribute("TestKeepMatchOpen", true)
	RS:SetAttribute("TestMatchSeconds", 3600)
	return "servidor pronto"
end
function P.match()
	local RS = game.ReplicatedStorage
	RS.MatchRemotes.StartMatch:FireServer()
	local t = os.clock()
	repeat task.wait(0.5) until RS:GetAttribute("MatchPlaying") == true or os.clock() - t > 45
	return ("partida: %s em %.0f s"):format(tostring(game.ReplicatedStorage:GetAttribute("MatchPlaying")), os.clock() - t)
end
-- custo de cada grupo: tira um de cada vez, em ordem sorteada, e compara com a cena inteira da mesma volta (pares)
-- grupos: { nome = { tirar = function, voltar = function } }
function P.custos(grupos, voltas, espera, mede, soNomes)
	local nomes = {}
	for k in grupos do
		if not soNomes or table.find(soNomes, k) then table.insert(nomes, k) end
	end
	local D, base = {}, {}
	for _, k in nomes do D[k] = {} end
	local rng = Random.new(os.clock() * 1000)
	local function janela()
		task.wait(espera)
		local n, g, c, s, t = 0, 0, 0, 0, os.clock()
		while os.clock() - t < mede do
			s += RunS.PreRender:Wait()
			n += 1
			g += S.RenderGPUFrameTime * 1000
			c += S.RenderCPUFrameTime * 1000
		end
		return { g / n, c / n, s / n * 1000 }
	end
	for _ = 1, voltas do
		rng:Shuffle(nomes)
		local antes = janela()
		table.insert(base, antes)
		for _, k in nomes do
			grupos[k].tirar()
			local x = janela()
			grupos[k].voltar()
			local depois = janela()
			table.insert(D[k], { (antes[1] + depois[1]) / 2 - x[1], (antes[2] + depois[2]) / 2 - x[2], (antes[3] + depois[3]) / 2 - x[3] })
			antes = depois
			table.insert(base, depois)
		end
	end
	local function conta(T, i)
		local s, v = 0, 0
		for _, x in T do s += x[i] end
		local m = s / #T
		for _, x in T do v += (x[i] - m) ^ 2 end
		return m, math.sqrt(v / math.max(#T - 1, 1) / #T)
	end
	local g, ge = conta(base, 1)
	local q = conta(base, 3)
	local o = { ("inteira: placa %.1f+-%.1f ms, quadro %.1f ms"):format(g, ge, q) }
	table.sort(nomes, function(a, b) return (conta(D[a], 1)) > (conta(D[b], 1)) end)
	for _, k in nomes do
		local m, e = conta(D[k], 1)
		local c, ce = conta(D[k], 2)
		table.insert(o, ("  %-14s placa %+.2f+-%.2f | cpu desenho %+.2f+-%.2f"):format(k, m, e, c, ce))
	end
	return table.concat(o, "\n")
end
-- os grupos da cena
function P.grupos()
	local L = game:GetService("Lighting")
	local pg = game.Players.LocalPlayer.PlayerGui
	local G = {}
	local function pasta(nome, i)
		if i then
			local pai = i.Parent
			G[nome] = { tirar = function() i.Parent = nil end, voltar = function() i.Parent = pai end }
		end
	end
	pasta("nuvens", workspace:FindFirstChild("SkyClouds"))
	pasta("ilhas_menores", workspace.MapIsland:FindFirstChild("FloatingIslands"))
	pasta("arvores", workspace.Trees)
	pasta("arvores_volta", workspace.TreesAroundBig)
	pasta("arbustos", workspace.BushesAroundMap)
	pasta("bonecos", workspace.TestDummies)
	pasta("base", workspace.PlacedItems)
	pasta("vitrine", workspace:FindFirstChild("Vitrine de Modelos"))
	pasta("placas_chao", workspace.MapIsland:FindFirstChild("HiddenFloor"))
	for _, e in L:GetChildren() do
		if e:IsA("PostEffect") and e.Enabled then
			G["luz_" .. e.Name] = { tirar = function() e.Enabled = false end, voltar = function() e.Enabled = true end }
		elseif e:IsA("Atmosphere") then
			pasta("luz_Atmosfera", e)
		end
	end
	local ligados = {}
	G.telas = {
		tirar = function()
			for _, g in pg:GetChildren() do if g:IsA("ScreenGui") and g.Enabled then table.insert(ligados, g) g.Enabled = false end end
		end,
		voltar = function() for _, g in ligados do g.Enabled = true end table.clear(ligados) end,
	}
	local vm = workspace.CurrentCamera:FindFirstChildWhichIsA("Model") or workspace.CurrentCamera:FindFirstChildWhichIsA("Folder")
	pasta("arma_na_mao", vm)
	return G
end
-- passeio: câmera andando e virando por um caminho fixo. É a medida mais parecida com jogar
P.rota = {
	{ Vector3.new(40, 7, -20), Vector3.new(-40, 6, -24) }, { Vector3.new(20, 7, -24), Vector3.new(-40, 8, -60) }, { Vector3.new(0, 7, -22), Vector3.new(-60, 9, 20) },
	{ Vector3.new(-25, 7, -22), Vector3.new(-80, 8, -22) }, { Vector3.new(-45, 9, -24), Vector3.new(-90, 8, -10) }, { Vector3.new(-60, 9, -26), Vector3.new(-90, 10, -45) },
	{ Vector3.new(-62, 9, -24), Vector3.new(0, 8, -10) }, { Vector3.new(-40, 9, -15), Vector3.new(40, 6, 40) },
}
-- caminho do atacante: do poço, subindo a rampa, até perto da base
P.rotaAtacante = {
	{ Vector3.new(98, -29, -22), Vector3.new(40, -20, -22) }, { Vector3.new(90, -28, -30), Vector3.new(20, -10, -60) }, { Vector3.new(75, -20, -22), Vector3.new(0, 0, -22) },
	{ Vector3.new(60, -8, -22), Vector3.new(-20, 8, 0) }, { Vector3.new(45, 6, -22), Vector3.new(-60, 8, -22) }, { Vector3.new(30, 7, -35), Vector3.new(-60, 8, -10) },
}
function P.passeio(seg, rota)
	local R = rota or P.rota
	local t0 = os.clock()
	local n, s, g, c, d, tr, sd, st = 0, 0, 0, 0, 0, 0, 0, 0
	local piores = {}
	pcall(function() RunS:UnbindFromRenderStep("TestCam") end)
	RunS:BindToRenderStep("TestCam", Enum.RenderPriority.Last.Value, function()
		local u = math.clamp((os.clock() - t0) / seg, 0, 0.9999) * (#R - 1)
		local i = math.floor(u) + 1
		local f = u - (i - 1)
		f = f * f * (3 - 2 * f)
		local a, b = R[i], R[i + 1]
		workspace.CurrentCamera.CFrame = CFrame.lookAt(a[1]:Lerp(b[1], f), a[2]:Lerp(b[2], f))
	end)
	while os.clock() - t0 < seg do
		local dt = RunS.PreRender:Wait()
		if os.clock() - t0 > 0.15 then
			n += 1
			s += dt
			g += S.RenderGPUFrameTime * 1000
			c += S.RenderCPUFrameTime * 1000
			d += S.SceneDrawcallCount
			tr += S.SceneTriangleCount / 1000
			sd += S.ShadowsDrawcallCount
			st += S.ShadowsTriangleCount / 1000
			piores[#piores + 1] = dt * 1000
		end
	end
	pcall(function() RunS:UnbindFromRenderStep("TestCam") end)
	table.sort(piores, function(a, b) return a > b end)
	return { fps = n / s, gpu = g / n, cpu = c / n, des = d / n, tri = tr / n, sdes = sd / n, stri = st / n, p99 = piores[math.max(1, math.floor(n * 0.02))] }
end
function P.passeios(estados, voltas, seg, q, rota)
	P.q(q)
	task.wait(1)
	P.passeio(1.5, rota)
	local T, ks = {}, {}
	for k in estados do T[k] = {} ks[#ks + 1] = k end
	local rng = Random.new()
	for _ = 1, voltas do
		rng:Shuffle(ks)
		for _, k in ks do
			estados[k]()
			task.wait(0.3)
			table.insert(T[k], P.passeio(seg, rota))
		end
	end
	P.q(1)
	table.sort(ks)
	local r = {}
	for _, k in ks do
		local L = T[k]
		local function m(c)
			local s = 0
			for _, x in L do s += x[c] end
			s /= #L
			local v = 0
			for _, x in L do v += (x[c] - s) ^ 2 end
			return s, math.sqrt(v / math.max(#L - 1, 1) / #L)
		end
		local f, fe = m("fps")
		local g, ge = m("gpu")
		local c, ce = m("cpu")
		r[#r + 1] = ("q%d %-22s fps %.1f+-%.1f | placa %.1f+-%.1f | cpu des %.1f+-%.1f | desenhos %.0f tri %.0fk | sombra %.0f tri %.0fk | pior2%% %.0f ms"):format(q, k, f, fe, g, ge, c, ce, (m("des")), (m("tri")), (m("sdes")), (m("stri")), (m("p99")))
	end
	return table.concat(r, "\n")
end
-- prende o personagem (para poder tirar o chão da cena sem ele cair) e confere que a partida está valendo
function P.prende()
	local c = game.Players.LocalPlayer.Character
	c.HumanoidRootPart.Anchored = true
	return "vivo " .. tostring(c.Humanoid.Health > 0) .. " partida " .. tostring(game.ReplicatedStorage:GetAttribute("MatchPlaying")) .. " | " .. tostring(game.Players.LocalPlayer:GetAttribute("OptimizerStats"))
end
-- vistas do jogo de hoje (D-255: os atacantes sobem a rampa de x = 40 a x = 5)
P.views.rampa = CFrame.lookAt(Vector3.new(2, 6, -22), Vector3.new(-60, 8, -22))
P.views.poco = CFrame.lookAt(Vector3.new(98, -29, -22), Vector3.new(20, -12, -22))
P.views.entrada = CFrame.lookAt(Vector3.new(-25, 6, -22), Vector3.new(-90, 8, -22))
P.views.defesa = CFrame.lookAt(Vector3.new(-42, 14, -22), Vector3.new(60, 0, -22))
-- caminho de quem ataca, em cima da ilha: rampa, frente da base, volta pela lateral, dentro da base, olhar para trás
P.rotaJogo = {
	{ Vector3.new(3, 6, -22), Vector3.new(-60, 8, -22) }, { Vector3.new(-12, 6, -26), Vector3.new(-60, 8, -50) }, { Vector3.new(-25, 6, -22), Vector3.new(-90, 10, 10) },
	{ Vector3.new(-36, 6, -10), Vector3.new(-90, 8, 20) }, { Vector3.new(-45, 7, -22), Vector3.new(-100, 8, -22) }, { Vector3.new(-62, 8, -24), Vector3.new(-100, 9, -40) },
	{ Vector3.new(-66, 8, -20), Vector3.new(0, 7, -10) }, { Vector3.new(-45, 7, -22), Vector3.new(60, 0, -22) },
}
-- câmera balançando de leve: obriga o motor a refazer as sombras, como quando se joga (parada, ele reaproveita as do quadro anterior e esconde o custo)
function P.treme(cf)
	pcall(function() RunS:UnbindFromRenderStep("TestCam") end)
	if cf then
		local t0 = os.clock()
		RunS:BindToRenderStep("TestCam", Enum.RenderPriority.Last.Value, function()
			local t = os.clock() - t0
			workspace.CurrentCamera.CFrame = cf * CFrame.new(math.sin(t * 5) * 1.5, 0, 0) * CFrame.Angles(0, math.sin(t * 4) * 0.06, 0)
		end)
	end
end
-- alterna dois estados N vezes na câmera que balança (medianas); devolve quanto `liga` poupa, com o erro
function P.alterna(nome, liga, desliga, voltas, assenta, seg)
	local A, B = {}, {}
	local xa, xb
	local function med(fazer)
		fazer()
		task.wait(assenta or 0.4)
		local g, c, f, n, d, t, sd, st = {}, {}, {}, 0, 0, 0, 0, 0
		local t0 = os.clock()
		while os.clock() - t0 < (seg or 0.55) do
			local dt = RunS.PreRender:Wait()
			n += 1
			f[n] = dt * 1000
			g[n] = S.RenderGPUFrameTime * 1000
			c[n] = S.RenderCPUFrameTime * 1000
			d += S.SceneDrawcallCount
			t += S.SceneTriangleCount / 1000
			sd += S.ShadowsDrawcallCount
			st += S.ShadowsTriangleCount / 1000
		end
		table.sort(g)
		table.sort(c)
		table.sort(f)
		local m = math.ceil(n / 2)
		return { g[m], c[m], f[m] }, { d / n, t / n, sd / n, st / n }
	end
	for i = 1, voltas do
		if i % 2 == 1 then
			local a, x = med(desliga)
			A[#A + 1] = a
			xa = x
			local b, y = med(liga)
			B[#B + 1] = b
			xb = y
		else
			local b, y = med(liga)
			B[#B + 1] = b
			xb = y
			local a, x = med(desliga)
			A[#A + 1] = a
			xa = x
		end
	end
	desliga()
	local o = {}
	for k = 1, 3 do
		local s, sa, ds = 0, 0, {}
		for i = 1, voltas do
			ds[i] = A[i][k] - B[i][k]
			s += ds[i]
			sa += A[i][k]
		end
		s /= voltas
		local v = 0
		for _, x in ds do v += (x - s) ^ 2 end
		o[k] = { s, math.sqrt(v / (voltas - 1) / voltas), sa / voltas }
	end
	return ("  %-26s placa %.1f, poupa %+.2f+-%.2f | quadro %.1f, poupa %+.2f+-%.2f | des %.0f%+.0f tri %.0f%+.0fk | sombra %.0f%+.0f tri %.0f%+.0fk"):format(
		nome, o[1][3], o[1][1], o[1][2], o[3][3], o[3][1], o[3][2], xa[1], xb[1] - xa[1], xa[2], xb[2] - xa[2], xa[3], xb[3] - xa[3], xa[4], xb[4] - xa[4])
end
-- placar de um Play inteiro: mesmas vistas, mesma ordem. Só vale comparar Play com Play (A B B A)
function P.placar(qualidades, seg)
	local vistas = { "base", "spawn", "torreta", "mapa", "chao", "entrada", "defesa" }
	local nucleos = function() return (tostring(game.Players.LocalPlayer:GetAttribute("OptimizerStats")):match("WallCores (%d+)")) end
	local o = { "miolos no começo " .. tostring(nucleos()) }
	for _, q in qualidades or { 21, 10, 1 } do
		P.q(q)
		task.wait(1.5)
		local l, sf, sg = {}, 0, 0
		for _, v in vistas do
			P.treme(P.views[v])
			task.wait(0.7)
			local g, n, t0 = {}, 0, os.clock()
			while os.clock() - t0 < (seg or 1.2) do
				RunS.PreRender:Wait()
				n += 1
				g[n] = S.RenderGPUFrameTime * 1000
			end
			local fps = n / (os.clock() - t0)
			table.sort(g)
			local m = g[math.ceil(n / 2)]
			sf += fps
			sg += m
			table.insert(l, ("%s %.0f/%.0f"):format(v, fps, m))
		end
		table.insert(o, ("q%d MEDIA %.1f fps, placa %.1f | %s"):format(q, sf / #vistas, sg / #vistas, table.concat(l, "  ")))
	end
	P.treme(nil)
	P.q(1)
	table.insert(o, "miolos no fim " .. tostring(nucleos()) .. " | " .. tostring(game.Players.LocalPlayer:GetAttribute("OptimizerStats")))
	return table.concat(o, "\n")
end
-- um Play do começo ao fim: espera a base, joga a partida, mede
function P.tudo(qualidades, seg)
	local RS = game.ReplicatedStorage
	local t = os.clock()
	repeat task.wait(0.5) until RS:GetAttribute("TESTE_PRONTO") or os.clock() - t > 40
	local a = P.match()
	task.wait(4)
	local ps = game.Players.LocalPlayer.PlayerScripts
	return a .. " | nuvens " .. tostring(workspace:FindFirstChild("SkyClouds") ~= nil) .. " | peças da ilha " .. #workspace.MapIsland.MainIsland:GetChildren() .. " | placas " .. #workspace.MapIsland.HiddenFloor:GetChildren() .. "\n" .. P.placar(qualidades, seg)
end
-- CAMADAS: quantas vezes cada pixel é pintado e por quem, calculado (sem cronômetro, sem ruído)
-- a placa desenha por grupo de material e, dentro do grupo, em ordem qualquer: a k-ésima peça mais perto só é pintada com chance 1/k
local GRUPO = { SmoothPlastic = 1, Plastic = 1, Grass = 2, LeafyGrass = 2, Slate = 2, Ground = 2, Wood = 2, Ice = 2, Concrete = 2, Granite = 2, Rock = 2, Sand = 2, Fabric = 4, Neon = 4 }
local CUSTO = { SmoothPlastic = 2.2, Plastic = 2.2, Grass = 3.5, LeafyGrass = 3.5, Slate = 4.3, Ground = 4, Wood = 3, Metal = 1.5, WoodPlanks = 2.3 }
local function tipo(d)
	local p = d.Parent
	if p and p:IsA("BasePart") and p.Parent == workspace:FindFirstChild("PlacedItems") then return "miolo" end
	if d:FindFirstAncestor("HiddenFloor") then return "placa" end
	if d:FindFirstAncestor("MapIsland") then
		if d.Name == "Grass" then return "grama" end
		return d:IsA("UnionOperation") and "uniao" or "pedraSolta"
	end
	if d:FindFirstAncestor("Trees") or d:FindFirstAncestor("TreesAroundBig") then return "arvore" end
	if d:FindFirstAncestor("BushesAroundMap") then return "arbusto" end
	if d:FindFirstAncestor("PlacedItems") then return d.Material == Enum.Material.WoodPlanks and "tabua" or "item" end
	if d:FindFirstAncestorOfClass("Camera") then return "arma" end
	return "outros"
end
function P.pecas(fora, extra)
	local L = {}
	local function poe(d, cat)
		local h = d.Size / 2
		L[#L + 1] = { d = d, cat = cat, g = GRUPO[d.Material.Name] or 3, c = CUSTO[d.Material.Name] or 2.3, cf = d.CFrame, hx = h.X, hy = h.Y, hz = h.Z, r = h.Magnitude, u = d:IsA("UnionOperation"), bola = cat == "arvore" and d.Material == Enum.Material.LeafyGrass or cat == "arbusto", mat = d.Material.Name }
	end
	for _, d in workspace:GetDescendants() do
		if d:IsA("BasePart") and d.Transparency < 0.02 and d.LocalTransparencyModifier < 0.5 then
			local c = tipo(d)
			if not (fora and (fora[c] or fora[d])) then poe(d, c) end
		end
	end
	for _, d in extra or {} do poe(d, "miolo") end
	return L
end
function P.camadas(cf, L, nx, ny)
	nx, ny = nx or 80, ny or 45
	local cam = workspace.CurrentCamera
	local vs = cam.ViewportSize
	local ty = math.tan(math.rad(cam.FieldOfView / 2))
	local tx = ty * vs.X / vs.Y
	local o = cf.Position
	-- só o que pode estar na tela
	local meia = math.atan(math.sqrt(tx * tx + ty * ty))
	local V = {}
	for _, x in L do
		local v = x.cf.Position - o
		local m = v.Magnitude
		if m < x.r or math.acos(math.clamp(v:Dot(cf.LookVector) / m, -1, 1)) < meia + math.asin(math.min(1, x.r / m)) then
			x.lo = x.cf:PointToObjectSpace(o)
			x.v = v
			x.v2 = v:Dot(v)
			V[#V + 1] = x
		end
	end
	local R = {}
	local total, visto, custo, custoVisto, ceu = 0, 0, 0, 0, 0
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Include
	local t0 = os.clock()
	for iy = 1, ny do
		for ix = 1, nx do
			local dir = cf:VectorToWorldSpace(Vector3.new(((ix - 0.5) / nx * 2 - 1) * tx, (1 - (iy - 0.5) / ny * 2) * ty, -1).Unit)
			local F = { {}, {}, {}, {} }
			for _, x in V do
				local b = x.v:Dot(dir)
				if x.v2 - b * b <= x.r * x.r and b > -x.r then
					local t
					local ld = x.cf:VectorToObjectSpace(dir)
					local lo = x.lo
					if x.bola then
						-- folhagem: elipsoide dentro da caixa
						local ex, ey, ez, fx, fy, fz = lo.X / x.hx, lo.Y / x.hy, lo.Z / x.hz, ld.X / x.hx, ld.Y / x.hy, ld.Z / x.hz
						local a, bb, c = fx * fx + fy * fy + fz * fz, ex * fx + ey * fy + ez * fz, ex * ex + ey * ey + ez * ez - 1
						local dd = bb * bb - a * c
						if dd > 0 then t = (-bb - math.sqrt(dd)) / a end
					else
						local tmin, tmax = -math.huge, math.huge
						local ox, dx, h = lo.X, ld.X, x.hx
						if math.abs(dx) > 1e-7 then local p, q = (-h - ox) / dx, (h - ox) / dx if p > q then p, q = q, p end if p > tmin then tmin = p end if q < tmax then tmax = q end elseif math.abs(ox) > h then tmax = -math.huge end
						ox, dx, h = lo.Y, ld.Y, x.hy
						if math.abs(dx) > 1e-7 then local p, q = (-h - ox) / dx, (h - ox) / dx if p > q then p, q = q, p end if p > tmin then tmin = p end if q < tmax then tmax = q end elseif math.abs(ox) > h then tmax = -math.huge end
						ox, dx, h = lo.Z, ld.Z, x.hz
						if math.abs(dx) > 1e-7 then local p, q = (-h - ox) / dx, (h - ox) / dx if p > q then p, q = q, p end if p > tmin then tmin = p end if q < tmax then tmax = q end elseif math.abs(ox) > h then tmax = -math.huge end
						if tmin <= tmax then
							t = tmin
							if x.u then
								-- união: a superfície de verdade, pelo raio da física
								params.FilterDescendantsInstances = { x.d }
								local hit = workspace:Raycast(o, dir * 3000, params)
								t = hit and hit.Distance
							end
						end
					end
					if t and t > 0.1 then table.insert(F[x.g], { t, x }) end
				end
			end
			local perto = math.huge
			local frente
			for g = 1, 4 do
				local f = F[g]
				table.sort(f, function(a, b) return a[1] < b[1] end)
				local k = 0
				local novo = perto
				for _, e in f do
					if e[1] < perto - 0.002 then
						k += 1
						local c = e[2].cat
						local z = R[c]
						if not z then z = { 0, 0, 0 } R[c] = z end
						z[1] += 1 / k
						z[3] += e[2].c / k
						custo += e[2].c / k
						total += 1 / k
						if e[1] < novo then novo = e[1] frente = e[2] end
					end
				end
				perto = novo
			end
			if frente then R[frente.cat][2] += 1 visto += 1 custoVisto += frente.c else ceu += 1 end
		end
		if iy % 4 == 0 then task.wait() end
	end
	local n = nx * ny
	local o2 = {}
	for c, z in R do o2[#o2 + 1] = { c = c, z = z } end
	table.sort(o2, function(a, b) return a.z[3] > b.z[3] end)
	local s = {}
	for _, x in o2 do s[#s + 1] = ("%s %.2f (vista %.2f)"):format(x.c, x.z[1] / n, x.z[2] / n) end
	return { total = total / n, visto = visto / n, custo = custo / n, custoVisto = custoVisto / n, ceu = ceu / n, texto = table.concat(s, " | "), R = R, n = n, seg = os.clock() - t0, pecas = #V }
end
-- PERFIL do processador principal: caminho -> { ms por quadro, vezes por quadro }. Só em execute_luau (LibMP)
function P.principal(cf, q, seg, assenta, linha)
	local LibMP = _G.LibMP
	P.q(q)
	if cf then P.treme(cf) end
	task.wait(assenta or 1)
	LibMP.Control:SetFrameLimit(128)
	LibMP.Control:EnableProfiler(true)
	LibMP.Control:EnableCapture(true)
	task.wait(seg)
	local s = LibMP.Session.OpenFromBuffer(LibMP.Control:CaptureToBufferSync())
	local ms = s:FetchGlobalDesc().TickToMsCpu
	local names, tn = {}, {}
	local function nome(id) local n = names[id] if not n then local d = s:FetchTimerDesc(id) n = d and d.TimerName or "?" names[id] = n end return n end
	local function tnome(id) local n = tn[id] if not n then local d = s:FetchThreadDesc(id) n = d and d.ThreadName or "?" tn[id] = n end return n end
	local it = s:CreateLogIterator()
	local st = it:GetState()
	it:Configure({ SkipEvents = true })
	it:RewindTo(0, 0)
	local fmin, fmax, T = math.huge, 0, {}
	while it:Step() do
		local f = st:FrameId()
		if f < fmin then fmin = f end
		if f > fmax then fmax = f end
		if st:IsExit() and not st:ThreadStackIsUnderflowed() and not st:ThreadStackWasOverflowed() and tnome(st:ThreadId()):find(linha or "Main") then
			local d = st:ThreadStackDepth()
			local el = it:GetCurrentThreadStackElement(d)
			if el then
				local dur = (st:Timestamp() - el:EnterTimestamp()) * ms
				local path = nome(st:TimerId())
				for i = d - 1, 0, -1 do local e = it:GetCurrentThreadStackElement(i) if e then path = nome(e:EnterTimerId()) .. " > " .. path end end
				local x = T[path]
				if not x then x = { 0, 0 } T[path] = x end
				x[1] += dur
				x[2] += 1
			end
		end
	end
	it:Dispose()
	s:Dispose()
	local n = fmax - fmin + 1
	for _, x in T do x[1] /= n x[2] /= n end
	if cf then P.treme(nil) end
	return T, n
end
function P.mostra(T, prefixo, minimo, fundo)
	local L = {}
	for p, x in T do if (not prefixo or p:find(prefixo, 1, true)) and x[1] >= minimo then local _, prof = p:gsub(" > ", "") if prof <= (fundo or 99) then L[#L + 1] = { p = p, v = x[1], c = x[2], d = prof } end end end
	table.sort(L, function(a, b) return a.p < b.p end)
	local r = {}
	for _, l in L do r[#r + 1] = ("%s%s %.2f (%.1fx)"):format((" "):rep(l.d), l.p:match("([^>]+)$"), l.v, l.c) end
	return table.concat(r, "\n")
end
-- resumo: trabalho do processador principal que existe no jogo de verdade (sem espera da placa e sem o que é só do Studio)
function P.resumo(T)
	local s = { perform = 0, present = 0, bound = 0, loader = 0, fill = 0, s2d = 0, cena = 0, gui = 0, combate = 0, scripts = 0, prepare = 0, sombra = 0, luz = 0, fila = 0, desenho = 0, transp = 0 }
	for p, x in T do
		if p:find("> Perform$") or p == "Perform" then s.perform += x[1]
		elseif p:find("Perform > Present$") then s.present += x[1]
		elseif p:find("> PrepareBound$") then s.bound += x[1]
		elseif p:find("Script_Loader$") then s.loader += x[1]
		elseif p:find("fillGuiVertices$") then s.fill += x[1]
		elseif p:find("> Scene2D$") then s.s2d += x[1]
		elseif p:find("Perform > Scene$") then s.cena += x[1]
		elseif p:find("Script_CombatClient$") then s.combate += x[1]
		elseif p:find("PrepareBound > Prepare$") then s.prepare += x[1]
		elseif p:find("computeLightingPerform$") then s.luz += x[1]
		elseif p:find("> UpdateView$") then s.fila += x[1]
		elseif p:find("Scene > RenderView$") then s.desenho += x[1]
		elseif p:find("DefaultPass > Id_Transparent$") then s.transp += x[1]
		end
	end
	s.jogo = s.perform - s.present + s.bound - s.loader
	return s
end
function P.linhaResumo(s)
	return ("JOGO %.2f ms | cena %.2f (desenho %.2f, transparentes %.2f, luz %.2f, fila %.2f) | telas %.2f | Scene2D %.2f | preparar %.2f | CombatClient %.2f"):format(s.jogo, s.cena, s.desenho, s.transp, s.luz, s.fila, s.fill, s.s2d, s.prepare, s.combate)
end
-- referência de relógio: um laço fixo medido nos mesmos quadros (o processador muda de velocidade)
function P.refLiga()
	if P.refCon then return end
	P.refCon = RunS.PreRender:Connect(function() debug.profilebegin("REFERENCIA") local x = 0 for i = 1, 30000 do x += i % 7 end debug.profileend() P.refx = x end)
end
function P.ref(T) local s = 0 for p, x in T do if p:find("REFERENCIA$") then s += x[1] end end return s end
-- linha principal normalizada (ms * .35/ref)
function P.norma(cf, q, seg)
	P.refLiga()
	local T = P.principal(cf, q or 1, seg or .7, .6)
	local ref = P.ref(T)
	local s = P.resumo(T)
	s.jogo -= ref
	for n, v in s do s[n] = v * .35 / ref end
	s.ref = ref
	return s, T
end

-- tropeços: guarda o microprofiler de cada quadro demorado; P.tropecosFim() conta o que cada um fazia
function P.tropecos(limite, maximo)
	local LibMP = _G.LibMP
	LibMP.Control:SetFrameLimit(24) LibMP.Control:EnableProfiler(true) LibMP.Control:EnableCapture(true)
	local t0, pula = os.clock(), 0
	P.trop = { lista = {}, bufs = {}, n = 0, soma = 0, t0 = t0 }
	P.tropCon = RunS.PreRender:Connect(function(dt)
		if pula > 0 then pula -= 1 return end
		local x = P.trop
		x.n += 1 x.soma += dt
		if x.espera then -- a captura vem 3 quadros depois: o quadro demorado só fecha então
			x.espera[2] -= 1
			if x.espera[2] <= 0 then local rec = x.espera[1] x.espera = nil rec.buf = LibMP.Control:CaptureToBufferSync() x.bufs[#x.bufs + 1] = rec pula = 3 return end
		end
		if dt * 1000 > limite then
			local rec = { t = os.clock() - t0, dt = dt * 1000, m = tostring(game.ReplicatedStorage:GetAttribute("MatchPlaying")) .. (P.fase and (" " .. P.fase) or "") }
			x.lista[#x.lista + 1] = rec
			if #x.bufs < (maximo or 8) and not x.espera then x.espera = { rec, 11 } end
		end
	end)
end
function P.tropecosFim(minimo, linhas)
	if P.tropCon then P.tropCon:Disconnect() P.tropCon = nil end
	local LibMP, x, r = _G.LibMP, P.trop, {}
	r[#r + 1] = ("%d quadros em %.0f s (%.1f fps), %d demorados"):format(x.n, x.soma, x.n / x.soma, #x.lista)
	local l = {} for _, e in x.lista do l[#l + 1] = ("%.1fs:%.0fms(%s)"):format(e.t, e.dt, e.m) end
	r[#r + 1] = table.concat(l, " ", 1, math.min(#l, 40))
	for _, rec in x.bufs do
		local s = LibMP.Session.OpenFromBuffer(rec.buf)
		local ms = s:FetchGlobalDesc().TickToMsCpu
		local names, tn = {}, {}
		local function nome(id) local n = names[id] if not n then local d = s:FetchTimerDesc(id) n = d and d.TimerName or "?" names[id] = n end return n end
		local function tnome(id) local n = tn[id] if not n then local d = s:FetchThreadDesc(id) n = d and d.ThreadName or "?" tn[id] = n end return n end
		local it = s:CreateLogIterator() local st = it:GetState()
		it:Configure({ SkipEvents = true }) it:RewindTo(0, 0)
		local F, tot = {}, {}
		while it:Step() do
			if st:IsExit() and not st:ThreadStackIsUnderflowed() and not st:ThreadStackWasOverflowed() then
				local d = st:ThreadStackDepth() local el = it:GetCurrentThreadStackElement(d)
				if el then
					local dur = (st:Timestamp() - el:EnterTimestamp()) * ms
					local n0 = nome(st:TimerId())
					if dur >= (minimo or 3) and n0 ~= "Sleep" then
						local f = st:FrameId()
						local th = tnome(st:ThreadId())
						local path = n0 for i = d - 1, 0, -1 do local e = it:GetCurrentThreadStackElement(i) if e then path = nome(e:EnterTimerId()) .. " > " .. path end end
						F[f] = F[f] or {} F[f][#F[f] + 1] = { p = (th:find("Main") and "" or "[" .. th:sub(1, 12) .. "] ") .. path, v = dur, m = th:find("Main") ~= nil }
						if d == 0 and th:find("Main") then tot[f] = (tot[f] or 0) + dur end
					end
				end
			end
		end
		it:Dispose() s:Dispose()
		local bf, bt = nil, 0 for f, t in tot do if t > bt then bf, bt = f, t end end
		r[#r + 1] = ("== %.1f s: quadro de %.0f ms (%s), principal %.0f ms"):format(rec.t, rec.dt, rec.m, bt)
		local L = bf and F[bf] or {} table.sort(L, function(a, b) return a.v > b.v end)
		for i = 1, math.min(#L, linhas or 14) do r[#r + 1] = ("   %.1f %s"):format(L[i].v, L[i].p:sub(-150)) end
	end
	return table.concat(r, "\n")
end

-- a fase dos tropeços = a última tecla ou clique
function P.ouve()
	local UIS = game:GetService("UserInputService")
	local t0 = os.clock()
	P.teclas = {}
	UIS.InputBegan:Connect(function(i)
		local n = i.KeyCode ~= Enum.KeyCode.Unknown and i.KeyCode.Name or i.UserInputType.Name
		P.fase = n
		P.teclas[#P.teclas + 1] = ("%.1f %s"):format(os.clock() - (P.trop and P.trop.t0 or t0), n)
	end)
end

-- comparador de fotos (scratchpad/opt/comparar.py): um código de cor no canto diz quando a cena está pronta
function P.codigo(i)
	local pl = game.Players.LocalPlayer
	local gui = pl.PlayerGui:FindFirstChild("TESTE_CODIGO")
	if not gui then
		gui = Instance.new("ScreenGui") gui.Name = "TESTE_CODIGO" gui.IgnoreGuiInset = true gui.DisplayOrder = 9999 gui.ResetOnSpawn = false
		local q = Instance.new("Frame") q.Name = "Q" q.BorderSizePixel = 0 q.AnchorPoint = Vector2.new(0, 1) q.Position = UDim2.new(0, 0, 1, 0) q.Size = UDim2.fromOffset(80, 60) q.Parent = gui
		gui.Parent = pl.PlayerGui
	end
	gui.Q.BackgroundColor3 = if i then Color3.fromRGB(i, 255 - i, 128) else Color3.new()
end
function P.fotos(nomes, nivel, espera)
	local pl = game.Players.LocalPlayer
	P.codigo(nil)
	local on = {}
	for _, g in pl.PlayerGui:GetChildren() do if g:IsA("ScreenGui") and g.Name ~= "TESTE_CODIGO" and g.Enabled then on[#on + 1] = g g.Enabled = false end end
	P.q(nivel) pl:SetAttribute("SettingOptimization", false) task.wait(1.5)
	for i, v in nomes do
		P.cam(typeof(v) == "CFrame" and v or P.views[v]) task.wait(1.1)
		P.codigo(10 + 3 * (i - 1)) task.wait(.45) P.codigo(nil) task.wait(.1) P.codigo(11 + 3 * (i - 1)) task.wait(.45) P.codigo(nil)
	end
	pl:SetAttribute("SettingOptimization", true)
	for i, v in nomes do P.cam(typeof(v) == "CFrame" and v or P.views[v]) task.wait(espera or 3.2) P.codigo(12 + 3 * (i - 1)) task.wait(.45) P.codigo(nil) end
	local st = tostring(pl:GetAttribute("OptimizerStats"))
	P.codigo(9) task.wait(.6) P.codigo(nil) P.cam(nil) P.q(1)
	for _, g in on do g.Enabled = true end
	return st
end
-- corte de câmera: triângulos por quadro logo depois do pulo de `de` para `para`
function P.corte(de, para, antes, n)
	P.cam(de) task.wait(antes or 6)
	local alvo = nil
	RunS:BindToRenderStep("TESTE_CORTE", Enum.RenderPriority.Last.Value + 0, function() if alvo then workspace.CurrentCamera.CFrame = alvo end end)
	RunS.PreRender:Wait() alvo = para
	local t = {}
	for i = 1, n or 14 do RunS.PreRender:Wait() t[i] = ("%.0f"):format(S.SceneTriangleCount / 1000) end
	task.wait(.5) t[#t + 1] = ("... %.0f"):format(S.SceneTriangleCount / 1000)
	RunS:UnbindFromRenderStep("TESTE_CORTE") P.cam(nil)
	return table.concat(t, " ")
end

-- (no lugar da primeira versão) o que fazia cada quadro demorado: todos os escopos >= minimo ms de todas as linhas, sem repetir caminho
function P.tropecosFim(minimo, linhas)
	if P.tropCon then P.tropCon:Disconnect() P.tropCon = nil end
	local LibMP, x, r = _G.LibMP, P.trop, {}
	r[#r + 1] = ("%d quadros em %.0f s (%.1f fps), %d demorados"):format(x.n, x.soma, x.n / x.soma, #x.lista)
	local l = {} for _, e in x.lista do l[#l + 1] = ("%.1fs:%.0fms(%s)"):format(e.t, e.dt, e.m) end
	r[#r + 1] = table.concat(l, " ", 1, math.min(#l, 40))
	for _, rec in x.bufs do
		local s = LibMP.Session.OpenFromBuffer(rec.buf)
		local ms = s:FetchGlobalDesc().TickToMsCpu
		local names, tn = {}, {}
		local function nome(id) local n = names[id] if not n then local d = s:FetchTimerDesc(id) n = d and d.TimerName or "?" names[id] = n end return n end
		local function tnome(id) local n = tn[id] if not n then local d = s:FetchThreadDesc(id) n = d and d.ThreadName or "?" tn[id] = n end return n end
		local it = s:CreateLogIterator() local st = it:GetState()
		it:Configure({ SkipEvents = true }) it:RewindTo(0, 0)
		local V = {}
		while it:Step() do
			if st:IsExit() and not st:ThreadStackIsUnderflowed() and not st:ThreadStackWasOverflowed() then
				local d = st:ThreadStackDepth() local el = it:GetCurrentThreadStackElement(d)
				if el then
					local dur = (st:Timestamp() - el:EnterTimestamp()) * ms
					local n0 = nome(st:TimerId())
					if dur >= minimo and n0 ~= "Sleep" then
						local path = n0 for i = d - 1, 0, -1 do local e = it:GetCurrentThreadStackElement(i) if e then path = nome(e:EnterTimerId()) .. " > " .. path end end
						V[#V + 1] = { v = dur, p = "[" .. tnome(st:ThreadId()):sub(1, 14) .. "] " .. path, f = st:FrameId() }
					end
				end
			end
		end
		it:Dispose() s:Dispose()
		r[#r + 1] = ("== %.1f s: quadro de %.0f ms (%s)"):format(rec.t, rec.dt, rec.m)
		table.sort(V, function(a, b) return a.v > b.v end)
		local vistos, n = {}, 0
		for _, e in V do if not vistos[e.p] then vistos[e.p] = true n += 1 if n <= linhas then r[#r + 1] = ("   %.1f %s"):format(e.v, e.p:sub(-170)) end end end
	end
	return table.concat(r, "\n")
end

-- prova das pegadas escondidas: a câmera anda e pula; toda folha apagada tem de estar atrás de um bloco opaco (o raio só enxerga os opacos que existem no início)
function P.provaPegadas(seg, troca, soParede)
	local RunS = game:GetService("RunService")
	local fol = workspace:WaitForChild("PlacedItems")
	local S, op = {}, {}
	for _, d in workspace.Footprints:GetDescendants() do if d:IsA("SurfaceGui") then S[#S + 1] = d end end
	for _, h in fol:GetDescendants() do if h:IsA("Part") and h.Transparency == 0 and h.Material ~= Enum.Material.Glass and h.Material ~= Enum.Material.ForceField and h.Shape == Enum.PartType.Block then op[#op + 1] = h end end
	local rp = RaycastParams.new() rp.FilterType = Enum.RaycastFilterType.Include rp.FilterDescendantsInstances = op
	local rnd = Random.new(5)
	local x = { quadros = 0, vistas = 0, linhas = 0, furos = 0, trocas = 0, ex = {}, antes = {}, ini = #fol:GetChildren() }
	local fase, t0, cf = 0, os.clock(), P.views.base
	RunS:BindToRenderStep("PROVA_CAM", Enum.RenderPriority.Camera.Value + 5, function()
		local t = os.clock() - t0 local k = math.floor(t / troca)
		if k ~= fase then fase = k local ln = { "base", "torreta", "entrada", "defesa", "mapa", "spawn", "chao" } cf = P.views[ln[k % #ln + 1]] end
		workspace.CurrentCamera.CFrame = cf * CFrame.new(math.sin(t * 2.1) * 4, math.sin(t * 1.7) * 1, math.cos(t * 1.3) * 4) * CFrame.Angles(0, math.sin(t * 1.9) * 1.2, 0)
	end)
	local con = RunS.PreRender:Connect(function() -- roda depois dos avisos do motor e antes do desenho
		x.quadros += 1
		local eye = workspace.CurrentCamera.CFrame.Position
		for _, g in S do
			local on = g.Enabled
			if x.antes[g] ~= nil and x.antes[g] ~= on then x.trocas += 1 end
			x.antes[g] = on
			if not on and g.Parent then
				x.vistas += 1
				local p = g.Parent local c = p.Position local hx, hz = p.Size.X / 2, p.Size.Z / 2 local y = c.Y + p.Size.Y / 2
				for i, q in { Vector3.new(c.X - hx, y, c.Z - hz), Vector3.new(c.X + hx, y, c.Z - hz), Vector3.new(c.X - hx, y, c.Z + hz), Vector3.new(c.X + hx, y, c.Z + hz), Vector3.new(c.X + rnd:NextNumber(-hx, hx), y, c.Z + rnd:NextNumber(-hz, hz)) } do
					x.linhas += 1
					local d = q - eye
					if not workspace:Raycast(eye, d * (1 - .02 / d.Magnitude), rp) then
						x.furos += 1
						if #x.ex < 8 then x.ex[#x.ex + 1] = ("quadro %d ponto %d quebras %s folha %s olho %s"):format(x.quadros, i, tostring(workspace:GetAttribute("QUEBRAS")), tostring(c), tostring(eye)) end
					end
				end
			end
		end
	end)
	task.wait(seg)
	RunS:UnbindFromRenderStep("PROVA_CAM") con:Disconnect()
	return ("%d folhas, quebras %s, itens %d -> %d | %d quadros, %d folhas apagadas vistas, %d linhas, %d furos, %d trocas\n%s"):format(#S, tostring(workspace:GetAttribute("QUEBRAS")), x.ini, #fol:GetChildren(), x.quadros, x.vistas, x.linhas, x.furos, x.trocas, table.concat(x.ex, "\n"))
end

-- PROVA FINAL: câmera em movimento, cada qualidade e vista; devolve uma linha por vista: q vista fps gpu cpu p95 desenhos triângulos
P.provaVistas = { "base", "entrada", "defesa", "spawn", "torreta", "mapa", "chao" }
function P.prova(qs, seg, marca)
	local St = game:GetService("Stats")
	local r = {}
	for _, q in qs do
		P.q(q) task.wait(1.2)
		for _, nome in P.provaVistas do
			P.treme(P.views[nome]) task.wait(.7)
			local n, g, c, soma, ds = 0, 0, 0, 0, {}
			while soma < seg do
				local dt = RunS.PreRender:Wait()
				n += 1 soma += dt g += St.RenderGPUFrameTime * 1000 c += St.RenderCPUFrameTime * 1000 ds[#ds + 1] = dt * 1000
			end
			table.sort(ds)
			r[#r + 1] = ("%s %d %s %.1f %.2f %.2f %.1f %d %d"):format(marca, q, nome, n / soma, g / n, c / n, ds[math.ceil(#ds * .95)], St.SceneDrawcallCount, St.SceneTriangleCount)
		end
	end
	P.treme(nil) P.q(1)
	for _, l in r do print("PROVA|" .. l) end
	return #r .. " linhas de " .. marca
end
-- o trabalho do processador (linha principal) por quadro na qualidade 1, em ms corrigidos pela referência
function P.provaCPU(marca)
	local r = {}
	for _, nome in { "base", "entrada", "defesa", "spawn", "mapa" } do
		local s = P.norma(P.views[nome], 1, .8)
		r[#r + 1] = ("%s cpu %s jogo %.2f combate %.2f s2d %.2f fill %.2f ref %.3f"):format(marca, nome, s.jogo or 0, s.combate or 0, s.s2d or 0, s.fill or 0, s.ref)
	end
	if P.refCon then P.refCon:Disconnect() P.refCon = nil end
	P.treme(nil)
	for _, l in r do print("PROVA|" .. l) end
	return #r .. " linhas de cpu " .. marca
end
-- confere que versão está rodando no cliente
function P.versao()
	local ps = game.Players.LocalPlayer.PlayerScripts
	local vm = workspace.CurrentCamera:FindFirstChild("CombatViewModel") local w = 0
	if vm then for _, d in vm:GetDescendants() do if d:IsA("Weld") then w += 1 end end end
	local ok, src = pcall(function() return ps.CombatClient.Source end)
	return ("soldas na arma %d | CombatClient %s | %s"):format(w, ok and (#src .. (src:find("foesNow") and " novo" or " antigo")) or "?", tostring(game.Players.LocalPlayer:GetAttribute("OptimizerStats")))
end

-- todos os scripts (cliente e servidor), em todas as linhas de execução: ms por segundo, vezes por segundo e a maior vez.
-- junta 'janelas' pedaços do gravador (cada um com os últimos ~0,5 a 1 s)
function P.scripts(janelas, minimo)
	local LibMP = _G.LibMP
	local S, W, total = {}, {}, 0
	for _ = 1, janelas do
		task.wait(1.1)
		local s = LibMP.Session.OpenFromLiveData()
		local ms = s:FetchGlobalDesc().TickToMsCpu
		local names, tn = {}, {}
		local function nome(id) local n = names[id] if not n then local d = s:FetchTimerDesc(id) n = d and d.TimerName or "?" names[id] = n end return n end
		local function tnome(id) local n = tn[id] if not n then local d = s:FetchThreadDesc(id) n = d and d.ThreadName or "?" tn[id] = n end return n end
		local it = s:CreateLogIterator() local st = it:GetState()
		it:Configure({ SkipEvents = true }) it:RewindTo(0, 0)
		local a, b
		while it:Step() do
			local t = st:Timestamp()
			if t and t > 0 then if not a or t < a then a = t end if not b or t > b then b = t end end
			if st:IsExit() and not st:ThreadStackIsUnderflowed() and not st:ThreadStackWasOverflowed() then
				local d = st:ThreadStackDepth() local el = it:GetCurrentThreadStackElement(d)
				if el then
					local n = nome(st:TimerId())
					local v = (t - el:EnterTimestamp()) * ms
					if n:sub(1, 7) == "Script_" then
						local x = S[n] or { 0, 0, 0 } S[n] = x x[1] += v x[2] += 1 if v > x[3] then x[3] = v end
					elseif d <= 3 and v > .02 then
						local th = tnome(st:ThreadId()):find("Main") and "principal" or tnome(st:ThreadId()):find("Worker") and "trabalhadores" or tnome(st:ThreadId())
						local p = th .. " | " .. d .. " " .. n
						local x = W[p] or { 0, 0, 0 } W[p] = x x[1] += v x[2] += 1 if v > x[3] then x[3] = v end
					end
				end
			end
		end
		total += (b - a) * ms / 1000
		it:Dispose() s:Dispose()
		task.wait()
	end
	local function lista(T, titulo, maximo)
		local l = {} for n, x in T do if x[1] / total >= minimo then l[#l + 1] = { n = n, x = x } end end
		table.sort(l, function(p, q) return p.x[1] > q.x[1] end)
		local r = { titulo } for i = 1, math.min(#l, maximo) do local e = l[i] r[#r + 1] = ("  %6.1f ms/s  %6.1f vezes/s  maior %5.1f ms  %s"):format(e.x[1] / total, e.x[2] / total, e.x[3], e.n) end
		return table.concat(r, "\n")
	end
	return ("%.1f s de gravação\n"):format(total) .. lista(S, "SCRIPTS", 26) .. "\n" .. lista(W, "MOTOR", 40)
end

-- LIMITE: quanto se ganharia se tudo o que não aparece na tela nesta vista saísse da cena (raios de 5 em 5 pontos)
function P.limite(vista, qs, voltas)
	local cam = workspace.CurrentCamera
	local char = game.Players.LocalPlayer.Character
	P.cam(P.views[vista]) task.wait(3)
	local vis, vs, raios = {}, cam.ViewportSize, 0
	local pr = RaycastParams.new() pr.FilterType = Enum.RaycastFilterType.Exclude pr.FilterDescendantsInstances = { char, cam }
	for px = 1, vs.X, 5 do
		for py = 1, vs.Y, 5 do
			local ray = cam:ViewportPointToRay(px, py)
			local o, d = ray.Origin, ray.Direction
			for _ = 1, 10 do
				local h = workspace:Raycast(o, d * 3000, pr) raios += 1
				if not h then break end
				vis[h.Instance] = true
				if h.Instance.Transparency < .02 and h.Instance.Material ~= Enum.Material.Glass then break end
				o = h.Position + d * .03
			end
		end
		if px % 100 == 1 then task.wait() end
	end
	local nao, antes = {}, {}
	for _, d in workspace:GetDescendants() do
		if d:IsA("BasePart") and d.Transparency < 1 and d ~= workspace.Terrain and not d:IsDescendantOf(char) and not d:IsDescendantOf(cam) then
			if not d.CanQuery then antes[d] = d.Parent elseif not vis[d] then nao[#nao + 1] = d end
		end
	end
	local pasta = Instance.new("Folder") pasta.Name = "TEMP_NAO_VISTAS"
	local function copia(d)
		local a = d.Archivable d.Archivable = true local c = d:Clone() d.Archivable = a
		if c then
			for _, x in c:GetDescendants() do if x:IsA("BasePart") or x:IsA("LuaSourceContainer") or x:IsA("Sound") then x:Destroy() end end
			c.Anchored = true c.CanCollide = false c.CanTouch = false c.CanQuery = false c.Parent = pasta
		end
	end
	for i, d in nao do copia(d) if i % 300 == 0 then task.wait() end end
	local pais = {}
	for i, d in nao do if d.Parent then pais[d] = d.Parent d.Parent = nil end if i % 300 == 0 then task.wait() end end
	task.wait(1.5)
	local mi = 0
	for d in antes do if d.Parent == nil then mi += 1 copia(d) end end
	local nv = 0 for _ in vis do nv += 1 end
	local R = { ("%s: %d raios, vistas %d peças, não vistas %d (+%d miolos)"):format(vista, raios, nv, #nao, mi) }
	for _, q in qs do
		P.q(q) task.wait(1.2) P.treme(P.views[vista]) task.wait(.8)
		R[#R + 1] = "q" .. q .. P.alterna("só o que se vê", function() pasta.Parent = nil end, function() pasta.Parent = workspace end, voltas, .45, .5)
	end
	pasta:Destroy() P.treme(nil) P.q(1) P.cam(P.views[vista])
	for i, d in nao do if pais[d] then d.Parent = pais[d] end if i % 300 == 0 then task.wait() end end
	task.wait(1) P.cam(nil)
	return table.concat(R, "\n")
end

-- TRAVADAS: quadros acima de 100 ms numa janela, com o otimizador ligado ou desligado (usar na ordem ligado, desligado, desligado, ligado)
function P.travadas(ligado, seg, vista)
	local pl = game.Players.LocalPlayer
	P.q(1) pl:SetAttribute("SettingOptimization", ligado) P.treme(P.views[vista or "base"]) task.wait(4)
	local t, n, l, h, ant = 0, 0, {}, {}, nil
	while t < (seg or 56) do
		local dt = RunS.PreRender:Wait() t += dt n += 1
		if dt > .1 then l[#l + 1] = ("%.1f:%.0f"):format(t, dt * 1000) end
		if n % 10 == 0 then
			local s = tostring(pl:GetAttribute("OptimizerStats")):match("HiddenGround (%d+)") or "-"
			if s ~= ant then h[#h + 1] = ("%.1f=%s"):format(t, s) ant = s end
		end
	end
	P.treme(nil)
	return ("%s: %.1f fps em %.0f s | acima de 100 ms: %d (%s) | HiddenGround: %s"):format(ligado and "LIGADO" or "DESLIGADO", n / t, t, #l, table.concat(l, " "), table.concat(h, " "))
end

-- FOTOS de uma troca qualquer (antes e agora são funções), para o comparar_fotos.py. Para a mesma foto, tirar as nuvens da cena: elas andam
function P.fotosDe(nomes, nivel, espera, antes, agora)
	local pl = game.Players.LocalPlayer
	P.codigo(nil)
	local on = {}
	for _, g in pl.PlayerGui:GetChildren() do if g:IsA("ScreenGui") and g.Name ~= "TESTE_CODIGO" and g.Enabled then on[#on + 1] = g g.Enabled = false end end
	P.q(nivel) antes() task.wait(1.5)
	for i, v in nomes do
		P.cam(P.views[v]) task.wait(espera)
		P.codigo(10 + 3 * (i - 1)) task.wait(.45) P.codigo(nil) task.wait(.1) P.codigo(11 + 3 * (i - 1)) task.wait(.45) P.codigo(nil)
	end
	agora() task.wait(1.5)
	for i, v in nomes do P.cam(P.views[v]) task.wait(espera) P.codigo(12 + 3 * (i - 1)) task.wait(.45) P.codigo(nil) end
	P.codigo(9) task.wait(.6) P.codigo(nil) antes() P.cam(nil) P.q(1)
	for _, g in on do g.Enabled = true end
	return "pronto"
end

-- ORDEM DE DESENHO por material (D-249): os miolos e as placas dependem de o plástico ser desenhado primeiro. Ex.: P.order({"SmoothPlastic","WoodPlanks"},{"SmoothPlastic","WoodPlanks"})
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

return P
