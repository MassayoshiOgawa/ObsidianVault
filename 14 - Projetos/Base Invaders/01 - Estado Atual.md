---
tipo: estado
status: ativo
verificacao: parcial (Studio conferido em 2026-12-10: sistema de construção com scripts, testado no PC por mim)
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox, estado, continuidade, base-invaders]
---
# Estado atual · Base Invaders

> Nota de continuidade. Uma IA que perdeu o contexto deve ler **só esta nota** para retomar. Atualize ao fim de cada tarefa ([[00 - Guias/05 - Como Atualizar a Documentação]]).

## Em uma frase
Projeto novo, no começo: o conceito foi descrito (e mudou para **matchmaking** em 2026-12-10) e registrado ([[14 - Projetos/Base Invaders/04 - Design do Jogo]]); o lugar publicado no Roblox tinha só os modelos visuais. Em 2026-12-10 o **sistema de construção** (primeira versão) foi implementado e testado no PC por mim. O mapa virou uma **ilha flutuante** de blocos (I-020).

## Em desenvolvimento agora
- **Fase 1, sistema de construção:** primeira versão pronta ([[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção]]). Falta: o usuário testar (PC e celular), remover bloco, formato de dados da base e área/limite da base (P-008).
- **Mapa:** ilha flutuante gerada ([[14 - Projetos/Base Invaders/Sistemas/Sistema - Mapa Ilha Flutuante]]); falta o usuário ver e aprovar o visual (P-011).

## Funcionando (verificado)
| Sistema | Verificado como | Data |
|---|---|---|
| Modelo `Landmine` (só visual) | Conferida por captura de tela e medida (2.5x1x2.5); **usuário aprovou** e ajustou alguns blocos | 2026-12-10 |
| Modelo `TripodTurret` (só visual) | Conferido por captura de tela; **usuário aprovou** ("ficou muito boa") | 2026-12-10 |
| Sistema de construção ([[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção]]) | **Por mim, no PC:** clique real, interface, servidor recusando casos inválidos, peças ancoradas. **Celular e usuário: pendentes** | 2026-12-10 |
| Mapa - Ilha Flutuante ([[14 - Projetos/Base Invaders/Sistemas/Sistema - Mapa Ilha Flutuante]]) | **Por mim, no Play (PC):** spawn na ilha, chão em y = 1, construção no plano e na montanha, subida da montanha pulando, console sem erro. **Visual: o usuário ainda não viu; celular: não testado** | 2026-12-10 |

## O que falta (registrado ao fim da sessão de 2026-12-10)
> Lista única do que ficou aberto. A ordem oficial continua no [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]].

**Primeiro, o usuário (nada disso eu consigo fazer):**
1. **Salvar o lugar no Studio (Ctrl+S) e publicar.** Eu não salvei nada. Ficou só no Studio aberto: ilha sem montanhas, 10 árvores em `Workspace/Trees`, 23 em `Workspace/TreesAroundBig`, `ServerStorage/MapTools/IslandGenerator`, `Workspace/Big`. Se o Studio fechar sem salvar, perde. (Em 2026-12-10 o Studio chegou a desconectar; ao voltar, o conteúdo estava lá.)
2. **Testar a construção no PC e no celular** (ou Device Emulator) e dizer o que ajustar.
3. **Olhar o mapa e as árvores** e dizer o que manter/tirar (P-011). Árvores ruins: apagar a pasta ou a árvore avulsa.
4. ~~Responder: tamanho da base, três plataformas, limite de blocos~~ (respondido em 2026-12-11, D-036). **Ainda aberto, para lembrar o usuário:** P-012 (valores da altura máxima por tamanho e como liberar cada tamanho); P-009 e a pergunta de colocar item em cima ou ao lado de outro (P-010).

**Depois, comigo:**
- **Mapa:** o `Big` (220x98x160) ficou como **bloco sólido** no Workspace, e `Small` está dentro dele; decidir se `Big` é a plataforma de base (hoje bloqueia a construção) ou só volume. Colocar `Medium` e `Big` como as plataformas de verdade (medidas: Small 120x60, Medium 180x100, Big 220x160, borda leste x = -46).
- **Árvores:** proporção da maior é 57% nas 23 novas, mas 42% contando as 10 da margem norte; ajustar se o usuário quiser 50% no total. Rodar o Play de novo na versão 2 (o script de cor só foi testado na versão 1). Não testado no celular (cerca de 4.500 peças de árvore + 10.900 do mapa: **risco de desempenho**).
- **Construção:** (remover bloco, esticar e ferramentas: feitos em 2026-12-11, **não testados no celular**); formato de dados da base (passo 1.1); testar o toque no celular, em especial arrastar a bolinha do Stretch sem mover a câmera; menu com favoritos, quantidade e busca (vistos na referência, **não pedidos ainda como tarefa**); ver z-fighting de perto; limites provisórios (500/3000/alcance 60); formatos de bloco (I-017).
- **Cenário:** parede ou água embaixo da ilha (quem cai desce até y = -500); `Workspace/Big`, modelos originais e blocos de teste do usuário bloqueiam a construção e ficam fora da grade X/Z (2 studs).
- **Studio em 2026-12-11:** o `Workspace/Big` (bloco sólido) **não estava mais** no Workspace; só `Small` (topo y = 2). `Medium` e `Big` estão só em `ReplicatedStorage/BaseSizes`. O Studio vale; conferir com o usuário.
- **Fase 2 em diante** (porta, mina, arame, torreta com script) só depois da Fase 1.

## Incompleto
- O que os jogadores procuram nas bases e a recompensa: o usuário vai definir depois (P-004, I-007).
- Progressão, economia, regras de morte, tamanho do mapa e **detalhes do matchmaking** (P-005): não ditos.
- Salvar/carregar bases (I-009): só anotado, não é para implementar agora.
- Construção: **remover bloco** (P-009), **teste no celular**, formato de dados da base, área da base e limite de blocos (P-008), formatos de bloco (I-017).
- Mapa: lago, nuvens, céu/neblina da referência e parede ou água embaixo da ilha **não foram pedidos nem feitos** (P-011); `Medium` e `Big` ainda não colocadas na ilha.

## Problemas conhecidos
| Problema | Onde | Gravidade | Desde |
|---|---|---|---|
| ~~Sem backup~~ **Backup feito pelo usuário em 2026-12-10.** Continua sem controle de versão: o código vive só dentro do lugar do Studio | Infraestrutura | Baixa | 2026-12-10 |
| Os modelos originais no Workspace (porta, torreta, mina, arame e os blocos de teste) **bloqueiam** a construção onde estão; os blocos de teste e as plataformas `Small/Medium/Big` estão **fora da grade X/Z** (2 studs) | Studio | Baixa | 2026-12-10 |
| O mapa tem ~12.300 peças: **desempenho no celular não testado**. Quem cai da borda desce até y = -500 antes de renascer | Mapa | Média | 2026-12-10 |

## Próximas tarefas (em ordem)
> **A lista oficial agora é o [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]]** (fases e checklists). Quando o usuário perguntar "qual o próximo passo?", responda a partir dele. A lista abaixo é um resumo antigo.
1. ~~O usuário muda o rig para R6~~ (feito em 2026-12-10; conferido: o personagem no Play é R6).
2. ~~Implementar a grade de construção 4x4~~ (feito em 2026-12-10, primeira versão, com grade própria por item).
3. **O usuário testar a construção** (PC e celular) e dizer o que ajustar; depois, passo 1.1 do mapa: formato de dados da base e P-008.

**Regra de trabalho (pedido do usuário, 2026-12-10):** por enquanto tudo fica só como **conceito**. As perguntas sobre os pontos "não ditos" (em [[14 - Projetos/Base Invaders/Ideias/Ideias]] e [[14 - Projetos/Base Invaders/04 - Design do Jogo]]) serão feitas **antes de implementar** cada sistema, e o usuário responde na hora, para implementar sem erros. Não pergunte antes disso.

## Infraestrutura
- O usuário **salvou e publicou** o lugar e **fez backup** (2026-12-10, informado por ele). R6 ativado em Game Settings pelo usuário (não conferi). No Studio o lugar aparece com o nome **Invasores da Base** (placeId igual). Lugar publicado (**confirmado pelo usuário** como o do Base Invaders; conferido via Studio em 2026-12-10): placeId `78887852201083`, universeId `10784126123`, nome interno `Place2`, sem scripts. Um segundo Studio, `Place1` (local, sem publicação), apareceu antes e é só teste: não é o jogo.
- Ferramentas MCP do Studio disponíveis: `execute_luau`, `start_stop_play`, `get_console_output`, `screen_capture`, entre outras.

## Histórico
| Data | O que mudou |
|---|---|
| 2026-12-11 | Nova nota de consulta **Mapa de Código** (todos os scripts, remotos, pastas e tags, lidos do Studio) e regra do usuário: tudo deve estar registrado no Vault. Observado no Studio: itens de teste (porta, torreta, mina, arame e blocos) **não estão mais no Workspace** (só em `Build/Templates`), `Bushes` vazia e 87 arbustos |
| 2026-12-11 | **Passo 1.1 do mapa respondido:** tamanho da base por progressão, só a plataforma do jogador, **sem limite de blocos, altura máxima 62 studs** (maior em plataformas maiores; valores a conversar depois, **P-012, lembrar o usuário**); formato de dados da base decidido (D-037) |
| 2026-12-11 | **Mais 30 arbustos** espalhados (a pedido do usuário): `BushesAroundMap` agora tem **90**, 0 na área do `Big`, 0 sobreposições, 0 tronco, 0 piscar por código; 5817 peças (desempenho no celular não testado) |
| 2026-12-11 | **60 arbustos espalhados** pela ilha principal em `Workspace/BushesAroundMap` (D-035), fora da área do `Big`, 0 sobreposições e 0 piscar por código; vitrine foi movida e aumentada pelo usuário (276x4x168). Aprendizado do overlap registrado em [[12 - Boas Práticas/Gerar Modelos por Código Sem Z-Fighting]] |
| 2026-12-11 | **Vitrine de Modelos** criada em `Workspace` (D-034): toda criação nova vai em cima dela. Os 5 arbustos foram **refeitos sem faces sobrepostas** (piscar corrigido, 0 por código) e movidos para a vitrine |
| 2026-12-11 | **5 modelos de arbusto** de blocos em `Workspace/Bushes` perto do spawn, para o usuário avaliar (nota Sistema - Arbustos); menu de construção no celular subiu de 50% para **40%** da altura (pedido do usuário). Ideia nova: cooldown de pulo (I-024) |
| 2026-12-11 | Teste do usuário no celular: arrasto do Stretch não funcionava (**reescrito, ainda sem confirmação**), esticar passou a ser **ao vivo** com limite na borda da base e menu **centralizado na vertical** (D-033). Ideia nova: flashbang como habilidade (I-023) |
| 2026-12-11 | **Construção por ferramentas** (Build, Delete, Stretch; D-031) e **só nas plataformas de base** (D-032). Testado por mim no Play com mouse simulado; celular não testado. Ideias novas: I-021 (parcial) e I-022 |
| 2026-12-10 | Fim de sessão: registrada a lista **O que falta** (salvar o lugar, testes do usuário, decisões abertas, itens do mapa, árvores e construção) |
| 2026-12-10 | 23 árvores espalhadas pela ilha em `Workspace/TreesAroundBig` (D-030), sem tocar no `Big`; 57% delas da maior |
| 2026-12-10 | Árvores refeitas (D-029): só blocos, sem raízes, largura até 60 studs; **colocadas na ilha principal** (`Workspace/Trees`) para o usuário avaliar |
| 2026-12-10 | **10 árvores** de Parts criadas em `ReplicatedStorage/Trees` (15 a 45 studs, 12x12, raízes até 5 studs, folhas com cor sorteada por script). Testadas por mim no Play; ainda não colocadas no mapa (D-028) |
| 2026-12-10 | Montanhas da ilha principal removidas a pedido do usuário (D-027); parte de baixo intacta; 10.899 peças |
| 2026-12-10 | **Mapa virou ilha flutuante** (pedido do usuário, com print e referência): grama, terra e pedra em blocos de 4 studs, 6 montanhas em degraus (a maior com topo em y = 53), 13 ilhas menores, zona plana para as plataformas `Small/Medium/Big`. Gerada por `ServerStorage/MapTools/IslandGenerator`; o chão antigo foi para `ServerStorage/GrassGround_OriginalBackup`. Testada por mim no Play. D-023 a D-026, P-011 |
| 2026-12-10 | O usuário **confirmou** as escolhas do Claude na construção: mina 2x2 por escala 0.8 (D-020), torreta e arame virados como a porta (D-019), botão BUILD e tecla B (D-022). P-010 respondida (resta só a regra de colocar em cima de qualquer item) |
| 2026-12-10 | **Sistema de construção implementado (1ª versão):** interface por categorias (Blocks, Utilities, Hostile), fantasma verde/vermelho, grade própria por item (blocos 4, mina 2, arame 1), porta/torreta/arame viram para o jogador, validação no servidor, modo BUILD ON/OFF (tecla B). Testado no PC por mim; celular não testado. Decisões D-014 a D-022, pendências P-008 a P-010 |
| 2026-12-10 | **Fase 0 do mapa concluída:** o usuário salvou e publicou o lugar, ativou R6 em Game Settings e fez backup (não verifiquei eu mesmo). Decidida a estrutura de places (D-013). Próximo: Fase 1, passo 1.1 |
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
