---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-12
atualizado: 2026-12-12
resumo: 15 candidatos de animação de segurar (hold) do Proximity Prompt Reticle, na Vitrine de Modelos, para o usuário escolher pelo número
tags: [roblox, sistema, base-invaders]
---
# Vitrine - Animações de Hold do Prompt

O usuário pediu (2026-12-12) 15 tipos de animação de segurar para o Proximity Prompt das portas e do diamante, porque o giro de 90 graus do Reticle quase não indica o progresso. Ele escolhe pelo número.

## Onde está
`Workspace/VitrineCandidatos/HoldPrompts` (em cima da Vitrine de Modelos, 15 pedestais com um diamante pequeno e o prompt "STEAL DIAMOND", segurar 2 s). Desenho: `StarterPlayerScripts/PromptHoldCandidates` (temporário). O `PromptClient` ignora prompts com o atributo `HoldStyleId`. Fileira 1: números 1 a 8; fileira 2: 9 a 15.

## Catálogo
| Nº | Nome | Como indica o progresso |
|---|---|---|
| 1 | THIN RING | anel fino em volta do reticle enche no sentido horário |
| 2 | BIG RING + PERCENT | anel grosso com a porcentagem no centro |
| 3 | BRACKETS CLOSE IN | os cantos se fecham e ficam brancos no fim |
| 4 | SPIN UP | o reticle gira cada vez mais rápido e encolhe |
| 5 | BAR UNDER LABEL | barra quadrada com marcas embaixo do texto |
| 6 | SEGMENT CELLS | 10 células acendem uma a uma |
| 7 | TANK FILL | quadrado central enche de baixo para cima |
| 8 | DIAMOND GROW | losango interno cresce até encher o contorno |
| 9 | PIE WIPE | fatia de relógio enche o círculo |
| 10 | SQUARE TRACE | uma linha desenha o quadrado ao redor, lado a lado |
| 11 | SCAN LINE | linha de varredura cada vez mais rápida e painel que enche de cor |
| 12 | PULSE RINGS | anéis saem do centro e saem mais rápido perto do fim |
| 13 | COUNTDOWN | segundos restantes (2.0 até 0.0) no centro |
| 14 | CHARGE GLOW | cantos mudam de branco para laranja e amarelo, brilham e tremem |
| 15 | BUTTON CHARGE | placa atrás do texto enche da esquerda para a direita |

## Testes
Testado no Play (PC): todos os 15 desenham e respondem ao segurar; ver os estados em capturas de um clone da interface (a captura de tela do Studio não desenha BillboardGui). Soltar volta o progresso rápido. Concluir (2 s) dá o "pop" e os cantos ficam brancos por um instante. Toque não foi testado.

## Não dito
Como o vencedor entra no jogo (substitui o giro do `PromptClient`, vale para todos os prompts), se algum candidato ganha ajustes de cor ou de tempo, e a hora de arquivar os outros 14.

## Resultado (2026-12-12, D-138)
O usuário escolheu o **nº 14, CHARGE GLOW**. Está no `PromptClient` (valores no `PromptConfig`). Os 15 candidatos ficam arquivados em `ServerStorage/PromptStyleCandidates/HoldCandidates_15` (prompts desligados) e o script de desenho em `PromptHoldCandidates_Archive` (desligado). Testado no Play (PC) com um prompt temporário: cresce, muda de cor, brilha e volta ao soltar.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
