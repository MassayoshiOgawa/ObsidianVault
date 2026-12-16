---
tipo: referência
status: ativo
verificacao: n/a
criado: 2026-12-12
atualizado: 2026-12-16
resumo: Scripts da organização da tela (menu com abas, Start Match, configuração da partida) no place das ilhas
tags: [roblox, referencia, base-invaders]
---
# Mapa de Código - HUD e Partida

Parte de [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]]. Área: organização da tela do place das ilhas (D-118 a D-122) e o começo da Fase 7 (Start Match). Regiões da tela: [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Organização da Tela (HUD)]].

## Scripts
| Caminho no Studio | Tipo | Roda em | O que faz | Detalhe |
|---|---|---|---|---|
| `ReplicatedStorage/UI/HudConfig` | ModuleScript | Ambos | **Só valores** da tela: painel de construção 290x426 (D-119), botão de menu e janela 760x500, botão Start Match e janela de configuração, distância das bordas | Sistema - Organização da Tela (HUD) |
| `ReplicatedStorage/UI/MenuShell` | ModuleScript | Cliente | Cria o `MenuGui`: botão **MENU** (direita, meio) e a janela central com **abas em cima** e X. API: `addTab(id, título, ordem)` devolve a página (ScrollingFrame), `open(id)`, `close()`, `Changed(tabId ou nil)`, `screenScale(tamanho)`, `trackPointer(frame, fonte)` (clique na UI nunca constrói) | Sistema - Organização da Tela (HUD) |
| `ReplicatedStorage/UI/TextScale` | ModuleScript | Cliente | `watch(screenGui)`: todo texto (inclusive os criados depois) fica `HudConfig.TextScale` maior (D-125, +10%); ignora `TextScaled` | Sistema - Organização da Tela (HUD) |
| `ReplicatedStorage/MatchConfig` | ModuleScript | Ambos | **Só valores** da partida: atacantes 1 a 6, padrão 1 a 3, aviso a partir de 5 (D-123), contagem 15 s, teste 60 s (D-127), atraso 1,5 s após validar, loja `BaseValidation`, intervalo do pedido ao dono, textos em inglês | Sistema - Matchmaking (Pareamento) |
| `ServerScriptService/MatchSetupServer` | Script | Servidor | Cria `ReplicatedStorage/MatchRemotes`. `RequestStart`: membro pede ao dono (intervalo de 10 s; avisa se o dono não está). `SaveSetup`: **só o dono** salva dia/noite e mínimo/máximo (confere e limita), guardados nos atributos `MatchNight`, `MatchMinAttackers`, `MatchMaxAttackers` | Sistema - Matchmaking (Pareamento) |
| `ServerScriptService/BaseTestServer` | Script | Servidor | **Teste da base (START TEST, D-127 a D-129).** `StartTest`: só o dono, com Diamante colocado; recarrega o save ativo (D-189) e liga BaseTestNight se o dono escolheu noite (D-186); dono e party vão ao `SpawnLocation` do Workspace, `ReplicatedStorage` ganha `TrapsLive` e `BaseTestActive` (todos atacantes), ninguém constrói (`InBaseTest`). Qualquer dano manda o jogador de volta ao spawn com vida cheia. Segurar o diamante (prompt `TakePrompt`, só habilitado no teste) valida: pop-up e, 1,5 s depois, todos ao spawn. 60 s sem ninguém pegar = base inválida. Ao fim restaura a base pelo texto do `BaseSerializer` (minas, vidros e lâmpadas somem nas explosões). A validação fica no DataStore `BaseValidation` como impressão digital do layout; atributo `BaseValidated` do jogador (liga e desliga sozinho: qualquer edição invalida) | Sistema - Matchmaking (Pareamento) |
| `StarterPlayerScripts/MatchSetupClient` | LocalScript | Cliente | `MatchGui`: botão **START MATCH** (esquerda, meio, sempre visível desde D-123), janela **MATCH SETUP** (DAY/NIGHT, slider de duas alças 1 a 6, aviso de game pass, CANCEL, START TEST: salva e pede o teste ao servidor; contagem `BASE TEST 0:59` sob o pop-up; pop-ups BASE VALIDATED! e de base inválida; mostra "BASE VALIDATED" na janela; com a base validada o botão vira START MATCH; pop-up grande NOT NOW / START MATCH para o dono após validar, D-130) e pop-up no topo (dono: "X WANTS TO START THE MATCH" + OPEN; membro: respostas do servidor) | Sistema - Matchmaking (Pareamento) |
| `StarterPlayer/StarterPlayerScripts/MatchClient` | LocalScript | Cliente | A partida na tela (D-140): timer e papel no topo, aviso do carregador do diamante, tela VICTORY/DEFEAT com a contagem (BACK TO THE LOBBY ou BACK TO YOUR BASE, D-151), espectador (NEXT), câmera livre, botão `LeaveToLobby` de quem morreu (D-142); esconde a hotbar e trava a primeira pessoa enquanto `MatchPlaying` | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Partida (Papéis, Timer e Fim)]] |
| `StarterPlayer/StarterPlayerScripts/TestNight` | LocalScript | Cliente | Teste da base à noite (D-186): enquanto BaseTestActive e BaseTestNight estão ligados troca a iluminação para LightConfig.Night e volta ao que era quando o teste acaba | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Escuridão e Luz]] |
| `ServerScriptService/WalkSpeedServer` | Script | Servidor | Velocidade de andar: 16 construindo, 11,2 no teste da base e na partida (valores no CombatConfig.Movement) | [[14 - Projetos/Base Invaders/Sistemas/Combate/Sistema - Combate em Primeira Pessoa]] |
| `ReplicatedStorage/EconomyConfig` | ModuleScript | Cliente e Servidor | Valores da economia: recompensas e textos (cópia nos dois lugares) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `ServerScriptService/EconomyService` | ModuleScript | Servidor | Saldo de moedas no DataStore: add, spend e carga ao entrar | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `ServerScriptService/EconomyServer` | Script | Servidor | Liga o EconomyService | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `StarterPlayer/StarterPlayerScripts/ShopClient` | LocalScript | Cliente | Aba SHOP do menu: saldo e COMING SOON | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `StarterGui/LobbyGui/CoinsDisplay` | LocalScript | Cliente | Lobby: escreve o saldo no campo de moedas do canto superior direito | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |

## Remotos (`ReplicatedStorage/MatchRemotes`, criados pelo MatchSetupServer)
| Remoto | Direção | Parâmetros | Para quê |
|---|---|---|---|
| `RequestStart` | cliente -> servidor | nenhum | membro pede ao dono para começar |
| `StartRequested` | servidor -> dono | `(nome do membro)` | pop-up na tela do dono |
| `SaveSetup` | cliente -> servidor | `(night, min, max)` | dono salva a configuração |
| `Notice` | servidor -> cliente | `(texto)` | resposta curta |
| `StartTest` | cliente -> servidor | nenhum | o dono pede o teste da base (D-127) |
| `TestEvent` | servidor -> cliente | `("Started", fimDoTeste)`, `"Validated"`, `"Failed"` ou `"Stopped"` | contagem e resultado do teste |

## Chegada do lobby e volta (place das ilhas, D-102 a D-109)
Linhas da tabela para o `vault conferir-studio` achar cada script (o fluxo completo está em [[14 - Projetos/Base Invaders/Sistemas/Lobby/Mapa de Código - Lobby]], seção "Volta ao lobby e base da party").

| Caminho no Studio | Tipo | Roda em | O que faz | Detalhe |
|---|---|---|---|---|
| `ReplicatedFirst/LoadingScreen` | LocalScript | Cliente | Quem chega do lobby (BUILD BASE) fica com a mesma tela de loading até a base ficar pronta; quem entra direto não vê (D-102, D-103, D-107) | [[14 - Projetos/Base Invaders/Sistemas/Lobby/Sistema - Lobby (Tela Inicial)]] |
| `ReplicatedFirst/LoadingScreenUI` | ModuleScript | Cliente | Desenha a tela de loading; cópia idêntica de `ReplicatedStorage/LoadingScreenUI` do lobby | idem |
| `ServerScriptService/BaseParty` | Script | Servidor | Dono da base de cada jogador: atributo `BaseOwnerId` = líder da party, vindo do `TeleportData` (D-108) | idem |
| `ServerScriptService/SettingsServer` | Script | Servidor | BACK TO LOBBY: o líder (ou quem constrói sozinho) leva todos da base; o membro vai só; remotos em `ReplicatedStorage/SettingsRemotes` (D-109) | idem |
| `ReplicatedStorage/SettingsConfig` | ModuleScript | Ambos | Só valores do BACK TO LOBBY (id do place do lobby) | idem |
| `StarterPlayer/StarterPlayerScripts/SettingsClient` | LocalScript | Cliente | Aba SETTINGS do menu (D-121): BACK TO LOBBY com confirmação e DAY/NIGHT só de teste (luz só nesta tela) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Organização da Tela (HUD)]] |

## Mudanças em scripts de outras áreas (2026-12-12)
- **D-123:** `BuildGuiController` põe o painel na **direita** e, no celular, pendura no topo acima do botão de pular (segue o `TouchGui/JumpButton`); hotbar do celular mais baixa (`HudConfig.TouchBarDrop`). `MenuShell` esconde o MENU com `Tool` na mão. `WeaponClient`: botões de arma do celular somem com `Tool` na mão e ficam à esquerda do MENU.
- **D-124/D-125:** `PromptClient` mostra HOLD/TAP no celular (nunca a letra); `PromptConfig` textos 18/19; molde do diamante com `AccentColor` branco; painel do celular 25% mais alto para cima; Start Match sobe meia altura no celular.
- **Diamante (D-123):** molde `ReplicatedStorage/Build/Templates/Diamond` (cópia da malha `Workspace/Diamond`, 8x8x8, tag `Diamond`, atributo `Objective`, `ProximityPrompt` "TakePrompt" no estilo Reticle: Take, segurar 3 s, alcance 10); item `Diamond` na categoria Utilities, grade 2; `BaseLimits` Diamond = 1 em Small, Medium e Big. O prompt só fica habilitado durante o START TEST, e segurá-lo ali valida a base (BaseTestServer, D-128).
- `BuildGuiController`: painel com **tamanho fixo** (HudConfig), abas de categoria numa **linha em cima**, 3 colunas de células de 91 px, rodapé sempre visível; no celular a escala diminui para caber.
- `BuildState.setPointerOverUI(valor, fonte?)`: agora conta várias fontes (painel, menu, Start Match); a UI só "solta" quando nenhuma está sob o ponteiro. `BuildState.resetPointerOverUI()` limpa todas (o `BuildClient` usa ao trocar mouse/toque).
- `SaveGuiController`: o botão SAVES do topo saiu; a lista vai para a aba **SAVES** do menu (abrir a aba pede `Sync`).
- `SettingsClient`: a engrenagem do canto saiu; o conteúdo vai para a aba **SETTINGS**; cores do UIStyle; o aviso do servidor (`Notice`) abre a aba na confirmação.

## Fila de pareamento: lado do defensor e da partida (Fase 7, D-131 a D-133)
| Caminho | Tipo | O que faz |
|---|---|---|
| `ServerScriptService/MatchQueueServer` | Script | O servidor reservado da base é também o servidor da partida. `StartMatch` (só o dono, com a base validada **agora**, conferida pelo servidor) grava a base na fila e a renova a cada 3 s; trava a construção da party (`BuildLocked`); ao receber o mínimo de atacantes (`goAt`) faz a contagem de `CountdownSeconds` e começa a partida: `TrapsLive = true`, atacantes soltos, vagas fechadas. `CancelMatch` tira da fila (depois do `goAt` é tarde demais). Dono sai: encerra tudo. Atacantes chegam com `TeleportData.mode == "attack"`: sem terreno nem save (o `SaveServer` os pula), sem construir, congelados até a partida. Vitória e derrota são a Fase 7B |
| `ServerScriptService/QueueStore` e `ReplicatedStorage/QueueConfig` | ModuleScript | Cópias idênticas às do Lobby (ver Mapa de Código - Lobby) |
| `BaseTestServer` (mudança) | Script | Expõe `ServerStorage/BaseValidatedCheck` (BindableFunction: a base do dono está validada agora?); não deixa começar o teste com a fila ativa |
| `MatchSetupClient` (mudança) | LocalScript | Pop-up de base validada para toda a party (membro pede ao dono); faixa `QueueStrip` (SEARCHING FOR ATTACKERS n/máx, CANCEL só para o dono, contagem MATCH STARTS IN) |
Remotos novos em `MatchRemotes`: `StartMatch` (cliente→servidor), `CancelMatch` (cliente→servidor), `QueueState` (servidor→cliente: `Searching`, `Waiting`, `Countdown`, `Playing`, `Idle`).
Atributos: `BuildLocked` (jogador; era `InBaseTest`, agora vale para teste, fila e partida), `MatchQueueActive` e `TrapsLive` (`ReplicatedStorage`), `MatchAttacker` (jogador). Teste no Studio: `ServerStorage/AttackerArrived` (BindableEvent) simula a chegada de um atacante.


## Ajustes da lista de teste no celular (D-134, 2026-12-12; testado no Studio, celular ainda não)

Movido para [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida (Ajustes de D-134 a D-137)]] em 2026-12-12.

## Letras e botões maiores, janelas que se fecham (D-136, 2026-12-12; testado no Studio, celular real não)

Movido para [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida (Ajustes de D-134 a D-137)]] em 2026-12-12.

## Botões de arma só no celular e candidatos de hold (D-137, 2026-12-12)

Movido para [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida (Ajustes de D-134 a D-137)]] em 2026-12-12.

## Trava na busca e fim da partida (D-149 a D-151, 2026-12-12)
- `MatchQueueServer`: `putAwayBuildTools` (tira a ferramenta de construção da mão) em `lockParty` e `onAttacker`; o `loop` cancela a busca antes da contagem se `BaseValidatedCheck` disser que a base mudou (`MatchConfig.Texts.BaseChanged`); `sendToLobby()` manda **só os atacantes** (com novas tentativas); `cleanupMatch` mantém os atacantes travados fora do Studio e faz `LoadCharacter` de todos os defensores, levando cada um ao `defenderSpawnCFrame` (agora declarado antes, junto com `cleanupMatch`); `StartMatch` renova o código de acesso com `Queue.setCode`.
- `BaseTestServer.begin`: guarda a ferramenta de construção dos participantes.
- `MatchClient`: a contagem da tela de resultado usa `MatchConfig.Texts.BackToBase` para defensores e `BackToLobby` para atacantes.
- `MatchConfig.Texts`: `BackToBase`, `BaseChanged`.

## Trava na busca e fim da partida (D-149 a D-151)

- `BaseTestServer` e `MatchSetupClient` (D-154): sem Diamante ou sem Main Spawn o START TEST manda `TestEvent` "Missing" com o item (antes era só um aviso de texto); o cliente fecha a janela, mostra o pop-up e chama `BuildState.setHighlight`.

## Ajustes de 2026-12-16 (D-191, D-192)

- `MatchSetupClient`: marcadores do slider deslizam (RenderStepped, segue o dedo, encaixa no degrau ao soltar); janela 20% maior (`HudConfig.SetupExtraScale`). `AttackClient` (Lobby): mesmo slider suave no filtro de defensores.
- `Hud` (Combate): botão WEAPON some com tool da hotbar na mão. `CombatClient`/`CombatConfig`: `Camera.WalkBobScale` 0,25. Diamante: `TakePrompt` com linha de visão. `SaveServer`/`SaveGuiController`/`SaveConfig`: histórico e lixeira (D-192).

## Espera dos atacantes e Cancel Test (D-196, D-197)

- `MatchQueueServer`: fases waiting/joining/loading (loadedOf, checkLoading, startJoining, startLoading, releaseSlot, sendAway); `MatchSetupServer`: novo remoto `AttackerReady`; `MatchSetupClient`: faixa Joining/Loading e aviso de pronto no fim do script; `MatchConfig`: JoinWindowSeconds, LoadSeconds, textos; `BaseTestServer`: START TEST de novo pelo dono = cancelar o teste (CANCEL TEST, TEST CANCELLED).

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]]
