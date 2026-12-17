---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-17
atualizado: 2026-12-17
resumo: 9 modelos 4x4x4 (3 conjuntos x 3 estágios de quebra) na Vitrine para o usuário escolher
tags: [roblox, sistema, base-invaders]
---
# Vitrine - Estágios dos Blocos Quebráveis

## Pedido (usuário disse)
Três conjuntos de blocos quebrados; cada conjunto com os 3 estágios (inicial pouco rachado, meio, quase quebrado); depois disso o bloco quebra. Colocar na Vitrine para averiguar (ver D-205).

## Onde
`Workspace/VitrineCandidatos/BreakableStages`: 3 fileiras (x = 226, 242, 258), 3 estágios cada (z = -82, -72, -62), número do estágio na plaquinha. Só visuais, 4 x 4 x 4 (mesma medida do molde `BreakableBlock`). Frente = +X.
| Fileira | Conjunto | Material | Peças (est. 1 / 2 / 3) |
|---|---|---|---|
| x = 226 | Adobe (cor do bloco atual) | Sand | 101 / 131 / 126 |
| x = 242 | Concreto com vergalhão exposto | Concrete | 88 / 133 / 165 |
| x = 258 | Tijolo vermelho com argamassa | Brick | 197 / 219 / 206 |

Cada bloco é feito de 64 cubos de 1 stud; nos estágios 2 e 3 faltam cubos (cantos e arestas) e há entulho no chão; rachaduras (poligonais com ramos) crescem a cada estágio. Z-fighting: 0 exatos.

## Não dito
Qual conjunto o usuário escolhe; efeito e som ao quebrar; se o bloco quebrável pode ser reparado.
## Escolha do usuário (2026-12-17)

O usuário escolheu o conjunto **Adobe**, que **substitui** o `BreakableBlock` de areia atual (sempre 4x4x4).

Relacionados: [[Vitrine - Modelos Candidatos]]
