---
tipo: referência
status: ativo
verificacao: lido diretamente do Studio em 2026-12-11 (lista de scripts, pastas, tags e remotos conferida por código)
criado: 2026-12-11
atualizado: 2026-12-11
resumo: Índice de consulta: todo script, remoto, pasta e tag do Base Invaders e a nota de cada um
tags: [roblox, arquitetura, mapa-de-código, consulta, base-invaders]
---
# Mapa de código e objetos do Base Invaders (para consulta)

> **Para que serve:** o usuário pediu (2026-12-11) que **toda** arquitetura de código, estrutura de jogo, sistema e mecânica fique no Vault, para ele pedir uma consulta e eu saber **exatamente o que cada coisa faz**. Esta nota é o **índice de consulta**: cada script, pasta, tag e remoto do Studio, com a nota que explica o detalhe. **Regra:** ao criar ou mudar qualquer script, pasta, tag, remoto ou mecânica, **atualizar esta nota e a nota do sistema no mesmo dia** ([[00 - Guias/05 - Como Atualizar a Documentação]]). O Studio é a verdade; se divergir, corrigir aqui.

## Scripts (tudo o que roda)
| Caminho no Studio | Tipo | Roda em | O que faz | Detalhe |
|---|---|---|---|---|
| `ServerScriptService/BuildServer` | Script | Servidor | Recebe `PlaceItem`, `RemoveItem`, `StretchItem`, `MoveItem` e `RotateItem`; valida tudo (alcance, grade, base, altura, dono, espaço, apoio, limite por item, fichas de limite de taxa) e cria, apaga ou estica os itens em `Workspace/PlacedItems` | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildConfig` | ModuleScript | Ambos | **Só valores**: grade, alcance, limites provisórios (alcance, altura por plataforma, limite opcional por item), categorias, lista de itens, mensagens em inglês, parâmetros do esticar e do apagar | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildGrid` | ModuleScript | Ambos | Matemática da grade (centro, giro, pegada, altura `GridY`), `isOnBase`, **`isUnderHeightLimit` (altura máxima por plataforma)** e `validate` (regras de colocação) | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildState` | ModuleScript | Cliente | Estado da construção: item escolhido, ferramenta equipada (`getTool`/`setTool`), se está ativo | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção]]; **`categoryBelongsToTool`** e troca de categoria ao equipar `Shape` |
| `ReplicatedStorage/Build/BuildStretch` | ModuleScript | Ambos | Geometria e validação de esticar um bloco (eixo, sinal, comprimento, limites, obstáculos) | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildMove` | ModuleScript | Ambos | Regras de mover e girar: caixa depois do giro, passos inteiros da grade, pivô girado | [[14 - Projetos/Base Invaders/Sistemas/Construção - Ferramenta Mover e Girar]] |
| `ReplicatedStorage/Build/BuildPick` | ModuleScript | Cliente | "Qual item está sob este ponto da tela?" (para Delete e Stretch) | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildTapDetector` | ModuleScript | Cliente | Distingue toque curto, arrasto e dois dedos | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção]] |
| `StarterPlayer/StarterPlayerScripts/BuildClient` | LocalScript | Cliente | Fantasma de colocação, entrada (mouse/toque), envio de `PlaceItem`, leitura da ferramenta equipada | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção]] |
| `StarterPlayer/StarterPlayerScripts/DeleteClient` | LocalScript | Cliente | Ferramenta Delete: contorno vermelho, clique (PC) ou dois toques (celular) | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção]] |
| `StarterPlayer/StarterPlayerScripts/StretchClient` | LocalScript | Cliente | Ferramenta Stretch: seleção, 6 bolinhas, arrasto ao vivo (mouse e toque), previsão local e envio de `StretchItem` | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção]] |
| `StarterPlayer/StarterPlayerScripts/MoveClient` | LocalScript | Cliente | Ferramenta Move: seleção com contorno azul, setas (modo Move) e anéis (modo Rotate), arrasto com validação local | [[14 - Projetos/Base Invaders/Sistemas/Construção - Ferramenta Mover e Girar]] |
| `StarterGui/BuildGui/BuildGuiController` | LocalScript | Cliente | **Interface das ferramentas (D-068; visual D-069: cantos quadrados, grafite e amarelo):** painel na borda esquerda com miniaturas 3D (ViewportFrame), abas laterais, etiqueta "2/5", barra de ferramentas própria (teclas 1 a 5, sem a mochila do Roblox), aviso; escala por `UIScale` | [[14 - Projetos/Base Invaders/Sistemas/Construção - Interface]] |
| `ServerStorage/OldBuildGui_Backup` | Folder | (guardado) | A interface antiga (Panel, Toast, modelos de botão) e o script antigo desligado | idem |
| `Workspace/VitrineCandidatos` | Folder | (só visual) | 75 modelos candidatos numerados de 1 a 15 por item, sem scripts nem tags | [[14 - Projetos/Base Invaders/Sistemas/Vitrine - Modelos Candidatos]] |
| `ServerScriptService/DoorServer` | Script | Servidor | Porta funcional: prompts, abrir/fechar, trancar por lado, luz da trava, bloqueia fechar com jogador no vão | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Porta]] |
| `ReplicatedStorage/Build/DoorConfig` | ModuleScript | Ambos | **Só valores** da porta: ângulo, tempo, teclas, distâncias, textos (inglês), cores da luz | idem |
| `StarterPlayer/StarterPlayerScripts/DoorClient` | LocalScript | Cliente | Troca só o texto do prompt de trancar para quem está do lado errado | idem |
| `ServerScriptService/MineServer` | Script | Servidor | Mina: detecta o toque de um jogador nas peças do modelo com a tag `Landmine` e dispara a explosão uma vez | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Mina]] |
| `ServerScriptService/MineBlast` | ModuleScript | Servidor | A explosão: quebra vidro, raycast por parte do corpo, dano linear (defensor x0,25), destrói a mina | idem |
| `ReplicatedStorage/Build/MineConfig` | ModuleScript | Ambos | **Só valores** da mina: raio 18, dano 50, multiplicador do defensor, ids de vidro | idem |
| `ServerScriptService/WireServer` | Script | Servidor | Arame farpado: a cada 0,1 s vê quem está dentro da caixa de cada `BarbedWireBlock`; lentidão, dano por tique, volta ao normal ao sair | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Arame Farpado]] |
| `ReplicatedStorage/Build/WireConfig` | ModuleScript | Ambos | **Só valores** do arame: fator de velocidade 0,3, dano 5, intervalo 1 s, multiplicador do defensor | idem |
| `ServerScriptService/TurretServer` | Script | Servidor | Torreta: gira, detecta atacante por cone e raycast, trava, espera 1,5 s e atira com raycast e traçador | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Torreta]] |
| `ReplicatedStorage/Build/TurretConfig` | ModuleScript | Ambos | **Só valores** da torreta: 7 s por volta, alcance 80, cone 10°, 10 tiros por segundo, 3,4 de dano | idem |
| `ReplicatedStorage/Build/LightConfig` | ModuleScript | Ambos | **Só valores** da noite (nada lê hoje; para I-040 e I-041) e da lâmpada (provisórios) | idem |
| `ReplicatedStorage/Build/Templates/Lamp` | Model | Ambos | Molde da lâmpada 2x1x2 (item `Lamp`); cópia de mostruário em `Workspace/LampShowcase` | idem |
| `StarterPlayer/StarterPlayerScripts/PromptClient` | LocalScript | Cliente | Desenha o **estilo principal** do `ProximityPrompt` ("Reticle", D-056) para todo prompt com `Style = Custom` | [[12 - Boas Práticas/Estilo do ProximityPrompt (Reticle)]] |
| `ReplicatedStorage/Prompt/PromptConfig` | ModuleScript | Cliente | **Só valores** do estilo (cor, tamanhos, tempos); ao lado, `PromptTemplate` (peça com prompt pronto para clonar) | idem |
| `ServerStorage/PromptStyleCandidates/PromptStyles_13Candidates` | LocalScript (desligado) | — | Arquivo dos 13 candidatos de estilo | idem |
| `ServerStorage/MapTools/IslandGenerator` | ModuleScript | Só na edição (ferramenta) | Gera a ilha flutuante de blocos; não roda no jogo | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Mapa Ilha Flutuante]] |
| `Workspace/Trees/*/LeafColor` e `Workspace/TreesAroundBig/*/LeafColor` (39) | Script | Servidor | Sorteia 1 a 100 e pinta as folhas da árvore | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Árvores]] |
| `Workspace/BushesAroundMap/*/FlowerColor` (87) | Script | Servidor | Sorteia a cor das flores entre 6 cores | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Arbustos]] |

## Remotos (`ReplicatedStorage/Build/Remotes`)
| Remoto | Direção | Parâmetros | Para quê |
|---|---|---|---|
| `PlaceItem` | cliente -> servidor | `(itemId, center, yawIndex, gridY)` | pedir para colocar um item |
| `PlaceResult` | servidor -> cliente | `(ok, message)` | aviso de sucesso ou erro (toast) |
| `RemoveItem` | cliente -> servidor | o item | apagar um item **do próprio jogador** |
| `StretchItem` | cliente -> servidor | `(item, eixo 1..3, sinal ±1, comprimento inteiro)` | esticar um bloco **do próprio jogador** |
| `MoveItem` | cliente -> servidor | `(item, novo centro)` | mover um item **do próprio jogador** em células inteiras da grade dele |
| `RotateItem` | cliente -> servidor | `(item, eixo 1..3, sinal ±1)` | girar 90° um item **do próprio jogador** em torno do centro da caixa |
O servidor sempre decide; o cliente só envia a intenção (regra geral, D-021).

## Pastas e objetos do jogo
- `Workspace/PromptStyleTests` foi **apagada** (2026-12-11) depois da escolha do estilo.
| Local | O que é |
|---|---|
| `ReplicatedStorage/Build/Templates` | **Moldes** clonados ao construir: `Door`, `TripodTurret`, `Landmine`, `BarbedWireBlock` (modelo 14 da Vitrine, D-070), `Wood`, `Stone`, `Glass`, `BreakableBlock` `Truss` (`TrussPart` escalável, 2x4x2) e os formatos `WoodSlab`, `WoodRamp`, `WoodStairs` (e os mesmos em `Stone` e `Glass`) |
| `ReplicatedStorage/BaseSizes` | As 3 plataformas de base modelo: `Small` 120x60, `Medium` 180x100, `Big` 220x160 (espessura 1) |
| `StarterPack/Build`, `Delete`, `Stretch`, `Shape`, `Move` | As 5 ferramentas (Tool sem Handle, atributo `BuildTool`); `Shape` coloca os formatos ([[14 - Projetos/Base Invaders/Sistemas/Construção - Formatos e Ferramenta Shape]]) |
| `Workspace/PlacedItems` | Itens colocados pelos jogadores (atributos `ItemId`, `OwnerUserId`, `BoxCenter`, `BoxSize`, `GridY`) |
| `Workspace/Small` | Única plataforma de base no mapa hoje (120x1x60, topo y = 2), marcada com a tag `BuildBase` |
| `Workspace/MapIsland` | A ilha flutuante (grama, terra, pedra) e as ilhas menores |
| `Workspace/Trees` (10) e `Workspace/TreesAroundBig` (21) | Árvores de blocos; 221 peças de tronco colidem, o resto não |
| `Workspace/BushesAroundMap` | **87** arbustos espalhados (o usuário mexeu depois que coloquei 90; ver nota dos arbustos) |
| `Workspace/Bushes` | **Vazia** hoje (os 5 moldes que ficavam na vitrine foram retirados pelo usuário) |
| `Workspace/MoveTool` | Só no cliente, criada pelo `MoveClient`: a peça invisível `MoveProxy`, o contorno e os adornos das setas e anéis |
| `Workspace/VitrineFormatos` | Pasta sobre a Vitrine com as 9 formas (`Showcase_...`) e a treliça (`Showcase_Truss`), só para ver |
| `Workspace/Vitrine de Modelos` | Bloco onde o Claude coloca o que cria ([[14 - Projetos/Base Invaders/Sistemas/Vitrine de Modelos]]) |
| `Workspace/SpawnLocation` | Ponto de nascimento |
| `ServerStorage/Door_OriginalBackup`, `GrassGround_OriginalBackup` | Cópias de segurança de objetos antigos |

## Tags (CollectionService)
`BuildBase` (4 peças, cada uma com o atributo `BaseSize` = `Small`, `Medium` ou `Big`, que define a altura máxima: `Workspace/Small` e as 3 de `BaseSizes`; só as do Workspace valem), `Door` (2: o molde em `Templates` e a porta de exemplo; só as do Workspace viram porta), `Landmine` (1: o molde; as minas colocadas herdam a tag).

## Regras que valem em todo o código
Inglês para tudo que o jogador vê; PC e celular; UI em escala (nunca pixels) com `UIAspectRatioConstraint`; servidor decide; configurações em ModuleScript por sistema; blocos ancorados e sem z-fighting; medidas de construção em múltiplos de 4 ([[14 - Projetos/Base Invaders/03 - Decisões]]).

## Onde estão as mecânicas (consulta rápida)
| Mecânica | Nota |
|---|---|
| Colocar, apagar, esticar, grade, menu, só nas bases | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção]] |
| Formato de dados para salvar a base | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção]] (seção "Formato de dados da base", D-037) |
| Ilha flutuante | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Mapa Ilha Flutuante]] |
| Árvores | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Árvores]] |
| Arbustos | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Arbustos]] |
| Vitrine | [[14 - Projetos/Base Invaders/Sistemas/Vitrine de Modelos]] |
| Porta (arquitetura planejada, sem script) | [[14 - Projetos/Base Invaders/02 - Arquitetura]] |
| Regras do jogo e conceito | [[14 - Projetos/Base Invaders/04 - Design do Jogo]] |
| Todas as decisões e perguntas abertas | [[14 - Projetos/Base Invaders/03 - Decisões]] |
| Ideias (habilidades, ferramentas, cooldown de pulo etc.) | [[14 - Projetos/Base Invaders/Ideias/Ideias]] |
