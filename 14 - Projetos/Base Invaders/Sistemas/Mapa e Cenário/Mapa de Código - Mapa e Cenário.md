---
tipo: referência
status: ativo
verificacao: lido diretamente do Studio em 2026-12-11 (lista de scripts, pastas, tags e remotos conferida por código)
criado: 2026-12-11
atualizado: 2026-12-24
resumo: Mapa de código, área Mapa e Cenário: gerador da ilha, árvores e arbustos (caminho, tipo, onde roda, o que faz, nota)
tags: [roblox, arquitetura, mapa-de-código, consulta, base-invaders]
---
# Mapa de Código - Mapa e Cenário

Parte de [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]] (dividido por área em 2026-12-11 para cada nota ficar pequena). Área: gerador da ilha, árvores e arbustos.

## Scripts
| Caminho no Studio | Tipo | Roda em | O que faz | Detalhe |
|---|---|---|---|---|
| `ServerStorage/MapTools/IslandGenerator` | ModuleScript | Só na edição (ferramenta) | Gera a ilha flutuante de blocos com a área funda dos atacantes (Config.Pit, D-255; desenho atual D-263) e, no fim, funde a pedra e a terra com o IslandMerger (opts.Merge = false desliga, D-246), marca KeepShadow em volta da área e faz as placas do HiddenFloor (D-249); opts.Into = gera uma cópia fora do mapa; não roda no jogo | [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Mapa Ilha Flutuante]] |
| `Workspace/Trees/*/LeafColor` e `Workspace/TreesAroundBig/*/LeafColor` (39) | Script | Servidor | Sorteia 1 a 100 e pinta as folhas da árvore | [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Árvores]] |
| `Workspace/BushesAroundMap/*/FlowerColor` (87) | Script | Servidor | Sorteia a cor das flores entre 6 cores | [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Arbustos]] |
| `ServerStorage/MapTools/IslandMerger` | ModuleScript | Só na edição (ferramenta) | Funde a pedra e a terra escondidas da ilha em uniões de 40 studs (D-246) e depois junta as vizinhas em quadrados de 120 (D-249: 43 uniões): merge(pasta, { Into, Keep }); não roda no jogo | [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Mapa Ilha Flutuante]] |
| `ServerStorage/MapTools/HiddenFloor` | ModuleScript | Só na edição (ferramenta) | Cria as 78 placas de plástico liso escondidas dentro da grama (Workspace/MapIsland/HiddenFloor), para a placa de vídeo não pintar o que está embaixo (D-249): build(workspace.MapIsland); rodar de novo se a grama mudar | [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Mapa Ilha Flutuante]] |
| `StarterPlayer/StarterPlayerScripts/SkyClouds` | LocalScript | Cliente | Desenha e move as nuvens do céu | [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Nuvens]] |
| `ReplicatedStorage/Build/CloudConfig` | ModuleScript | Compartilhado | Números das nuvens | [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Nuvens]] |

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]]
