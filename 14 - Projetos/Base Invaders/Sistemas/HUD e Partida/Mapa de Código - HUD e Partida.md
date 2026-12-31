---
tipo: referência
status: ativo
verificacao: n/a
criado: 2026-12-12
atualizado: 2026-12-30
resumo: Scripts da organização da tela (menu com abas, Start Match, configuração da partida) no place das ilhas
tags: [roblox, referencia, base-invaders]
---
# Mapa de Código - HUD e Partida

Parte de [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]]. Área: organização da tela do place das ilhas (D-118 a D-122) e o começo da Fase 7 (Start Match). Regiões da tela: [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Organização da Tela (HUD)]].

## Scripts
| Caminho no Studio | Tipo | Roda em | O que faz | Detalhe |
|---|---|---|---|---|
| `ReplicatedStorage/UI/HudConfig` | ModuleScript | Ambos | Só valores da tela: painel de construção, botões, janelas, distância das bordas e os aumentos do toque (`TouchGrow`, `TouchMinText`, `TouchCoins`, `TouchWindowGrow`, D-275) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Organização da Tela (HUD)]] |
| `ReplicatedStorage/UI/MenuShell` | ModuleScript | Cliente | Cria o `MenuGui`: botão **MENU** (direita, meio) e a janela central com **abas em cima** e X. API: `addTab(id, título, ordem)` devolve a página (ScrollingFrame), `open(id)`, `close()`, `Changed(tabId ou nil)`, `screenScale(tamanho)`, `trackPointer(frame, fonte)` (clique na UI nunca constrói) | Sistema - Organização da Tela (HUD) |
| `ReplicatedStorage/UI/TextScale` | ModuleScript | Cliente | `watch(screenGui)`: textos criados depois ficam `HudConfig.TextScale` maiores (D-125, +10%); ignora `TextScaled`; liga o `UiFit` na tela (D-275) | Sistema - Organização da Tela (HUD) |
| `ReplicatedStorage/MatchConfig` | ModuleScript | Ambos | Só valores da partida: atacantes 1 a 6, contagem 15 s, teste 60 s, rematch 15 s e 3 s de carga (D-235), textos em inglês | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Matchmaking (Pareamento)]] |
| `ServerScriptService/MatchSetupServer` | Script | Servidor | Cria `ReplicatedStorage/MatchRemotes`. `RequestStart`: membro pede ao dono (intervalo de 10 s; avisa se o dono não está). `SaveSetup`: **só o dono** salva dia/noite e mínimo/máximo (confere e limita), guardados nos atributos `MatchNight`, `MatchMinAttackers`, `MatchMaxAttackers` | Sistema - Matchmaking (Pareamento) |
| `ServerScriptService/BaseTestServer` | Script | Servidor | **Teste da base (START TEST, D-127 a D-129).** `StartTest`: só o dono, com Diamante colocado; recarrega o save ativo (D-189) e liga BaseTestNight se o dono escolheu noite (D-186); dono e party vão ao `SpawnLocationNormal` do Workspace, `ReplicatedStorage` ganha `TrapsLive` e `BaseTestActive` (todos atacantes), ninguém constrói (`InBaseTest`). Qualquer dano manda o jogador de volta ao spawn com vida cheia. Segurar o diamante (prompt `TakePrompt`, só habilitado no teste) valida: pop-up e, 1,5 s depois, todos ao spawn. 60 s sem ninguém pegar = base inválida. Ao fim restaura a base pelo texto do `BaseSerializer` (minas, vidros e lâmpadas somem nas explosões). A validação fica no DataStore `BaseValidation` como impressão digital do layout; atributo `BaseValidated` do jogador (liga e desliga sozinho: qualquer edição invalida) | Sistema - Matchmaking (Pareamento) |
| `StarterPlayerScripts/MatchSetupClient` | LocalScript | Cliente | Janela de partida, pop-up de base validada, faixa da fila e teste de validação; D-241 trava a primeira pessoa durante o teste da base e devolve a câmera de construção ao terminar | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Matchmaking (Pareamento)]] |
| `StarterPlayer/StarterPlayerScripts/MatchClient` | LocalScript | Cliente | A partida na tela (D-140): timer e papel, aviso do carregador, tela VICTORY/DEFEAT com contagem, botão REMATCH com votos e próximo prêmio (D-235), tela de loading de saída com fade (a mesma do lobby, entregue também ao TeleportService), espectador, câmera livre, botão LeaveToLobby de quem morreu, botão FORFEIT do dono quando todos os defensores morreram (D-291) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Partida (Papéis, Timer e Fim)]] |
| `StarterPlayer/StarterPlayerScripts/TestNight` | LocalScript | Cliente | Teste da base à noite (D-186): enquanto BaseTestActive e BaseTestNight estão ligados troca a iluminação para LightConfig.Night e volta ao que era quando o teste acaba | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Escuridão e Luz]] |
| `ServerScriptService/WalkSpeedServer` | Script | Servidor | Único dono do WalkSpeed: 16 construindo, 11,2 em teste e partida, x0,4 mirando (D-277), x WireSlow no arame | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Armas]] |
| `ReplicatedStorage/EconomyConfig` | ModuleScript | Cliente e Servidor | Valores da economia: recompensas, limite MaxCoins e textos (cópia nos dois lugares) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `ServerScriptService/EconomyService` | ModuleScript | Servidor | Saldo e compras no DataStore; ninguém passa de EconomyConfig.MaxCoins (999.999, D-294) e o criador entra com esse valor; id de transação por operação (D-241); Economy.buy aplica na hora e grava por fila (D-281) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `ServerScriptService/EconomyServer` | Script | Servidor | Liga o EconomyService | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `StarterPlayer/StarterPlayerScripts/ShopClient` | LocalScript | Cliente | Aba SHOP: cartões dos itens reais, detalhes e BUY de verdade (D-231); bundle na linha inteira e itens abaixo dele, na ordem do ShopConfig (D-248) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `StarterGui/LobbyGui/CoinsDisplay` | LocalScript | Cliente | Lobby: escreve o saldo no campo de moedas do canto superior direito | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `ServerScriptService/MatchSkins` | ModuleScript | Servidor | Veste atacantes (vermelho) e defensores (azul) na partida com os moldes de `ServerStorage/MatchSkins` (D-315) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Skins dos Times (Partida)]] |
| `ReplicatedStorage/ShopConfig` | ModuleScript | Cliente e Servidor | Itens reais da loja (6; o SurveillanceKit é o último: 1 estação e 2 câmeras por 'grants' e 'amounts', D-245), owned/isLocked/limitFor (D-231) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `ReplicatedStorage/UI/CoinIcon` | ModuleScript | Cliente | Moeda (imagem ou desenhada) e formato com vírgulas | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `ServerStorage/UIMigrationBackup/UISnapshot` | ModuleScript | Edit | Ferramenta da migração da UI (D-204), guardada fora do jogo depois do fim da migração (2026-12-17): copia a UI feita por código para elementos e mede antes e depois | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida]] |
| `ServerScriptService/RobuxImagesServer` | Script | Servidor | Abre as imagens dos itens de Robux nos pedestais da Vitrine; fora do jogo (D-317) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Imagens dos Itens de Robux]] |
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
| `ServerScriptService/ShopServer` | Script | Servidor | Compra da loja: RemoteFunction ShopBuy, acha o item em ShopConfig e chama EconomyService.buy (D-231) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `StarterPlayer/StarterPlayerScripts/FootprintClient` | LocalScript | Cliente | Pegadas da partida (D-237): lê Footprints (JSON a = ida, b = volta) e FootprintPhase (1 ida, 2 volta) do ReplicatedStorage; defensor vê todas, atacante só até FootprintSeeRange (20); apaga o caminho velho aos poucos (D-249) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Partida (Papéis, Timer e Fim)]] |
| `ReplicatedStorage/Build/FootprintLook` | ModuleScript | Cliente | Pegadas (D-237, imagem do usuário): 8 quadradinhos verdes de borda preta em anel; vizinhas do mesmo piso dividem uma folha (SurfaceGui em peça invisível, D-249); make, sheets, mark; apply liga a folha se pode ver e não está tampada (D-271) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Partida (Papéis, Timer e Fim)]] |
| `StarterPlayerScripts/MouseUnlockClient` | LocalScript | Cliente | Z solta e prende o mouse em toda primeira pessoa e na tela de vitória ou derrota, com aviso no canto (D-265, D-312); tela MouseGui | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Partida (Papéis, Timer e Fim)]] |
| `ReplicatedStorage/RobuxConfig` | ModuleScript | Ambos | Tudo o que se vende por Robux: IDs de passe e de produto, limites de slots e capacidade (D-269); D-307: item `PartySlot`, `onSale` falso enquanto o passe não existe | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `ServerScriptService/RobuxServer` | Script | Servidor | Confere os passes ao entrar, processa os recibos de produtos (D-269) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)]] |
| `ReplicatedStorage/UI/UiFit` | ModuleScript | Cliente | Mantém as telas em Scale com constraint quando algo muda em jogo: `watch`, `refresh`, `box`, `place`, `bar`, `fit`, `zoom` (D-275); tira janelas de baixo dos botões do Roblox: `below`, `lower`, `margin` (D-276) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Telas em Scale (UiFit)]] |
| `ReplicatedStorage/UI/Retro` | ModuleScript | Cliente | Visual retrô (D-294): cores, letra pixelada, contornos e relevo; no lobby é ReplicatedStorage/Retro, cópia igual | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - UI em Elementos (Estrutura e Como Mexer)]] |
| `StarterPlayer/StarterPlayerScripts/RetroClient` | LocalScript | Cliente | Ajusta contornos e letras de toda ScreenGui ao tamanho da tela e carrega a letra antes (D-294); cópia igual no lobby | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - UI em Elementos (Estrutura e Como Mexer)]] |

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

Movido para [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida - Lobby e Fila]] em 2026-12-18.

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

Movido para [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida - Histórico]] em 2026-12-25.

## Trava na busca e fim da partida (D-149 a D-151)

Movido para [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida - Histórico]] em 2026-12-28.

## Ajustes de 2026-12-16 (D-191, D-192)

Movido para [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida - Histórico]] em 2026-12-28.

## Espera dos atacantes e Cancel Test (D-196, D-197)

Movido para [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida - Mudanças]] em 2026-12-25.

## Migração da UI para elementos (D-204)

Movido para [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos]] em 2026-12-17.

## Mudanças de 2026-12-17 (D-207)

Movido para [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida - Mudanças]] em 2026-12-25.
