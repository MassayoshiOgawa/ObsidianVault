---
tipo: referência
status: ativo
verificacao: n/a
criado: 2026-12-12
atualizado: 2026-12-17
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
| `StarterPlayer/StarterPlayerScripts/ShopClient` | LocalScript | Cliente | Aba SHOP: grade de itens com imagem 3D, detalhes e BUY (sem efeito) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `StarterGui/LobbyGui/CoinsDisplay` | LocalScript | Cliente | Lobby: escreve o saldo no campo de moedas do canto superior direito | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `StarterPlayer/StarterPlayerScripts/CoinHud` | LocalScript | Cliente | Saldo de moedas no canto inferior direito, escondido na partida | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `ReplicatedStorage/ShopConfig` | ModuleScript | Cliente | Itens da loja (blocos placeholder) e textos | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `ReplicatedStorage/UI/CoinIcon` | ModuleScript | Cliente | Moeda (imagem ou desenhada) e formato com vírgulas | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `ServerStorage/UIMigrationBackup/UISnapshot` | ModuleScript | Edit | Ferramenta da migração da UI (D-204), guardada fora do jogo depois do fim da migração (2026-12-17): copia a UI feita por código para elementos e mede antes e depois | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida]] |
| `StarterGui/CoinHud` | ScreenGui | Cliente | Elementos do saldo de moedas (D-204); o script CoinHud só preenche | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `StarterGui/MenuGui` | ScreenGui | Cliente | Elementos do botão MENU (D-204); MenuShell só liga | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos]] |
| `StarterGui/MenuWindowGui` | ScreenGui | Cliente | Elementos da janela do menu: abas, faixas, fechar e páginas (D-204) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos]] |
| `StarterGui/SaveGui/Templates` | Folder | Cliente | Moldes das linhas da aba SAVES, clonados pelo SaveGuiController (D-204) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos]] |
| `StarterGui/MenuWindowGui/Templates` | Folder | Cliente | Moldes de UI da janela do menu: ShopCard, clonado pelo ShopClient (D-204) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos]] |
| `StarterGui/MatchGui` | ScreenGui | Cliente | Elementos do START MATCH, pop-up, cronômetro do teste, faixa da fila e INFO (D-204); MatchSetupClient só liga | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos]] |
| `StarterGui/MatchCenterGui` | ScreenGui | Cliente | Janelas centrais MATCH SETUP, BASE VALIDATED e BASE LOG (D-204) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos]] |
| `StarterGui/MatchHudGui` | ScreenGui | Cliente | Elementos do HUD da partida: cronômetro, aviso do portador, espectador e voltar ao lobby (D-204) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos]] |
| `StarterGui/MatchResultGui` | ScreenGui | Cliente | Tela de VICTORY/DEFEAT com prêmio em moedas (D-204) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos]] |
| `StarterGui/CombatGui` | ScreenGui | Cliente | Elementos do HUD de combate: mira, marca de acerto, munição e FIRE (D-204); Combat/Lib/Hud só liga | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos]] |
| `StarterGui/CombatPad` | ScreenGui | Cliente | Botões de arma do celular (D-179, D-204) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos]] |
| `ReplicatedStorage/Prompt/PromptReticle` | BillboardGui | Cliente | Molde do visual dos prompts (D-056, D-204), clonado pelo PromptClient | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos]] |
| `StarterPlayer/StarterPlayerScripts/UIShowcaseClient` | LocalScript | Cliente | Ciclo dos showcases de UI na Vitrine: Match Setup, Menu, Lobby por ProximityPrompt; escala, hover, abas e animações | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Showcases de UI]] |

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

Movido para [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida - Histórico]] em 2026-12-17.

## Fila de pareamento: lado do defensor e da partida (Fase 7, D-131 a D-133)

Movido para [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida - Histórico]] em 2026-12-17.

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

## Migração da UI para elementos (D-204)

Movido para [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos]] em 2026-12-17.

## Mudanças de 2026-12-17 (D-207)

- `MatchConfig`: `EndScreenSeconds` 5, `LobbyLeadSeconds` 2, `RespawnAfterReloadSeconds` 1, `ReloadSaveOnTest` false, `AuraSeconds` 10, `StartWeapon` "Pistol".
- `MatchQueueServer`: aura azul do diamante, atacante vai ao lobby aos 2 s, espera 1 s após recarregar a base, não recarrega o save no START MATCH. `BaseTestServer`: não recarrega o save no START TEST; `onBaseEdit` invalida a base na hora. `MatchSetupClient.freeCamera`: câmera livre após o teste. `MatchClient`: morto com mouse livre (Classic) e `announceTarget`. `ShopClient`/`ShopConfig`: loja sem itens (NO ITEMS YET). `SettingsClient`: bloco de opções (`Block4`).
