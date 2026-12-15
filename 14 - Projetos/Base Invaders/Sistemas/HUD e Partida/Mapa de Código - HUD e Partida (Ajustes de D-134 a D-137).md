---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-12
atualizado: 2026-12-14
resumo: Ajustes de tela, menu, janelas e botões feitos em D-134, D-136 e D-137 (continuação do Mapa de Código - HUD e Partida)
tags: [roblox, sistema, base-invaders]
---
# Mapa de Código - HUD e Partida (Ajustes de D-134 a D-137)

Continuação do [[Mapa de Código - HUD e Partida]].

## Ajustes da lista de teste no celular (D-134, 2026-12-12; testado no Studio, celular ainda não)
- `MenuShell`: a janela grande mora no ScreenGui novo `MenuWindowGui` (`ScreenInsets = None`), centrada no meio exato da tela; ao abrir o menu o `BuildGui` (hotbar) fica `Enabled = false`; `TouchEnded` zera o "ponteiro sobre a UI" (`BuildState.resetPointerOverUI`) para não travar Mover, Girar e Esticar no toque.
- `MatchSetupClient`: janelas centradas (`SETUP`, `READY`, `BASE LOG`) em `MatchCenterGui` (sem insets); pop-up do topo com 96 de altura e texto 27 (2x a caixa, +50% as letras); botão temporário `INFO` (canto superior esquerdo) abre o `BASE LOG` quando a fila falha.
- `MatchQueueServer.fail()` + remoto `QueueLog`: manda as linhas do porquê (validação, servidor reservado, código de acesso, MemoryStore, último erro); `QueueStore.status()` expõe o último erro.
- `MatchSetupServer`: sem aviso "espere um momento"; o membro sempre vê "o dono foi avisado".
- `HudConfig`: `MenuButtonSize`/`StartButtonSize` 99 (menu 1,3x; os dois iguais), ambos em `Y = 0.5`, `TouchStartLift = 0`, `BarScale = 1.2` (hotbar 1,2x, usado no `BuildGuiController`).
- `WeaponClient` + `WeaponConfig.AimDelay = 1`: a arma só começa a atirar 1 s depois que a mira pousa no alvo (jogador ou boneco); medido: primeiro dano ≈ 1,2 s.
- `SaveServer`: membro da party tem sessão própria (`member = true`): os slots são dele, `Save`/`New` gravam a base do líder no slot dele, sem autosave e sem `Load` ("Only the base owner can load a save here"); `meta.active` do membro não muda.

## Letras e botões maiores, janelas que se fecham (D-136, 2026-12-12; testado no Studio, celular real não)
- `MenuShell`: as páginas do menu desenham em 1x dentro de `Pages/Inner` com `UIScale = HudConfig.MenuContentScale` (1,4): textos e botões 40% maiores e a página rola; abas com `TAB_H = 52` e letras 24; botão MENU com letras 20 e faixa de 30.
- `MatchSetupClient`: botão START MATCH com letras 19 e faixa de 30; janela MATCH SETUP 1,6x maior só no PC (`HudConfig.SetupPCScale`; no toque fica como era e sempre encolhe para caber); `setOpen(true)` fecha o menu (`MenuShell.close`, a hotbar volta) e abrir o menu fecha o MATCH SETUP (`MenuShell.Changed`).

## Botões de arma só no celular e candidatos de hold (D-137, 2026-12-12)
- `WeaponClient`: os botões PISTOL, RIFLE, RELOAD e DROP só aparecem com `PreferredInput == Touch` (muda ao vivo, também no `LastInputTypeChanged`); no PC ficam escondidos mesmo com tela de toque.
- Resolvido em D-138: o usuário escolheu o nº 14 (CHARGE GLOW), agora no `PromptClient` (valores `Hold*` no `PromptConfig`); os 15 candidatos e o script ficam arquivados em `ServerStorage/PromptStyleCandidates` (`HoldCandidates_15`, `PromptHoldCandidates_Archive`).

## Partida completa, apagar blocos e save (D-139 e D-140, 2026-12-12; testado no Studio sozinho, 2 jogadores e celular ainda não)
- `MatchQueueServer` (servidor): a partida inteira: papéis (`Role`), `MatchPlaying`, `MatchOver`, `MatchEndsAt`, laço do tempo e do diamante, mortes (`MatchDead`), `finish`, volta ao Lobby (TeleportAsync, `mode = lobby`) e limpeza (`cleanupMatch`: restaura a base do layout do início). Remoto novo `MatchRemotes/MatchEvent`: `Start`, `Carrying`, `Ended`.
- `MatchClient` (LocalScript novo): timer e papel no topo, aviso do carregador, tela VICTORY/DEFEAT, espectador (NEXT) e câmera livre; esconde a hotbar e trava a primeira pessoa enquanto `MatchPlaying`.
- `MatchConfig`: `MatchSeconds` por tamanho, `EndScreenSeconds`, `StartWeapon` (vazio desde a D-179: a partida começa de mãos vazias), `SpawnRadius`, `Drop*` e os textos da partida.
- `BaseTestServer`: o prompt do diamante liga também com `MatchPlaying`. `WeaponServer`: evento `ServerStorage/EquipWeapon` e tiro bloqueado em `MatchOver`. `WeaponClient`: teclas 1 e 2 na partida e câmera sempre travada. `PromptClient`: defensor e morto não veem o prompt do diamante. `MatchSetupClient`: Start Match some na partida e o pop-up "BASE VALIDATED" fecha quando a fila roda. `BuildServer`: nada de remover/mover na partida.
- `BuildAccess` (`ReplicatedStorage/Build`, novo): quem apaga o quê (D-139); usado pelo `BuildServer` e pelo `DeleteClient`.
- `SaveServer.persist`: nunca cria slot; pausa com `MatchDirty`.
- Chaves de teste em `ReplicatedStorage` (ligar só em runtime): `TestMatchSeconds`, `TestKeepMatchOpen`, `TestStartNow`. A antiga `TestOwnerIsAttacker` estava salva ligada no lugar (causa do bug do dono); agora desligada.

## Desfazer, spawns, voltar ao Lobby (D-141 a D-143, 2026-12-12; testado no Studio sozinho)
- `ServerScriptService/BuildHistory` (ModuleScript novo): histórico de desfazer e refazer da base (20 ações, por diferenças), REMOVE ALL; remotos `Build/Remotes/HistoryRequest` (Undo, Redo, RemoveAll, Sync) e `HistoryState` (contagens, aviso). Chamado pelo `BuildServer` ao colocar, apagar, mover, girar e esticar; o `SaveServer` grava `export` dentro do slot (campo `h`) e lê com `import` ao carregar. `BaseSerializer`: `encode(items, weapons, history)`, `recordOf(item)`, campo `w` (quem colocou).
- `BuildGuiController`: no painel do Delete, REMOVE ALL (dois toques) e CTRL Z / CTRL Y; teclas Ctrl+Z, Ctrl+Y e Ctrl+Shift+Z.
- `BuildConfig`: `HistoryMax`, `HistoryMergeSeconds`, `HistoryMaxRecords`, `HistoryCooldown`, itens `MainSpawn` e `MySpawn` (`PerPlayerLimit`), `BaseLimits.MainSpawn`.
- `MatchQueueServer`: `checkEnd` só termina com todos os atacantes mortos; `defenderSpawnCFrame`; remoto `LeaveMatch`. `MatchClient`: botão `LeaveToLobby`. `BaseTestServer`: exige `MainSpawn`.
- `StarterGui.ScreenOrientation = LandscapeSensor` nos dois lugares (celular só na horizontal).

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
