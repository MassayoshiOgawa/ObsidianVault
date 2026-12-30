---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-25
atualizado: 2026-12-25
resumo: O que pesava no fps e o que foi feito nas duas primeiras rodadas de otimização: mapa fundido, pegadas, miolos das paredes, placas do chão, sombra, torreta, mira (D-246 e D-249)
tags: [roblox, sistema, base-invaders]
---
# Otimização - Rodadas D-246 e D-249 (Causas e Soluções)

Parte de [[14 - Projetos/Base Invaders/Sistemas/Opções e Otimização/Sistema - Otimização Automática]] (separada em 2026-12-25 para a nota principal não passar de 16 KB).

## O que pesava e o que foi feito (D-246)
| Causa medida | Solução | Onde |
|---|---|---|
| ~9 mil peças de pedra e terra **escondidas embaixo da grama**: a cada quadro o motor testava peça por peça se estava tampada (13 a 26 ms do processador) | Fundidas em 308 uniões de 40 studs; aparência e colisão iguais | `Workspace/MapIsland/MainIsland`, ferramenta `IslandMerger` ([[Sistema - Mapa Ilha Flutuante]]) |
| Pegadas verdes da partida: cada quadradinho com `UIStroke` era um desenho separado (194 pegadas = 1.744 desenhos, ~7 ms) | A borda preta virou um quadrado maior atrás do verde: 109 desenhos, ~2,6 ms | `Build/FootprintLook` |
| As 194 pegadas nasciam todas no mesmo quadro (~280 ms de script) | Cópias de um molde, 8 por quadro | `FootprintClient`, `Build/FootprintLook` |
| `CombatClient` fazia 444 chamadas ao motor por quadro (projetava todas as partes de todos os inimigos e relia a arma inteira) | Uma conta por inimigo descarta quem não pode tocar o círculo; as peças da arma ficam numa lista: 114 chamadas, de 2,3 para 1,2 a 1,5 ms | `mayTouchCircle` e `ownGunParts` |
| O próprio otimizador antigo (**DecorationCulling**) | **Removido** (cópia em `OldTemplates_Backup`, `D246_before`): deixava cada quadro 2,5 a 3,5 ms **mais lento** | ver "O que não ajuda" |
| Controlador rodando tudo a cada quadro | A cada quadro só conta o quadro; o resto roda 10 vezes por segundo | `OptimizerClient` |

### Segunda rodada (D-249): placa de vídeo, rede e travadinhas
| Causa medida | Solução | Onde |
|---|---|---|
| **A placa de vídeo não pula o que está atrás de uma parede nem embaixo do chão.** O motor desenha as peças opacas por grupo de material (plástico primeiro; grama, ardósia, terra, madeira lisa, gelo e concreto; depois tábuas, metal, mármore e tijolo; tecido e neon por último), sem ordem de perto para longe dentro do grupo. O mapa inteiro atrás de uma parede de tábuas era pintado e depois coberto | **Miolos:** dentro de cada bloco sólido da base, um bloco menor de plástico liso, 0,3 stud abaixo de cada face. Ninguém vê; é barato, é desenhado primeiro e faz a placa recusar o que está atrás | módulo `WallCores` |
| O mesmo no chão: a pedra e a terra da ilha eram pintadas embaixo da grama | 78 placas finas de plástico liso **dentro** da grama | `Workspace/MapIsland/HiddenFloor`, ferramenta `HiddenFloor` ([[Sistema - Mapa Ilha Flutuante]]) |
| A terra e a pedra embaixo da grama entravam nas sombras do sol em todo quadro, sem sombra visível para quem está em cima da ilha (0,7 a 2,6 ms da placa, da qualidade 10 para cima) | Na partida, essas 52 peças deixam de projetar sombra nesta tela; grama, árvores, paredes e jogadores continuam | módulo `GroundShadows` |
| Cada pegada era uma peça e um desenho | Pegadas vizinhas do mesmo piso dividem uma folha: 194 peças viraram 53. Quem vê cada pegada continua decidido uma a uma | `FootprintLook` (`sheets`, `mark`), `FootprintClient` |
| **Pegar o diamante travava ~93 ms:** o caminho antigo (3 mil objetos) era apagado num quadro só | As folhas somem na hora e são descartadas uma por quadro: 29 ms | `FootprintClient` |
| Torreta girando: 16 peças movidas uma a uma, e cada uma ia pela rede | A parte que gira é um corpo só, soldado: com 6 torretas a rede caiu de 226 para 65 KB/s e o servidor, de 1,4 a 2,0 para 0,6 a 0,8 ms por quadro | `TurretServer`, `TurretConfig` ([[Sistema - Torreta]]) |
| 465 uniões de plantas, cada uma com a sua malha (o motor só junta desenhos de malhas iguais) | As iguais usam a mesma malha: 149 | `Trees`, `TreesAroundBig`, `BushesAroundMap` |
| 308 uniões de pedra e terra = 308 desenhos | Segunda passada, quadrados de 120 studs: 43 | `IslandMerger` |
| `CombatClient` lançava o mesmo raio duas vezes por quadro e criava tabelas novas | Um raio só e uma tabela reaproveitada | `CombatClient` |
| Pose de cada personagem em combate: 25,5 µs por quadro | Ponto da mão guardado: 19,7 µs | `Combat/Lib/BodyPoser` |
| **Erro antigo:** depois de uma travada longa a arma sumia da tela (a conta da mola estourava) | A mola anda em passos curtos | `Combat/Lib/Spring` |
