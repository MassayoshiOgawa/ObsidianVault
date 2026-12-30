---
tipo: referência
status: ativo
verificacao: lido diretamente do Studio em 2026-12-11 (lista de scripts, pastas, tags e remotos conferida por código)
criado: 2026-12-11
atualizado: 2026-12-27
resumo: Índice de consulta: todo script, remoto, pasta e tag do Base Invaders e a nota de cada um
tags: [roblox, arquitetura, mapa-de-código, consulta, base-invaders]
---
# Mapa de código e objetos do Base Invaders (para consulta)

> **Para que serve:** o usuário pediu (2026-12-11) que **toda** arquitetura de código, estrutura de jogo, sistema e mecânica fique no Vault, para ele pedir uma consulta e eu saber **exatamente o que cada coisa faz**. Esta nota é o **índice de consulta**: cada script, pasta, tag e remoto do Studio, com a nota que explica o detalhe. **Regra:** ao criar ou mudar qualquer script, pasta, tag, remoto ou mecânica, **atualizar esta nota e a nota do sistema no mesmo dia** ([[00 - Guias/05 - Como Atualizar a Documentação]]). O Studio é a verdade; se divergir, corrigir aqui.

## Scripts (tudo o que roda)
Divididos por **área**, uma nota por área com a tabela completa (caminho, tipo, onde roda, o que faz, nota). Abra **só** a área do pedido:
- [[14 - Projetos/Base Invaders/Sistemas/Construção/Mapa de Código - Construção]]: BuildServer, módulos `Build*`, ferramentas (Build, Delete, Stretch, Move), interface e a Vitrine
- [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Mapa de Código - Itens e Combate]]: porta, mina, arame farpado, torreta, lâmpada, estilo do prompt e o sistema antigo de armas (guardado)
- [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Mapa de Código - Mapa e Cenário]]: gerador da ilha, árvores e arbustos
- [[14 - Projetos/Base Invaders/Sistemas/Lobby/Mapa de Código - Lobby]]: o place do lobby (placeId 78887852201083), a tela inicial e o script de animação
- [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida]]: organização da tela das ilhas (menu com abas, painel de tamanho único), Start Match e configuração da partida
- [[14 - Projetos/Base Invaders/Sistemas/Combate/Mapa de Código - Combate]]: combate em primeira pessoa da partida (armas, câmera, mira, recarga, poses em 3ª pessoa, tecla Y de teste), desde 2026-12-13

- [[14 - Projetos/Base Invaders/Sistemas/Tutorial/Mapa de Código - Tutorial]]: tutorial obrigatório, bot atacante e modo de teste só em memória, desde 2026-12-27
- [[14 - Projetos/Base Invaders/Sistemas/Interface/Mapa de Código - Interface]]: animações dos dois lugares, desde 2026-12-30
- [[14 - Projetos/Base Invaders/Sistemas/Opções e Otimização/Mapa de Código - Opções e Otimização]]: otimização automática (OptimizerClient e módulos) e opções do jogador (PlayerSettings, PlayerSettingsServer), desde 2026-12-17

**Área nova:** pasta `Sistemas/<Área>/` com `Mapa de Código - <Área>` e a mesma tabela (`vault nova-nota "Sistemas/<Área>" "Mapa de Código - <Área>" --tipo referência --resumo ...`); acrescente a linha acima. **Todo script tem linha na 1ª coluna de uma tabela** (é o que o `vault conferir-studio` lê; conferido com o Studio em 2026-12-12: tudo confere nos dois places).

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
| `StarterPack/Build`, `Delete`, `Stretch`, `Shape`, `Move` | As 5 ferramentas (Tool sem Handle, atributo `BuildTool`); `Shape` coloca os formatos ([[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Formatos e Ferramenta Shape]]) |
| `Workspace/PlacedItems` | Itens colocados pelos jogadores (atributos `ItemId`, `OwnerUserId`, `BoxCenter`, `BoxSize`, `GridY`) |
| `Workspace/Small` | Única plataforma de base no mapa hoje (120x1x60, topo y = 2), marcada com a tag `BuildBase` |
| `Workspace/MapIsland` | A ilha flutuante (grama, terra, pedra) e as ilhas menores |
| `Workspace/Trees` (18) e `Workspace/TreesAroundBig` (21) | Árvores de blocos; 221 peças de tronco colidem, o resto não |
| `Workspace/BushesAroundMap` | **87** arbustos espalhados (o usuário mexeu depois que coloquei 90; ver nota dos arbustos) |
| `Workspace/Bushes` | **Vazia** hoje (os 5 moldes que ficavam na vitrine foram retirados pelo usuário) |
| `Workspace/MoveTool` | Só no cliente, criada pelo `MoveClient`: a peça invisível `MoveProxy`, o contorno e os adornos das setas e anéis |
| `Workspace/VitrineFormatos` | Pasta sobre a Vitrine com as 9 formas (`Showcase_...`) e a treliça (`Showcase_Truss`), só para ver |
| `Workspace/Vitrine de Modelos` | Bloco onde o Claude coloca o que cria ([[14 - Projetos/Base Invaders/Sistemas/Construção/Vitrine de Modelos]]) |
| `Workspace/SpawnLocationNormal` | Ponto de nascimento de todos e do teste da base (D-257) |
| `Workspace/SpawnLocationAtacantes` | Só os atacantes na partida; `Enabled` desligado (D-257) |
| `ServerStorage/Door_OriginalBackup`, `GrassGround_OriginalBackup` | Cópias de segurança de objetos antigos |
| `Workspace/TestDummies` | 6 bonecos de teste das armas (só teste; apagar antes de lançar, [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Armas]]) |
| `ServerStorage/LunarSoundSaves` | **Dado de plugin do Studio** (pasta `Scenes` vazia), nos dois places; não é do jogo. Não mexer sem o usuário (conferido em 2026-12-12) |

## Tags (CollectionService)
`BuildBase` (4 peças, cada uma com o atributo `BaseSize` = `Small`, `Medium` ou `Big`, que define a altura máxima: `Workspace/Small` e as 3 de `BaseSizes`; só as do Workspace valem), `Door` (2: o molde em `Templates` e a porta de exemplo; só as do Workspace viram porta), `Landmine` (1: o molde; as minas colocadas herdam a tag).

## Regras que valem em todo o código
Inglês para tudo que o jogador vê; PC e celular; UI em escala (nunca pixels) com `UIAspectRatioConstraint`; servidor decide; configurações em ModuleScript por sistema; blocos ancorados e sem z-fighting; medidas de construção em múltiplos de 4 ([[14 - Projetos/Base Invaders/03 - Decisões]]).

## Onde estão as mecânicas (consulta rápida)
| Mecânica | Nota |
|---|---|
| Colocar, apagar, esticar, grade, menu, só nas bases | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| Formato de dados para salvar a base | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] (seção "Formato de dados da base", D-037) |
| Ilha flutuante | [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Mapa Ilha Flutuante]] |
| Árvores | [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Árvores]] |
| Arbustos | [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Arbustos]] |
| Vitrine | [[14 - Projetos/Base Invaders/Sistemas/Construção/Vitrine de Modelos]] |
| Porta (arquitetura planejada, sem script) | [[14 - Projetos/Base Invaders/02 - Arquitetura]] |
| Regras do jogo e conceito | [[14 - Projetos/Base Invaders/04 - Design do Jogo]] |
| Todas as decisões e perguntas abertas | [[14 - Projetos/Base Invaders/03 - Decisões]] |
| Ideias (habilidades, ferramentas, cooldown de pulo etc.) | [[14 - Projetos/Base Invaders/Ideias/Ideias]] |
