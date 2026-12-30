---
tipo: referência
status: ativo
verificacao: n/a
criado: 2026-12-17
atualizado: 2026-12-28
resumo: Parte de Mapa de Código - HUD e Partida: Fila de pareamento: lado do defensor e da partida (Fase 7, D-131 a D-133)
tags: [roblox, referencia, base-invaders]
---
# Mapa de Código - HUD e Partida - Histórico

Parte de [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida]] (separada em 2026-12-17 para a nota principal não passar de 16 KB).

## Fila de pareamento: lado do defensor e da partida (Fase 7, D-131 a D-133)
| Caminho | Tipo | O que faz |
|---|---|---|
| `ServerScriptService/MatchQueueServer` | Script | Servidor da partida: fila, fases joining e loading, regras, diamante, fim, votação de REMATCH (D-235), FORFEIT do dono (remoto ForfeitMatch, atributo CanForfeit, D-291) e volta dos atacantes ao lobby |
| `ServerScriptService/QueueStore` e `ReplicatedStorage/QueueConfig` | ModuleScript | Cópias idênticas às do Lobby (ver Mapa de Código - Lobby) |
| `BaseTestServer` (mudança) | Script | Expõe `ServerStorage/BaseValidatedCheck` (BindableFunction: a base do dono está validada agora?); não deixa começar o teste com a fila ativa |
| `MatchSetupClient` (mudança) | LocalScript | Pop-up de base validada para toda a party (membro pede ao dono); faixa `QueueStrip` (SEARCHING FOR ATTACKERS n/máx, CANCEL só para o dono, contagem MATCH STARTS IN) |
Remotos novos em `MatchRemotes`: `StartMatch` (cliente→servidor), `CancelMatch` (cliente→servidor), `QueueState` (servidor→cliente: `Searching`, `Waiting`, `Countdown`, `Playing`, `Idle`).
Atributos: `BuildLocked` (jogador; era `InBaseTest`, agora vale para teste, fila e partida), `MatchQueueActive` e `TrapsLive` (`ReplicatedStorage`), `MatchAttacker` (jogador). Teste no Studio: `ServerStorage/AttackerArrived` (BindableEvent) simula a chegada de um atacante.

## Mudanças em scripts de outras áreas (2026-12-12)
- **D-123:** `BuildGuiController` põe o painel na **direita** e, no celular, pendura no topo acima do botão de pular (segue o `TouchGui/JumpButton`); hotbar do celular mais baixa (`HudConfig.TouchBarDrop`). `MenuShell` esconde o MENU com `Tool` na mão. `WeaponClient`: botões de arma do celular somem com `Tool` na mão e ficam à esquerda do MENU.
- **D-124/D-125:** `PromptClient` mostra HOLD/TAP no celular (nunca a letra); `PromptConfig` textos 18/19; molde do diamante com `AccentColor` branco; painel do celular 25% mais alto para cima; Start Match sobe meia altura no celular.
- **Diamante (D-123):** molde `ReplicatedStorage/Build/Templates/Diamond` (cópia da malha `Workspace/Diamond`, 8x8x8, tag `Diamond`, atributo `Objective`, `ProximityPrompt` "TakePrompt" no estilo Reticle: Take, segurar 3 s, alcance 10); item `Diamond` na categoria Utilities, grade 2; `BaseLimits` Diamond = 1 em Small, Medium e Big. O prompt só fica habilitado durante o START TEST, e segurá-lo ali valida a base (BaseTestServer, D-128).
- `BuildGuiController`: painel com **tamanho fixo** (HudConfig), abas de categoria numa **linha em cima**, 3 colunas de células de 91 px, rodapé sempre visível; no celular a escala diminui para caber.
- `BuildState.setPointerOverUI(valor, fonte?)`: agora conta várias fontes (painel, menu, Start Match); a UI só "solta" quando nenhuma está sob o ponteiro. `BuildState.resetPointerOverUI()` limpa todas (o `BuildClient` usa ao trocar mouse/toque).
- `SaveGuiController`: o botão SAVES do topo saiu; a lista vai para a aba **SAVES** do menu (abrir a aba pede `Sync`).
- `SettingsClient`: a engrenagem do canto saiu; o conteúdo vai para a aba **SETTINGS**; cores do UIStyle; o aviso do servidor (`Notice`) abre a aba na confirmação.

## Trava na busca e fim da partida (D-149 a D-151, 2026-12-12)
- `MatchQueueServer`: `putAwayBuildTools` (tira a ferramenta de construção da mão) em `lockParty` e `onAttacker`; o `loop` cancela a busca antes da contagem se `BaseValidatedCheck` disser que a base mudou (`MatchConfig.Texts.BaseChanged`); `sendToLobby()` manda **só os atacantes** (com novas tentativas); `cleanupMatch` mantém os atacantes travados fora do Studio e faz `LoadCharacter` de todos os defensores, levando cada um ao `defenderSpawnCFrame` (agora declarado antes, junto com `cleanupMatch`); `StartMatch` renova o código de acesso com `Queue.setCode`.
- `BaseTestServer.begin`: guarda a ferramenta de construção dos participantes.
- `MatchClient`: a contagem da tela de resultado usa `MatchConfig.Texts.BackToBase` para defensores e `BackToLobby` para atacantes.
- `MatchConfig.Texts`: `BackToBase`, `BaseChanged`.

## Ajustes de 2026-12-16 (D-191, D-192)

- `MatchSetupClient`: marcadores do slider deslizam (RenderStepped, segue o dedo, encaixa no degrau ao soltar); janela 20% maior (`HudConfig.SetupExtraScale`). `AttackClient` (Lobby): mesmo slider suave no filtro de defensores.
- `Hud` (Combate): botão WEAPON some com tool da hotbar na mão. `CombatClient`/`CombatConfig`: `Camera.WalkBobScale` 0,25. Diamante: `TakePrompt` com linha de visão. `SaveServer`/`SaveGuiController`/`SaveConfig`: histórico e lixeira (D-192).

## Trava na busca e fim da partida (D-149 a D-151)

- `BaseTestServer` e `MatchSetupClient` (D-154): sem Diamante ou sem Main Spawn o START TEST manda `TestEvent` "Missing" com o item (antes era só um aviso de texto); o cliente fecha a janela, mostra o pop-up e chama `BuildState.setHighlight`.
