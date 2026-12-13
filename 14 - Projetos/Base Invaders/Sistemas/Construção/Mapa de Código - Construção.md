---
tipo: referência
status: ativo
verificacao: lido diretamente do Studio em 2026-12-11 (lista de scripts, pastas, tags e remotos conferida por código)
criado: 2026-12-11
atualizado: 2026-12-13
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
| `ReplicatedStorage/Build/BuildGrid` | ModuleScript | Ambos | Matemática da grade (centro, giro, pegada, altura `GridY`), `isOnBase`, **`isUnderHeightLimit` (altura máxima por plataforma)** e `validate` (regras de colocação) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildState` | ModuleScript | Cliente | Estado da construção: item escolhido, ferramenta equipada (`getTool`/`setTool`), se está ativo; `setHighlight`/`getHighlight` (D-154): item que a base ainda precisa, a barra abre a aba dele e o pisca vermelho até ser colocado | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]]; **`categoryBelongsToTool`** e troca de categoria ao equipar `Shape` |
| `ReplicatedStorage/Build/BuildStretch` | ModuleScript | Ambos | Geometria e validação de esticar um bloco (eixo, sinal, comprimento, limites, obstáculos) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildMove` | ModuleScript | Ambos | Regras de mover e girar: giro de 45 graus (turnedBox), caixa AABB e caixa girada (shapeOf, BoxRot/BoxLocal), passos inteiros da grade, pivô girado (D-158) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Ferramenta Mover e Girar]] |
| `ReplicatedStorage/Build/BuildAccess` | ModuleScript | Ambos | Quem mexe em qual base: `baseOf(player)` (o dono da base, D-108) e `canDelete(player, item)` (o dono e a party apagam os blocos um do outro, D-139); usado pelo `BuildServer`, `BuildHistory` e `DeleteClient` | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `ServerScriptService/BuildHistory` | ModuleScript | Servidor | Desfazer e refazer da base (20 ações, por diferenças, D-141) e REMOVE ALL; remotos `Build/Remotes/HistoryRequest` (Undo, Redo, RemoveAll, Sync) e `HistoryState`; o `BuildServer` registra cada colocar, apagar, mover, girar e esticar; o `SaveServer` guarda o histórico no slot (campo `h`). Travado com `BuildLocked` ou `MatchPlaying` (D-149) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildPick` | ModuleScript | Cliente | "Qual item está sob este ponto da tela?" (para Delete e Stretch) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildTapDetector` | ModuleScript | Cliente | Distingue toque curto, arrasto e dois dedos | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `StarterPlayer/StarterPlayerScripts/BuildClient` | LocalScript | Cliente | Fantasma de colocação, entrada (mouse/toque), envio de `PlaceItem`, leitura da ferramenta equipada | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `StarterPlayer/StarterPlayerScripts/DeleteClient` | LocalScript | Cliente | Ferramenta Delete: contorno vermelho, clique (PC) ou dois toques (celular) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `StarterPlayer/StarterPlayerScripts/StretchClient` | LocalScript | Cliente | Ferramenta Stretch: seleção, 6 bolinhas, arrasto ao vivo (mouse e toque), previsão local e envio de `StretchItem` | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `StarterPlayer/StarterPlayerScripts/MoveClient` | LocalScript | Cliente | Ferramenta Move: seleção com contorno azul, setas (modo Move) e anéis (modo Rotate), arrasto com validação local | [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Ferramenta Mover e Girar]] |
| `StarterGui/BuildGui/BuildGuiController` | LocalScript | Cliente | **Interface das ferramentas (D-068; visual D-069: cantos quadrados, grafite e amarelo):** painel na borda esquerda com **tamanho fixo 290x426 para toda ferramenta (D-119)**, miniaturas 3D (ViewportFrame), abas de categoria numa linha em cima, etiqueta "2/5", barra de ferramentas própria (teclas 1 a 5, sem a mochila do Roblox), aviso; escala por `UIScale` | [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Interface]] |
| `ServerScriptService/SaveServer` | Script | Servidor | **Salvar e carregar bases (Fase 5, D-080/D-081):** DataStore `BaseSaves_v1`, autosave (60 s), salvar ao sair e ao fechar, ações da janela (Sync, New, Save, Load, Edit, Delete) com conferência e intervalo; modo memória só no Studio sem acesso às APIs | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ServerScriptService/BaseSerializer` | ModuleScript | Servidor | Itens do jogador para texto JSON (formato v1, 24 orientações) e de volta, em lotes; confere o formato ao carregar | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ReplicatedStorage/Build/SaveConfig` | ModuleScript | Ambos | **Só valores** do sistema de saves: 5 espaços, tempos, limite de tamanho, 8 cores, textos em inglês | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ReplicatedStorage/Save/Remotes` | Folder | Ambos | `SaveRequest` (cliente pede), `SaveState` (lista dos 5 saves) e `SaveMessage` (aviso curto) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ServerStorage/RefillWeapons` | BindableEvent | Servidor | O `SaveServer` avisa o `WeaponServer` para encher os carregadores depois de carregar | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ReplicatedStorage/UI/UIStyle` | ModuleScript | Cliente | Estilo de interface aprovado (D-069): cores, fontes, painel, slot, escala automática (da skill `roblox-ui-estilo-usuario`) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `StarterGui/SaveGui/SaveGuiController` | LocalScript | Cliente | Aba SAVES do menu (D-121; antes um botão no topo) com os 5 saves (nome, cor, LOAD, SAVE, EDIT, DEL com confirmação) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ServerStorage/OldBuildGui_Backup` (com `BuildGuiController_Old`, desligado) | Folder | (guardado) | A interface antiga (Panel, Toast, modelos de botão) e o script antigo desligado | idem |
| `Workspace/VitrineCandidatos` | Folder | (só visual) | 75 modelos candidatos numerados de 1 a 15 por item, sem scripts nem tags | [[14 - Projetos/Base Invaders/Sistemas/Construção/Vitrine - Modelos Candidatos]] |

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

- `BuildGuiController` (D-154): `focusAlert` equipa Build, abre a aba do item e o seleciona; o quadro vermelho `Alert` de cada bloco pisca em `paintAlertBlink` (RenderStepped) e `clearAlertIfPlaced` (a cada 0,4 s) para quando o item existe na base.
- `MoveClient` e `StretchClient` (D-155): o `onAction` trata o estado Change do toque à parte (antes, o primeiro movimento do dedo encerrava o arrasto no celular); setas, anéis e alças ficam 50% transparentes quando uma está segurada.

## Mudanças desta sessão (D-156 a D-158)

- `BuildMove` reescrito (D-158): `STEP` (45 graus), `turn`, `turnedBox` (substitui `rotatedBox`), `cleanRotation` (tira a deriva e diz se está reto), `aabbSize`, `shapeOf` (centro, AABB, giro, tamanho local), `setShape` (grava `BoxCenter`, `BoxSize`, `BoxRot`, `BoxLocal`); `placement` aceita giro e tamanho local e tem `free = true`.
- `BuildGrid.validate`: pula `isAligned` quando `placement.free`; sobreposição com `placement.boxSize` (caixa girada).
- `BuildStretch` (D-156, D-158): sem checagem de apoio; `compute(cf, size, ...)` e `validate(part, cf, size, ...)` trabalham no eixo do próprio bloco.
- `BuildServer`: rotate, move e stretch usam `BuildMove.shapeOf`/`setShape`; bloco simples inclinado vira peça girada.
- `BaseSerializer`: campos `r` e `l` no registro; `m` arredondado; `makeItem` reconstrói a inclinação. `BuildHistory.keyOf` inclui `r` e `l`.
- `MoveClient`: anel em passos de 45 graus com `simRot`/`simLocal`; `pivot`/`pivotSize` fixos durante o arrasto (ângulo e anéis não andam com a caixa). `StretchClient`: alças e arrasto no eixo do bloco (`serverBox`, `handleLocal`).
- `BuildState` (D-157): `lastModeOf` lembra o modo da ferramenta Move.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]]
