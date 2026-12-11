---
tipo: decisões
status: ativo
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox, decisões, base-invaders]
---
# Decisões · Base Invaders

Registro das decisões do jogo (mais recente embaixo). **Não reabra uma decisão sem o usuário pedir.** Nova decisão: próximo ID, mesma tabela. As decisões dos testes antigos estão em [[99 - Arquivo/Place2 (fase de testes)/03 - Decisões]] e **não valem** aqui sem o usuário confirmar.

| ID | Data | Decisão | Motivo | Notas afetadas |
|---|---|---|---|---|
| D-001 | 2026-12-10 | O Base Invaders é um jogo **novo e separado**, em outro lugar, sem relação com os testes `Place2`; o projeto antigo foi arquivado | Esclarecimento do usuário | [[14 - Projetos/Base Invaders/00 - Visão Geral]] |
| D-002 | 2026-12-10 | A única coisa reaproveitável dos testes é a ideia da **grade de construção 4x4**, a ser implementada depois, quando o usuário pedir | Pedido do usuário | [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]] |
| D-003 | 2026-12-10 | **Todos os jogadores usam R6.** Será configurado no próprio Roblox Studio (Game Settings > Avatar), **nunca por script**; o usuário mesmo fará a mudança | Pedido do usuário | [[14 - Projetos/Base Invaders/00 - Visão Geral]] |
| D-004 | 2026-12-10 | O lugar do Base Invaders é o placeId `78887852201083` (universeId `10784126123`) | Confirmado pelo usuário | [[14 - Projetos/Base Invaders/01 - Estado Atual]] |
| D-005 | 2026-12-10 | ⚠️ **Superada por D-006.** Conceito do jogo: mapa estilo Tycoon com spawn central, bases em volta que os jogadores tomam e constroem, e invasão/defesa entre jogadores; detalhes em [[14 - Projetos/Base Invaders/04 - Design do Jogo]] | Descrito pelo usuário | [[14 - Projetos/Base Invaders/Ideias/Ideias]] |
| D-006 | 2026-12-10 | **Mudança de planos:** sem spawn central com bases em volta. O jogo passa a ter **matchmaking**: o jogador clica para jogar (sozinho ou em party) e escolhe **atacar** ou **hospedar/defender uma base**; o defensor é pareado com atacantes. Substitui o conceito da D-005 | Pedido do usuário | [[14 - Projetos/Base Invaders/04 - Design do Jogo]], [[14 - Projetos/Base Invaders/Ideias/Ideias]] |
| D-007 | 2026-12-10 | **Medidas de construção:** os blocos de construção variam em **múltiplos de 4**. Bloco padrão **4x4**, porta **4x8**, e assim por diante. A referência de escala é o **Minecraft** (tamanho dos blocos), usado como medida de construção | Pedido do usuário | [[14 - Projetos/Base Invaders/04 - Design do Jogo]], [[14 - Projetos/Base Invaders/Ideias/Ideias]] |
| D-008 | 2026-12-10 | **Todos os blocos de construção ficam ancorados** (`Anchored = true`) | Pedido do usuário | [[14 - Projetos/Base Invaders/04 - Design do Jogo]], [[14 - Projetos/Base Invaders/Ideias/Ideias]] |
| D-009 | 2026-12-10 | **Arquitetura da porta:** folha (`Leaf`) ancorada e separada do batente (`Frame`), girada por `PivotTo` em torno de uma peça de pivô invisível (`HingePivot`), animada por TweenService; estado em atributos `IsOpen`/`IsLocked`, tag `Door`, attachments para prompt, som e dobradiça. Sem `HingeConstraint`. Proposta do Claude, a pedido do usuário de "arquitetar bem" a porta | Previsível, sem física, combina com D-008 | [[14 - Projetos/Base Invaders/02 - Arquitetura]] |
| D-010 | 2026-12-10 | ⚠️ **Esclarecida pelo próprio usuário (ver D-011).** Versão inicial, que eu entendi de forma ampla demais: "blocos e peças não podem se sobrepor" | Pedido do usuário, após notar o piscar no batente da porta | [[12 - Boas Práticas/Peças Sem Sobreposição (Z-Fighting)]] |
| D-011 | 2026-12-10 | **Regra do z-fighting:** o problema é quando **duas faces ficam alinhadas no mesmo plano, uma em cima da outra**, e **piscam** quando a câmera se move. **Uma peça em cima ou dentro de outra, sem esse piscar, está tudo bem.** Corrigir o piscar quando ele aparecer. Exceção natural: animações (a folha da porta entrando na dobradiça) | Esclarecimento do usuário | [[12 - Boas Práticas/Peças Sem Sobreposição (Z-Fighting)]] |
| D-012 | 2026-12-10 | **Ordem do desenvolvimento:** primeiro o **sistema de construção**, depois itens da base, combate, fatia jogável, salvar/carregar bases, **lobby**, **matchmaking** e o resto; seguir o [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]]. Recomendação do Claude, **aceita pelo usuário**, que pediu o mapa linear | O lobby depende da base, e a construção define o formato dos dados de salvamento | [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]] |

## Pendências de decisão (do usuário)
| ID | Pergunta | Resolução |
|---|---|---|
| P-001 | Os personagens do Base Invaders também serão R6 (era regra dos testes)? | ✅ Sim, todos R6, via Studio e não por script. Ver D-003 (2026-12-10) |
| P-002 | O lugar placeId `78887852201083` é o do Base Invaders? | ✅ Sim. Ver D-004 (2026-12-10) |
| P-003 | Qual é o conceito do jogo (gênero, loop principal)? | ✅ Descrito. Ver D-005 (2026-12-10) |
| P-004 | O que os jogadores procuram nas bases e qual a recompensa do saque? | Aberta (o usuário vai definir depois; ver I-007) |
| P-005 | Detalhes do matchmaking: tamanho das partidas e das parties, atacantes por base, quando o defensor constrói, duração, ganhos de cada lado, se existe lobby, se o estilo Tycoon continua | Aberta (o usuário ainda não disse; ver I-010 e I-011) |
| P-006 | Medidas de construção (D-007): unidade das medidas (studs?), a altura e a **profundidade** do bloco padrão (o arame farpado foi feito com 1 stud de profundidade por suposição), e as medidas das demais peças (parede, janela, escada) | Aberta (perguntar antes de implementar) |
| P-007 | Sistema de porta: quem pode abrir e trancar (qualquer jogador? só o dono da base? defensor/atacante?), se abre para os dois lados, se pode ser arrombada ou destruída, se bloqueia a visão/tiro, som, tempo de animação | Aberta (perguntar antes de implementar) |
