---
tipo: referência
status: ativo
verificacao: lido diretamente do Studio em 2026-12-11 (lista de scripts, pastas, tags e remotos conferida por código)
criado: 2026-12-11
atualizado: 2026-12-11
resumo: Mapa de código, área Mapa e Cenário: gerador da ilha, árvores e arbustos (caminho, tipo, onde roda, o que faz, nota)
tags: [roblox, arquitetura, mapa-de-código, consulta, base-invaders]
---
# Mapa de Código - Mapa e Cenário

Parte de [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]] (dividido por área em 2026-12-11 para cada nota ficar pequena). Área: gerador da ilha, árvores e arbustos.

## Scripts
| Caminho no Studio | Tipo | Roda em | O que faz | Detalhe |
|---|---|---|---|---|
| `ServerStorage/MapTools/IslandGenerator` | ModuleScript | Só na edição (ferramenta) | Gera a ilha flutuante de blocos; não roda no jogo | [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Mapa Ilha Flutuante]] |
| `Workspace/Trees/*/LeafColor` e `Workspace/TreesAroundBig/*/LeafColor` (39) | Script | Servidor | Sorteia 1 a 100 e pinta as folhas da árvore | [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Árvores]] |
| `Workspace/BushesAroundMap/*/FlowerColor` (87) | Script | Servidor | Sorteia a cor das flores entre 6 cores | [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Arbustos]] |

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]]
