---
tipo: sistema
status: implementado
verificacao: parcial (criados e conferidos por mim: z-fighting 0; o usuário escolhe)
criado: 2026-12-11
atualizado: 2026-12-11
resumo: 75 modelos candidatos na Vitrine (15 portas, torretas, minas, arames e lâmpadas) para o usuário escolher os modelos principais
tags: [roblox, modelos, vitrine, base-invaders]
---
# Vitrine · Modelos candidatos · Base Invaders

Pedido do usuário (2026-12-11): **15 modelos diferentes** de porta, torreta, mina, arame farpado e lâmpada **sobre a Vitrine de Modelos**, para ele escolher o melhor como modelo principal. **Lâmpadas sem luz** (nenhum `Light`; lâmpada de vidro colorido, sem Neon). Só visual: não têm scripts nem tags. Moldes atuais em [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Regras e Dados|Regras e Dados]]; sistemas: [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Torreta|Torreta]], [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Mina|Mina]], [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Arame Farpado|Arame]], [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Escuridão e Luz|Luz]].

## Onde estão
`Workspace/VitrineCandidatos`, com as pastas `Doors`, `Turrets`, `Landmines`, `BarbedWire` e `Lamps`. Cada fileira tem uma placa com o nome; cada modelo tem um **número de 1 a 15** flutuando acima de uma plaquinha à frente. Colunas em x = 182 a 308 (de 9 em 9), fileiras em z = -150 (portas), -134 (torretas), -118 (minas), -104 (arames), -92 (lâmpadas). As torretas estão viradas para quem olha (no jogo, o cano aponta para -Z como o molde atual). Medidas iguais às dos itens: porta 4x8x1, torreta 4x4 de base, mina cerca de 2x2, arame 4x4x1, lâmpada 2x1x2.

## Catálogo (número → modelo)
Em cada item, os números **1 a 5**, **6 a 10** e **11 a 15** repetem os 5 desenhos com 3 acabamentos diferentes.
| Item | Desenhos (1/6/11, 2/7/12, 3/8/13, 4/9/14, 5/10/15) | Acabamentos (1-5, 6-10, 11-15) |
|---|---|---|
| Porta | tábuas com cintas e argola · chapas de aço em relevo com alavanca · com janela de vidro e barra antipânico · grade de cela · porta de cofre com volante | madeira e latão · militar verde com faixa de perigo · branca futurista com faixa laranja |
| Torreta | tripé com metralhadora de 6 canos · sentinela em caixa com 2 canos · cúpula com cano longo · emissor laser com anéis · ninho de sacos de areia com escudo | deserto · urbana cinza · branca e azul |
| Mina | disco clássico · saltadora com 3 pinos · cúpula · caixa antitanque com alça · futurista com garras | verde oliva · enferrujada · preta e amarela |
| Arame | mourões com 5 fios · espirais (concertina) · cruz de madeira com fios · tela de alambrado com arame no topo · cavalo de frisa (estacas) | madeira enferrujada · galvanizado · militar escuro |
| Lâmpada | painel plano com grade · cúpula · bulbo com gaiola · lanterna quadrada · anel | quente com latão · branca fria · industrial amarela |

## Conferência
Varredura de z-fighting nas peças retas: começou com 117 pares (sacos de areia, alça da mina, topo dos mourões, anel da lâmpada); corrigidos para **0**. Fotos tiradas por mim.
- **Reconferido em 2026-12-11** com o detector da skill `roblox-vitrine-modelos` (`scripts/zfight.luau`), que separa **exatos** (menos de 0,005 stud) de **quase** (até 0,08): **0 exatos**; 891 pares "quase" (0,02 a 0,08), que podem piscar só de longe. Limpar ou não ao trocar os moldes é a P-021. **Não dito:** depois de escolher, os modelos escolhidos substituem os moldes em `ReplicatedStorage/Build/Templates` (precisa manter as peças que os scripts usam, como o `Hub` da torreta e os prompts da folha da porta; conferir os scripts na hora).
