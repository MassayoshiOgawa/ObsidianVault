---
tipo: referência
status: ativo
verificacao: lido diretamente do Studio em 2026-12-11 (lista de scripts, pastas, tags e remotos conferida por código)
criado: 2026-12-11
atualizado: 2026-12-30
resumo: Mapa de código, área Construção: BuildServer, módulos `Build*`, ferramentas (Build, Delete, Stretch, Move), interface e a Vitrine (caminho, tipo, onde roda, o que faz, nota)
tags: [roblox, arquitetura, mapa-de-código, consulta, base-invaders]
---
# Mapa de Código - Construção

Parte de [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]] (dividido por área em 2026-12-11 para cada nota ficar pequena). Área: BuildServer, módulos `Build*`, ferramentas (Build, Delete, Stretch, Move), interface e a Vitrine.

## Scripts
| Caminho no Studio | Tipo | Roda em | O que faz | Detalhe |
|---|---|---|---|---|
| `ServerScriptService/BuildServer` | Script | Servidor | Recebe `PlaceItem`, `RemoveItem`, `StretchItem`, `MoveItem` e `RotateItem`; valida tudo (alcance, grade, base, altura, dono, espaço, apoio, limite por item, fichas de limite de taxa) e cria, apaga ou estica os itens em `Workspace/PlacedItems` | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildConfig` | ModuleScript | Ambos | **Só valores**: grade, alcance, limites provisórios (alcance, altura por plataforma, limite opcional por item), categorias, lista de itens, mensagens em inglês, parâmetros do esticar e do apagar | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildGrid` | ModuleScript | Ambos | Matemática da grade (centro, giro, pegada, altura GridY), isOnBase, isUnderHeightLimit (altura máxima por plataforma), validate (regras de colocação), baseLimit (limite por base e por compra) e hangsFromCeiling (D-232: item CeilingDown pendurado no teto vira para baixo) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildState` | ModuleScript | Cliente | Estado da construção: item escolhido, ferramenta equipada (`getTool`/`setTool`), se está ativo; `setHighlight`/`getHighlight` (D-154): item que a base ainda precisa, a barra abre a aba dele e o pisca vermelho até ser colocado | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]]; **`categoryBelongsToTool`** e troca de categoria ao equipar `Shape` |
| `ReplicatedStorage/Build/BuildStretch` | ModuleScript | Ambos | Geometria e validação de esticar um bloco (eixo, sinal, comprimento, limites, obstáculos); sinal 0 = os dois lados, centro parado (`clampBoth`, D-277) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildMove` | ModuleScript | Ambos | Regras de mover e girar: giro de 45 graus (turnedBox), caixa AABB e caixa girada (shapeOf, BoxRot/BoxLocal), passos inteiros da grade, pivô girado (D-158) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Ferramenta Mover e Girar]] |
| `ReplicatedStorage/Build/BuildAccess` | ModuleScript | Ambos | Quem mexe em qual base: `baseOf(player)` (o dono da base, D-108) e `canDelete(player, item)` (o dono e a party apagam os blocos um do outro, D-139); usado pelo `BuildServer`, `BuildHistory` e `DeleteClient` | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `ServerScriptService/BuildHistory` | ModuleScript | Servidor | Desfazer e refazer da base (20 ações, por diferenças, D-141) e REMOVE ALL; remotos `Build/Remotes/HistoryRequest` (Undo, Redo, RemoveAll, Sync) e `HistoryState`; o `BuildServer` registra cada colocar, apagar, mover, girar e esticar; o `SaveServer` guarda o histórico no slot (campo `h`). Travado com `BuildLocked` ou `MatchPlaying` (D-149) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildPick` | ModuleScript | Cliente | "Qual item está sob este ponto da tela?" (para Delete e Stretch) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildTapDetector` | ModuleScript | Cliente | Distingue toque curto, arrasto e dois dedos | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `StarterPlayer/StarterPlayerScripts/BuildClient` | LocalScript | Cliente | Fantasma de colocação (com seta laranja de mira na câmera, D-252), entrada (mouse/toque), envio de `PlaceItem`, leitura da ferramenta equipada | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `StarterPlayer/StarterPlayerScripts/DeleteClient` | LocalScript | Cliente | Ferramenta Delete: contorno vermelho, clique (PC) ou dois toques (celular) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `StarterPlayer/StarterPlayerScripts/BuildJump` | LocalScript | Cliente | D-185: pulo quádruplo da fase de construção (pulo normal + 3 no ar, com `UserInputService.JumpRequest`); só sem partida e sem teste da base. Valores em `BuildConfig.BuildJump` | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `StarterPlayer/StarterPlayerScripts/StretchClient` | LocalScript | Cliente | Ferramenta Stretch: seleção, 6 bolinhas, arrasto ao vivo (mouse e toque), previsão local e envio de `StretchItem`; no PC, Ctrl estica os dois lados (sinal 0, D-277) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `StarterPlayer/StarterPlayerScripts/MoveClient` | LocalScript | Cliente | Ferramenta Move: seleção com contorno azul, setas (modo Move) e anéis (modo Rotate), arrasto com validação local | [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Ferramenta Mover e Girar]] |
| `StarterGui/BuildGui/BuildGuiController` | LocalScript | Cliente | **Interface das ferramentas (D-068; visual D-069: cantos quadrados, grafite e amarelo):** botão ROTATE no celular (D-188); painel na borda esquerda com **tamanho fixo 290x426 para toda ferramenta (D-119)**, miniaturas 3D (ViewportFrame), abas de categoria numa linha em cima, etiqueta "2/5", barra de ferramentas própria (teclas 1 a 5, sem a mochila do Roblox), aviso; escala por `UIScale` | [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Interface]] |
| `ServerScriptService/SaveServer` | Script | Servidor | Salva e carrega a base de cada jogador (slots, histórico, lixeira, não salvos); D-236 recusa save sobreposto, D-239 exceto base vazia; D-240 trava de sessão por jogador (chave u<id>_lock, vale 120 s, 70 s se escrita pelo Studio): servidor sem a trava fica só leitura, tenta retomar a cada 30 s e recarrega só se a base não mudou; SaveDropSession para o painel de recuperação | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ServerScriptService/BaseSerializer` | ModuleScript | Servidor | Itens do jogador para texto JSON (formato v1, 24 orientações) e de volta, em lotes; confere o formato ao carregar; com withState guarda o estado das portas (campo q, D-189) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ReplicatedStorage/Build/SaveConfig` | ModuleScript | Servidor e cliente | Valores do salvar e carregar: slots, histórico, lixeira, não salvos, tentativas, nome do store, trava de sessão (LockTimeout 120, LockTimeoutStudio 70, LockBeat 30, D-240) e mensagens da janela SAVES | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ReplicatedStorage/Save/Remotes` | Folder | Ambos | `SaveRequest` (cliente pede), `SaveState` (lista dos 5 saves) e `SaveMessage` (aviso curto) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ServerStorage/RefillWeapons` | BindableEvent | Servidor | O `SaveServer` avisa o `WeaponServer` para encher os carregadores depois de carregar | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ReplicatedStorage/UI/UIStyle` | ModuleScript | Cliente | Nomes de cor e letra usados pelos scripts das telas; desde a D-294 apontam para o módulo Retro | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `StarterGui/SaveGui/SaveGuiController` | LocalScript | Cliente | Aba SAVES do menu (D-121): lista, LOAD, SAVE, EDIT, DEL com CONFIRM; mostra SAVED ou vazio na hora, com fila de pedidos e FAILED se o servidor recusar (D-294); setas que mudam o save de lugar com animação (D-313) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ServerStorage/OldBuildGui_Backup` (com `BuildGuiController_Old`, desligado) | Folder | (guardado) | A interface antiga (Panel, Toast, modelos de botão) e o script antigo desligado | idem |
| `Workspace/VitrineCandidatos` | Folder | (só visual) | 75 modelos candidatos numerados de 1 a 15 por item, sem scripts nem tags | [[14 - Projetos/Base Invaders/Sistemas/Construção/Vitrine - Modelos Candidatos]] |
| `StarterGui/BuildGui` | ScreenGui | Cliente | Elementos da UI de construção: painel, barra de ferramentas, aviso, ROTATE e moldes (D-204) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos]] |
| `ServerScriptService/SecurityDoorServer` | Script | Servidor | Porta de segurança deslizante: só em partida, quando um defensor passa para o outro lado e se afasta 7 studs, o Slider desliza (1,1 s, Quad) e fica fechado até o fim; reabre ao acabar (D-208). | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Porta de Segurança Deslizante]] |
| `ReplicatedStorage/Build/SecurityDoorConfig` | ModuleScript | Ambos | Números da porta de segurança: curso 3,76, 1,1 s, zona do vão, distância de afastar 7, raio de rastreio, luzes. | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Porta de Segurança Deslizante]] |
| `ServerScriptService/TrapdoorServer` | Script | Servidor | Alçapão: abre e fecha por prompt; tampa só colide fechada; não fecha com alguém no vão embaixo nem abre com alguém em cima; ninguém usa durante o teste de validação (D-237, substitui D-220) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildPaste` | ModuleScript | Cliente e Servidor | Copiar e colar com forma: entrada {id, rot, size}, capture, shape, instantiate, placement, sanitize (servidor) e copyBlocked (D-230) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Interface]] |
| `ServerScriptService/RecoveryServer` | Script | Servidor | Painel do criador (D-240): lista as cópias antigas de moedas, saves e opções de um UserId (1 por hora, 30 dias), descreve o conteúdo e restaura a escolhida guardando o valor atual em <chave>_rb<hora>; saves 1 a 20 (D-313); só o criador; saves só com a trava livre; expulsa o jogador que estiver neste servidor | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `StarterGui/RecoveryGui/RecoveryController` | LocalScript | Cliente | Janela RECOVERY do criador (D-240): botão no canto, FIND por UserId, lista do que recuperar e das cópias, descrição, RESTAURAR com segundo toque; some para quem não é o criador. Os moldes de linha ficam escondidos e cada clone é ligado (D-250) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ReplicatedStorage/Build/CameraArrow` | ModuleScript | Cliente | Seta laranja de onde a câmera mira (colocação e EDIT) | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Câmeras de Vigilância]] |
| `ServerScriptService/GuestSpawns` | ModuleScript | Servidor | Spawns azuis (MySpawn) dos convidados: separa do save, guarda os de quem está ausente e constrói os de quem está presente (D-267) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |

- **Travas (D-128, corrigido em D-149):** `BuildServer` ignora colocar, apagar, esticar, mover e girar enquanto o jogador tem o atributo `BuildLocked` (teste da base, busca, contagem, partida) ou `MatchPlaying` está ligado; o `BuildHistory` (desfazer, refazer, REMOVE ALL) e o `SaveServer` (LOAD e NEW, mensagem `SaveConfig.Messages.Locked`) também. Até D-149 eles liam o nome antigo `InBaseTest`, que nada ligava. `BuildGuiController`: `buildLocked()` esconde a hotbar (`ToolBar`), ignora as teclas 1 a 9 e guarda a ferramenta de construção (`applyLock`, ouve `BuildLocked` e `MatchPlaying`).

## Famílias de blocos, sem Shapes e sem lajes (D-147)
- `BuildConfig`: a categoria `Shapes` não tem mais aba nem ferramenta; rampas e escadas (`WoodRamp`, `WoodStairs`, e as de pedra e vidro) têm `Category = "Shapes"` e `Family = "<bloco>"`. As 3 lajes e o campo de uso `HalfSnap` saíram dos itens; os moldes `*Slab` e a ferramenta `Shape` foram apagados.
- `BuildState`: `familyId`, `getFamily`, `setFamily` e `familyMembers(headId)`; trocar de aba ou de ferramenta fecha a família. Evento novo `"family"`.
- `BuildGuiController`: `TOOL_ORDER` com 4 ferramentas; clicar num bloco que tem variantes abre a família (bloco, rampa, escada) e a linha de abas vira o botão RETURN; o bloco acende na lista se uma variante dele estiver escolhida; botão X (`TitleBar/Close`) no lugar das listras chama `Humanoid:UnequipTools()`.
- Esticar continua só para a categoria `Blocks` (`StretchCategory`), então rampas e escadas não esticam. Lajes de saves antigos são puladas pelo `BaseSerializer` ("unknown item") e contadas como não carregadas.

## Tecla R, abas altas e ordem da hotbar (D-148)
- `BuildState.yawOffset` (`getYawOffset`, `rotateYaw`, evento `"yaw"`): quartos de volta somados pelo jogador; volta a 0 ao trocar de item ou de ferramenta. `BuildGrid.compute` ganhou o parâmetro `yawOffset` e soma ao "virado para o jogador" só nos itens `Oriented`. `BuildClient`: tecla R (só PC, só ferramenta Build) chama `rotateYaw`; o servidor não mudou (`yawIndex` 0..3 já era aceito).
- `BuildGuiController`: `TAB_H = 45` (abas e RETURN), `HudConfig.BuildPanelHeight = 441`, painel no PC deslocado 7,5 px para baixo para o topo não mexer; `TOOL_ORDER = Build, Delete, Move, Stretch`.

## Mudanças desta sessão (D-154, D-155)

Movido para [[14 - Projetos/Base Invaders/Sistemas/Construção/Mapa de Código - Construção (Ajustes de D-156 a D-158)]] em 2026-12-30.

## Mudanças desta sessão (D-156 a D-158)

Movido para [[14 - Projetos/Base Invaders/Sistemas/Construção/Mapa de Código - Construção (Ajustes de D-156 a D-158)]] em 2026-12-14.

## Mudanças de 2026-12-17 (D-208, D-209, D-212)

- `BuildConfig`: itens `SecurityDoor` (8x8x2) e `Trapdoor` (4x1x4), com limites por base; ver [[Sistema - Porta de Segurança Deslizante]] e [[Sistema - Alçapão]].
- `BuildClient`: modo do celular Legacy/Default (opção `MobileBuild`) e botão `BuildGui/ConfirmButton` (acende com bloco esperando); `BuildGuiController` põe o CONFIRM à esquerda do ROTATE. Ver [[Sistema - Opções do Jogador]].
- Moldes novos em `ReplicatedStorage/Build/Templates`: `SecurityDoor` e `Trapdoor`. Mostruário `Workspace/VitrineNovas` (porta de segurança aberta e fechada).

## Mudanças de 2026-12-30 (D-295, D-297)

- `BuildGrid`: `isOnBase` e `isUnderHeightLimit` recebem uma folga opcional em X e Z; o `validate` passa `Config.OverhangTolerance` (3), menos para diamante e spawns. `countOnBase` conta também o que está para fora. `BuildServer` e `BuildClient` usam a mesma folga ao achar a base.
- `StretchClient`: `drags` (até 2, um por dedo) no lugar de um só; `live` é a caixa atual, e cada dedo soma o próprio avanço (`applied`) nela; `freezeCamera` e `releaseCamera` param a câmera e o zoom enquanto há bolinha segurada por toque; `others` guarda dedos que não começaram numa bolinha.
- Testado: colocar 1 e 3 studs fora (aceito) e 4 (recusado); dois arrastos ao mesmo tempo por gancho temporário (já removido), servidor igual à tela; um dedo com toque simulado; mouse e Ctrl no PC. Não testado: dois dedos num celular de verdade.
- `StretchClient`: um dedo por eixo (a bolinha oposta do mesmo eixo é recusada). O fim do toque chega duas vezes; `others` marca o dedo já solto para não encerrar o outro. Testado pelos dois caminhos.
