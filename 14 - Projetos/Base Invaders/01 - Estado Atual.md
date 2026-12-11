---
tipo: estado
status: ativo
verificacao: parcial (Studio conferido em 2026-12-10: lugar sem scripts)
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox, estado, continuidade, base-invaders]
---
# Estado atual · Base Invaders

> Nota de continuidade. Uma IA que perdeu o contexto deve ler **só esta nota** para retomar. Atualize ao fim de cada tarefa ([[00 - Guias/05 - Como Atualizar a Documentação]]).

## Em uma frase
Projeto novo, no começo: o conceito foi descrito (e mudou para **matchmaking** em 2026-12-10) e registrado ([[14 - Projetos/Base Invaders/04 - Design do Jogo]]); o lugar publicado no Roblox está vazio. Nada do jogo foi construído ainda.

## Em desenvolvimento agora
- Nada. Aguardando o usuário pedir o primeiro sistema.

## Funcionando (verificado)
| Sistema | Verificado como | Data |
|---|---|---|
| Modelo `Landmine` (só visual) | Conferida por captura de tela e medida (2.5x1x2.5); **usuário aprovou** e ajustou alguns blocos | 2026-12-10 |
| Modelo `TripodTurret` (só visual) | Conferido por captura de tela; **usuário aprovou** ("ficou muito boa") | 2026-12-10 |

## Incompleto
- O que os jogadores procuram nas bases e a recompensa: o usuário vai definir depois (P-004, I-007).
- Progressão, economia, regras de morte, tamanho do mapa e **detalhes do matchmaking** (P-005): não ditos.
- Salvar/carregar bases (I-009): só anotado, não é para implementar agora.

## Problemas conhecidos
| Problema | Onde | Gravidade | Desde |
|---|---|---|---|
| Sem backup nem controle de versão: o código vai viver só dentro do lugar do Studio | Infraestrutura | Média | 2026-12-10 |

## Próximas tarefas (em ordem)
> **A lista oficial agora é o [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]]** (fases e checklists). Quando o usuário perguntar "qual o próximo passo?", responda a partir dele. A lista abaixo é um resumo antigo.
1. O usuário muda o rig para **R6 no Game Settings do Studio** (ele mesmo fará; D-003). Depois, conferir no Studio que está em R6, sem script.
2. Implementar a **grade de construção 4x4** quando o usuário pedir (D-002, I-008). Usar o sistema de testes só como referência: [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Construção em Grid]].

**Regra de trabalho (pedido do usuário, 2026-12-10):** por enquanto tudo fica só como **conceito**. As perguntas sobre os pontos "não ditos" (em [[14 - Projetos/Base Invaders/Ideias/Ideias]] e [[14 - Projetos/Base Invaders/04 - Design do Jogo]]) serão feitas **antes de implementar** cada sistema, e o usuário responde na hora, para implementar sem erros. Não pergunte antes disso.

## Infraestrutura
- No Studio o lugar aparece com o nome **Invasores da Base** (placeId igual). Lugar publicado (**confirmado pelo usuário** como o do Base Invaders; conferido via Studio em 2026-12-10): placeId `78887852201083`, universeId `10784126123`, nome interno `Place2`, sem scripts. Um segundo Studio, `Place1` (local, sem publicação), apareceu antes e é só teste: não é o jogo.
- Ferramentas MCP do Studio disponíveis: `execute_luau`, `start_stop_play`, `get_console_output`, `screen_capture`, entre outras.

## Histórico
| Data | O que mudou |
|---|---|
| 2026-12-10 | Criado o mapa linear do projeto (`05 - Mapa do Projeto`, 12 fases com checklists) e a decisão D-012 (construção antes do lobby). Fase atual: 0, terminando; depois Fase 1 |
| 2026-12-10 | O usuário esclareceu que *overlap* é só o piscar por faces alinhadas (D-011; peça em cima de peça é ok). Regra e nota técnica corrigidas. Auditoria por faces coplanares nos 4 modelos: corrigido o piscar na torreta, na mina e no arame farpado; porta já estava com 0 |
| 2026-12-10 | O usuário notou o batente da porta piscando (peças sobrepostas). Criada a regra D-010 (sem sobreposição, exceto animação) e a nota técnica em 12 - Boas Práticas. A porta foi refeita com 0 pares sobrepostos e o giro foi retestado (30°, 60°, 100°). Auditoria dos outros modelos feita; ver Problemas conhecidos |
| 2026-12-10 | Reformado o modelo `Door` do usuário (4x8x1, 52 partes ancoradas, Frame + Leaf com pivô, maçanetas, dobradiças, fechadura, atributos e tag) e arquitetado para o futuro sistema de porta (D-009, I-018). Backup do original em `ServerStorage/Door_OriginalBackup`. Testado o giro de 100° sem colisão com o batente, e a porta voltou fechada. Sem script |
| 2026-12-10 | Criado o modelo `BarbedWireBlock` (arame farpado 4x4x1, 138 partes ancoradas, só visual), conferido por medição e captura de tela |
| 2026-12-10 | Criado o modelo `Landmine` (mina, 2.5x1x2.5, 43 partes ancoradas, só visual). O usuário elogiou a torreta (`TripodTurret`): "ficou muito boa" |
| 2026-12-10 | O usuário aprovou a `Landmine` ("ficou bem detalhada") e corrigiu sozinho alguns blocos que ficaram um pouco fora do lugar; não reconferi depois |
| 2026-12-10 | Criado no Studio o modelo `TripodTurret` (torreta de tripé com minigun, 4x4x4, ancorada, só visual). Conferido por captura de tela; lugar **não salvo/publicado** por mim |
| 2026-12-10 | Anotada a ideia das ferramentas de formato de bloco: slab, rampa, escada, treliça (I-017); sem implementação |
| 2026-12-10 | Decidida a regra: todos os blocos de construção ancorados (D-008) |
| 2026-12-10 | Decidida a regra de medidas: blocos em múltiplos de 4 (4x4, porta 4x8), escala do Minecraft (D-007); detalhes em P-006 |
| 2026-12-10 | Anotadas as ideias de classes com uma habilidade por jogador (I-014) e dois exemplos: câmera apagada em 1 s (I-015) e drone controlável (I-016); sem implementação |
| 2026-12-10 | Anotadas as ideias do bloco de luz destrutível (I-012) e do óculos de visão noturna (I-013); sem implementação |
| 2026-12-10 | **Mudança de planos:** saiu o spawn central com bases em volta (I-001 descartada); entrou o matchmaking com papéis de atacante e defensor (D-006, I-010, I-011). Notas de design, ideias e visão geral atualizadas |
| 2026-12-10 | Anotada a ideia de salvar bases e carregá-las em outros servidores (I-009), só para ciência; sem implementação |
| 2026-12-10 | Usuário descreveu o conceito (Tycoon com invasão de bases), confirmou o place `78887852201083` e decidiu R6 via Studio. Registrados: D-003 a D-005, I-001 a I-008 e a nota de design |
| 2026-12-10 | Projeto criado. O usuário esclareceu que o Base Invaders é um jogo novo, sem relação com os testes (`Place2`), que foram arquivados em [[99 - Arquivo/Place2 (fase de testes)/00 - Visão Geral]] |
