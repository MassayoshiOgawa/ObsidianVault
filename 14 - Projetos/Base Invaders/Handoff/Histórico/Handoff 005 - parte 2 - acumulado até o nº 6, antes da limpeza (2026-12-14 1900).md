---
tipo: handoff
status: arquivado
verificacao: parcial (conferido no Studio em 2026-12-11; o Studio é a verdade se divergir)
projeto: Base Invaders
numero: 5
criado: 2026-12-11
atualizado: 2026-12-14
resumo: Parte 2 do handoff: mapa dos scripts e remotos do Studio, regras de validação, receitas de teste, armadilhas e fluxo de trabalho
tags: [roblox, handoff, continuidade, base-invaders, técnico]
---
# Handoff nº 5 · parte 2: detalhes técnicos · Base Invaders

Parte 1 (leia primeiro): [[14 - Projetos/Base Invaders/Handoff/Handoff]]. Esta parte existe para o chat novo **começar a mexer no Studio sem redescobrir nada**. Índice completo de scripts: [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]]. Se algo aqui divergir do Studio, **vale o Studio**; corrija o Vault.

## 1. Fluxo de trabalho combinado com o usuário
1. Descobrir o jogo e ler o handoff; `list_roblox_studios` (o `studio_id` muda); `git status` e `git log -3` do Vault.
2. Responder em 3 a 4 linhas: onde estamos, o que falta o usuário fazer, o próximo passo; perguntar o que ele quer fazer.
3. Para implementar: skill `roblox-implementar-testar` (perguntar o que não foi dito, implementar em Edit, testar no Play, z-fighting, limpar, registrar). Para registrar, handoff e commit: skill `vault-roblox`.
4. Lista de tarefas e `wrap_up` no fim de cada turno (regra do app). Mensagem final **em português**, completa.
5. O usuário sai e volta por limite de uso; ele pode pedir "faça o handoff" a qualquer momento (guia 09).

## 2. Lugar e mapa físico
- Lugar "Invasores da Base", placeId `78887852201083`, universeId `10784126123`. R6 pelo Studio (nunca por script).
- Plataforma de construção `Workspace.Small` (marcada com a tag `BuildBase`): centro (-108, 1.5, -14), tamanho 120x1x60, **topo y = 2**, x de -168 a -48, z de -44 a 16. Existem também `ReplicatedStorage.BaseSizes.Medium` e `Big` (modelos de tamanho; **só a Small existe no mapa**). Altura máxima do topo da construção acima do topo da plataforma: Small 24, Medium 44, Big 56.
- Ilha flutuante em volta (`MapIsland`, `Trees`, `TreesAroundBig`, `Bushes`, `BushesAroundMap`, `Terrain`, `SpawnLocation`); gerador em `ServerStorage/MapTools/IslandGenerator` (ferramenta de edição; tem comentários em português, não é texto do jogador).
- **Vitrine de Modelos** (bloco de vitrine, **girada 90°**): área útil x 165 a 333, z -166 a 110, topo y = 5; toda criação nova vai **em cima dela** (conferir por raio que a Vitrine está embaixo). `Workspace.VitrineFormatos` guarda 9 formas e a treliça de mostruário.

## 3. Sistema de construção (scripts no Studio)
| Onde | O que faz |
|---|---|
| `ServerScriptService/BuildServer` (Script) | Servidor decide tudo: colocar, apagar, esticar, mover, girar; baldes de pedidos por jogador; limite por item (`MaxPerPlayer`) |
| `ReplicatedStorage/Build/BuildConfig` | **Todos os valores**: grade, alcance, alturas, ferramentas e categorias, itens, mensagens (inglês) |
| `.../BuildGrid` | Cálculo da posição na grade e **`BuildGrid.validate(item, placement, character, isServer, ignore?, floating?)`** |
| `.../BuildStretch` | Regras de esticar (só categoria `Blocks`); tem a própria checagem de apoio |
| `.../BuildMove` | Regras de mover e girar: `placement`, `isWholeCells`, `quarterTurn`, `rotatedBox`, `rotatedPivot` |
| `.../BuildPick`, `BuildTapDetector`, `BuildState` | Mira por raio, toque x arrasto, estado do cliente (ferramenta equipada, categoria) |
| `.../Templates` | Modelos dos itens (nome do modelo = `Id` do item) |
| `.../Remotes` | `PlaceItem`, `PlaceResult`, `RemoveItem`, `StretchItem`, `MoveItem`, `RotateItem` |
| `StarterPlayerScripts/BuildClient`, `DeleteClient`, `StretchClient`, `MoveClient` | Clientes de cada ferramenta (fantasma, alças, arrasto, toque) |
| `StarterGui/BuildGui/BuildGuiController` | Painel esquerdo: mostra só as categorias da ferramenta equipada |
| `StarterPack/{Build, Delete, Stretch, Move}` (a Shape saiu, D-147) | Ferramentas (atributo `BuildTool`; `RequiresHandle = false`) |

**Assinaturas dos remotos (cliente para servidor):** `PlaceItem(itemId, centro, yawIndex, gridY)` · `RemoveItem(item)` · `StretchItem(parte, eixo, sinal, comprimento)` · `MoveItem(item, novoCentro)` · `RotateItem(item, eixo 1..3, sinal ±1)`.
**Itens colocados** ficam em `Workspace/PlacedItems` com atributos `ItemId`, `OwnerUserId`, `BoxCenter`, `BoxSize`, `GridY`.

**Cadeia de validação** (`BuildGrid.validate`): limites do mundo, **OffBase**, **TooTall**, **Misaligned** (grade do item), jogador existe (**NoCharacter**), alcance (**TooFar**), espaço livre (**Blocked**), jogador no caminho (**PlayerInWay**), **NoSupport** (precisa tocar algo). `ignore` = item que se move (não conta como obstáculo nem apoio). **`floating = true` pula o apoio**; a Move usa isso (D-051), Build e Shape não.

**Itens (BuildConfig.Items), todos com Grid 1 (D-144, D-146):** Blocks: `Wood`, `Stone`, `Glass`, `BreakableBlock` (cubos 4x4x4); Utilities: `Door`, `MainSpawn`, `MySpawn`, `Lamp`, `Diamond`, `Truss`; Hostile: `TripodTurret`, `Landmine`, `BarbedWireBlock`; variantes (categoria `Shapes`, sem aba, com `Family` = bloco que as abre): `WoodRamp/WoodStairs` e as de `Stone` e `Glass`. **Lajes não existem mais.** Só a categoria `Blocks` estica. Categorias têm campo `Tool`; as de `Move` são os **modos** Move e Rotate (sem itens).
**Para criar um item novo:** modelo em `Templates` com o `Id`, linha em `Items` (categoria, grade, `Footprint` se precisar, `MaxPerPlayer` se limitado), conferir z-fighting, e (se for bloco) decidir se entra em `Blocks` (então estica).

## 4. Regras de jogo já fixas (não reabrir)
Medidas em múltiplos de 4 (cada item tem a sua grade) · blocos de construção **ancorados** (D-008) · **sem z-fighting** (D-011) · tudo funciona em **PC e celular** (UI com Scale + `UIAspectRatioConstraint`) · **servidor decide** · valores em um ModuleScript por sistema · sem limite global de blocos (D-040/D-042), só `MaxPerPlayer` por item especial · ataque em 1ª pessoa travada, 3ª só na construção (D-041; Fase 3) · lobby é só uma tela e há **teste de validação da base** (D-039; Fase 5B) · **formato de dados da base** (D-037): como a Move permite giro completo, ao salvar guardar a **orientação inteira** (24 possibilidades de 90°), não só `yaw` 0 a 3.

## 5. Receitas de teste (Play, via `execute_luau`)
- **Preparar:** Cliente: `lp.Character.HumanoidRootPart.CFrame = CFrame.new(-90, 6, -14)`; esperar 1 s. Dentro do alcance (60 studs) da plataforma.
- **Colocar:** `Remotes.PlaceItem:FireServer("Wood", Vector3.new(-98, 4, -14), 0, 2)`; um bloco em cima: centro y 8, `gridY` 6.
- **Mover:** achar o item em `workspace.PlacedItems` e `Remotes.MoveItem:FireServer(item, novoCentro)` (só em células inteiras da grade do item; o servidor responde na posição do `Pivot`).
- **Validar sem remote:** `BuildGrid.validate(def, BuildMove.placement(centro, tamanho, gridY), character, false, nil, true)`.
- **Entrada real:** `user_mouse_input` (ver armadilhas). **Nunca** parar o Play que o usuário iniciou; pare só o que eu iniciei. Depois do teste, nada fica (itens de Play somem).

## 6. Armadilhas (nota completa: [[12 - Boas Práticas/Testar no Studio (Dicas e Armadilhas)]])
- Mouse sintético: coordenadas **y = y da viewport − 58**; clique = down, esperar 100 a 200 ms, up; `instance_path` começa em `LocalPlayer.`.
- `execute_luau` no **Cliente** tem cópia própria dos módulos: não confie em `require(BuildState)` para o estado real. **Em Edit, `require` pode devolver módulo antigo em cache**; para conferir `BuildConfig`, leia o texto com `script_read` (nome do parâmetro final: `end_line_one_indexed_inclusive`).
- `screen_capture` **não desenha** `HandleAdornment` (setas, anéis, bolinhas); só o usuário vê o visual. Parâmetros de câmera são listas `[x, y, z]`.
- Editar script **só fora do Play**. `;(` logo depois de `else`/`then` é erro de sintaxe e derruba o `BuildServer` inteiro (nada é colocado; o erro aparece só no Console).
- `Vector3:ToString()` não existe (use `tostring`). `script_grep` pode falhar em achar texto: confirme lendo o script.
- A barra de Tools do Roblox mostra a **tradução automática** do idioma do usuário se ela estiver ligada nas configurações de Localização do jogo (o usuário desligou em 2026-12-11).

## 7. O que ainda não foi testado ou decidido
- **Celular:** Shape, Stretch, Move, altura (o usuário testou colocar/apagar/esticar e não viu problema). Setas e anéis da Move: o usuário usou no PC e disse que funciona.
- Move: itens **em cima** de um item movido **ficam parados** (podem ficar flutuando); não dito se devem ir junto (P-018). Em anéis que se cruzam, a escolha do anel é a mais próxima.
- Giro de itens com lógica (porta, torreta, mina, arame) ainda sem teste dedicado; portas, minas, arame e torretas **não têm script de função ainda** (só modelo): Fase 2.
- Plataformas Medium e Big não existem no mapa; progressão e liberação na Fase 9.

## 8. Próximos passos do mapa (depois do 1.3 atual)
1.3: novos tipos de bloco → bloco quebrável → bloco de luz → 1.4 fechamento da Fase 1 (teste PC e celular, documentação, validação do usuário). Depois **Fase 2** (porta funcional, mina, arame, torreta, luz). Mapa completo: [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]].

## 9. Porta e prompt (novo no handoff nº 3)
- **Porta** (`DoorServer`, `DoorClient`, `ReplicatedStorage/Build/DoorConfig`; molde `Templates/Door`; tag `Door`): `Frame/DoorPivot` (+Z é a frente), `Leaf` (folha com `HingePivot`, `PromptOpen` tecla E e `PromptLock` tecla F). Atributos no modelo: `IsOpen`, `IsLocked`, `LockedSide`. O servidor decide tudo; o `DoorClient` decide texto e cor por jogador (atributo `AccentColor`, só no cliente). Nota: [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Porta]].
- **Prompt principal** (`ReplicatedStorage/Prompt/PromptConfig` e `PromptTemplate`, `StarterPlayerScripts/PromptClient`): vale para todo `ProximityPrompt` com `Style = Custom`; atributos `PromptScale` e `AccentColor`. Nota: [[12 - Boas Práticas/Estilo do ProximityPrompt (Reticle)]]. Candidatos arquivados em `ServerStorage/PromptStyleCandidates`.
- **Armadilha de teste:** o prompt só aparece se a peça estiver **na tela**. Com `execute_luau`, fixe a câmera: `cam.CameraType = Scriptable` e `RunService:BindToRenderStep("TestCam", Camera.Value + 1, ...)` (some quando o script termina; recrie a cada chamada). `screen_capture` no Play **não mostra a interface**; confira por `AbsoluteSize`, textos e cores.
- Teste da porta: item `Door`, `PlaceItem:FireServer("Door", Vector3.new(-98, 6, -14), 0, 2)`; teclas reais com `user_keyboard_input` (keyDown, esperar 150 ms, keyUp).

## 10. Novidades técnicas do handoff nº 4 (2026-12-12; o resto desta parte 2 ainda vale)
- **Atenção:** as seções 7 e 8 acima estão **desatualizadas** (falam de antes da porta, mina, torreta, armas e saves). O estado de verdade está em `vault proximo`, no `05 - Mapa do Projeto` e nos mapas de código: [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]] (Construção, Itens e Combate, Mapa e Cenário, Lobby).
- **Saves:** `SaveServer`, `BaseSerializer`, `ReplicatedStorage/Build/SaveConfig`, `ReplicatedStorage/Save/Remotes`, `ServerStorage/RefillWeapons`, `StarterGui/SaveGui`. Formato v1 e chaves do DataStore na nota do sistema. O Studio com acesso às APIs desligado cai num modo de memória. `ReplicatedStorage/UI/UIStyle` é o módulo de estilo D-069.
- **Lobby (place `104096778273519`):** `StarterGui/LobbyBackground`, `LobbyGui` (`Canvas` 1672x941, `LobbyUIConfig`, `LobbyUIController`). Atributo `ForcePhone` no `LobbyGui` liga o layout de celular para teste no PC. Cada botão grande é `Shadow` + `Content` + `Hit`; ligar funções no `Hit.Activated`.
- **Duas janelas do Studio:** sempre passar o `studio_id` certo. `open_place` abre um place numa janela vazia.
- **Armadilhas novas:** `FontWeight.Black` não existe (use `Heavy`); `CanvasGroup` não recortou filhos girados, `Frame` com `ClipsDescendants` sim; um `TextLabel` chamado `Name` não é acessível por `.Name`; `ScrollingFrame.CanvasSize` em Scale é relativo ao pai; o hook do RTK pode condensar a saída de comandos (`rtk bypass <cmd>` se vier vazia ou estranha).
- **Teste de UI:** `user_mouse_input` com `instance_path` `LocalPlayer.PlayerGui...` para hover e clique; as abas e a rolagem funcionaram.

## 11. Novidades técnicas do handoff nº 5 (2026-12-12, D-095 a D-148)
- **Onde ler o código novo:** `vault buscar NomeDoScript` e os mapas `Mapa de Código - Construção`, `Mapa de Código - HUD e Partida (Ajustes de D-134 a D-137)` e `Mapa de Código - Lobby`. Estado da partida: `Sistema - Partida (Papéis, Timer e Fim)`.
- **Partida:** `MatchQueueServer` (papéis, timer, fim só pelo diamante/tempo, `LeaveMatch`, spawns do defensor, **pulo zerado** com `JumpPower/JumpHeight` guardados em `m.jump`), `MatchClient`, `MatchConfig`, `QueueStore` (no Lobby). Atributos em `ReplicatedStorage`: `MatchPlaying`, `MatchOver`, `MatchEndsAt`, `MatchDirty`, `TrapsLive`, `BaseTestActive`, `MatchQueueActive`. Chaves de teste só em tempo de execução: `TestMatchSeconds`, `TestKeepMatchOpen`, `TestStartNow`; `TestOwnerIsAttacker` deve ficar vazio.
- **Construção:** `BuildHistory` (desfazer/refazer por base, em `ServerScriptService`), `BuildAccess` (quem mexe em qual base), `BuildState` (`familyId`, `yawOffset`), `BuildGrid.compute(..., yawOffset)`, `BuildConfig` (`Family`, `PerPlayerLimit`, `BaseLimits`, `History*`). Registros do save levam `w` (quem construiu) e `h` (histórico).
- **Saves:** DataStore `BaseSaves_v1`, meta `u<UserId>`, slot `u<UserId>_s<n>`; o slot só existe se o jogador criar (D-139); autosave só no slot ativo e não durante `MatchDirty`. Chamadas ao DataStore só funcionam no **Play (Servidor)**, não em Edit. Itens desconhecidos num save (ex.: lajes antigas) são pulados e contados.
- **Armadilhas novas:** `script_grep` aceita um termo simples (sem `|`); `firesignal` não existe no `execute_luau`: use `user_mouse_input` com `instance_path` (`LocalPlayer.PlayerGui.BuildGui.Panel.Body.Grid.Wood`); o fantasma da construção fica em `Workspace/BuildGhost`; ao testar a tecla R leia o `GetPivot()` do fantasma; testes só no Play iniciado por mim, e depois parar.

## 12. Novidades técnicas do handoff nº 6 (2026-12-14, D-161 a D-174: combate)
- **Código:** `StarterPlayerScripts/CombatClient` (orquestra), `ServerScriptService/CombatServer` (arma, munição, tiro, dano), `ReplicatedStorage/Combat` (`CombatConfig`, `Weapons/Pistol` e `Rifle`, `Lib/*`: AimSystem, Hud, ViewModel, WeaponAnimator, BodyPoser, FirstPersonBody, Ballistics, Movement). Tudo em `Mapa de Código - Combate`. O sistema antigo está em `ServerStorage/CombatTools/OldWeaponSystem_Backup` (não apagar).
- **Interruptor da mira:** `CombatConfig.AimMode` = `"Circle"` (hoje) ou `"Dot"` (bolinha roxa guardada). Remoto `Fire(origin, dir, part?)`: a parte vem só no modo círculo e o servidor aponta para a SUA cópia (braços e pernas são posados só nos clientes).
- **Armadilhas de teste do combate** (nota completa em `Testar no Studio (Dicas e Armadilhas)`): `RenderStep` só roda com o Studio em foco (clique na janela após `start_stop_play`); com o emulador de dispositivo em celular o mouse simulado não chega ao jogo (restaurar depois); `require` no Cliente é cópia separada, então cada ajuste de número pede parar, editar e iniciar; câmera de teste = `BindToRenderStep` em `Camera.Value`; `user_mouse_input` exige `moveTo` antes do botão e o parâmetro é `mouse_button`; bonecos morrem e são re-clonados, então buscar `TestDummies/Dummy N` a cada quadro.
- **Teste sem partida:** Y (pistola) ou H (rifle) no Play; `MatchDirty = true` por `execute_luau` Server; depois conferir os atributos de teste `nil` em Edit.

