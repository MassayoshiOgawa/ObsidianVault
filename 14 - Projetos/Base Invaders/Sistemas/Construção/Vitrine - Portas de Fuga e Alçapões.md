---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-17
atualizado: 2026-12-17
resumo: Catálogo numerado de 10 portas de fuga (I-069) e 10 alçapões (I-071) na Vitrine; só visuais, para o usuário escolher
tags: [roblox, sistema, base-invaders]
---
# Vitrine - Portas de Fuga e Alçapões

## O que foi pedido (usuário disse)
Dez conceitos da **porta de fuga (I-069)** e dez de **alçapão (I-071)**, na Vitrine de Modelos, cada um com no mínimo 30 Parts, detalhados. Os alçapões seguem a mesma lógica: comum, trancável e ligado ao sistema de conexões (alavanca ou botão, I-061).

## Onde estão
`Workspace/VitrineCandidatos/EscapeDoors` (fileira em x = 200) e `Workspace/VitrineCandidatos/Trapdoors` (fileira em x = 180), em cima da peça Vitrine de Modelos, de z = -82 a z = 26, passo de 12. Número flutuando acima de uma plaquinha à frente. Só visual: sem scripts, sem tags, lâmpadas sem luz. A frente do modelo aponta para +X (para quem olha pela plaquinha). Porta: 4 x 8 x ~1,2 (como a porta do jogo). Alçapão: 4 x 4 x 0,6, deitado, no estado fechado.

## Portas de fuga (mostradas abertas, com o mecanismo de fechar visível)
| Nº | Conceito | Peças |
|---|---|---|
| 1 | Porta de aço com mola de retorno e trava de catraca | 113 |
| 2 | Persiana de enrolar com tambor, corrente e motor | 111 |
| 3 | Grade de ferro (portcullis) com correntes e contrapesos | 122 |
| 4 | Guilhotina hidráulica com pistões e manômetro | 108 |
| 5 | Porta de cofre com roda, pinos de trava e trava de tempo | 114 |
| 6 | Porta blindada deslizante em trilho, faixas de alerta e teclado | 131 |
| 7 | Barricada de tábuas com barra que cai e contrapeso | 105 |
| 8 | Portão sanfonado (tesoura) com trilhos e cadeado | 111 |
| 9 | Vidro blindado com travas magnéticas e teclado | 99 |
| 10 | Laje de concreto de abrigo com vergalhão e guincho | 92 |

## Alçapões
| Nº | Conceito | Variação da I-071 | Peças |
|---|---|---|---|
| 1 | Madeira simples com argola | comum | 64 |
| 2 | Madeira reforçada com ferro, cadeado e fechadura | trancável | 67 |
| 3 | Aço com alavanca, botão, caixa de ligação, conduíte e solenoide | por conexões | 76 |
| 4 | Escotilha de aço com roda e pinos de trava | comum | 92 |
| 5 | Grade de ferro sobre poço | comum | 54 |
| 6 | Folha dupla de madeira | comum | 63 |
| 7 | Laje de pedra com argola | comum | 59 |
| 8 | Escotilha de abrigo com pistões e manômetro | por conexões | 67 |
| 9 | Escotilha de vidro blindado com teclado e trava magnética | trancável / conexões | 59 |
| 10 | Queda com contrapeso, correntes e roldanas | comum | 70 |

## Conferência
Z-fighting (`zfight.luau`): **0 exatos** nos 20 modelos (o gerador alterna alturas em anéis e correntes; o resto foi afastado 0,03 por um passe automático). Sobram faces "quase" coplanares (detalhes finos sobre placas), como nos candidatos anteriores. Conferido por foto de perto.

## Não dito (perguntar só na hora de implementar)
Quem ativa a porta de fuga e como detecta "passar por baixo"; se vale uma vez por partida; se atacante pode quebrar; limite por base; tamanho final do alçapão e quem pode abri-lo. O usuário ainda não escolheu os modelos.

Relacionados: [[Vitrine - Modelos Candidatos]]
