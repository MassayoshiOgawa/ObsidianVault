---
tipo: decisões
status: ativo
verificacao: n/a
criado: 2026-12-11
atualizado: 2026-12-11
resumo: Perguntas e pendências de decisão do Base Invaders (P-001 em diante): abertas e respondidas
tags: [roblox, decisões, perguntas, base-invaders]
---
# Perguntas e pendências · Base Invaders

Perguntas que dependem do usuário. **Pergunte só na hora de implementar** o sistema afetado. Respondida: marcar ✅ com a data e o ID da decisão, **nunca apagar**. Decisões tomadas: [[14 - Projetos/Base Invaders/03 - Decisões]].

| ID | Pergunta | Resolução |
|---|---|---|
| P-001 | Os personagens do Base Invaders também serão R6 (era regra dos testes)? | ✅ Sim, todos R6, via Studio e não por script. Ver D-003 (2026-12-10) |
| P-002 | O lugar placeId `78887852201083` é o do Base Invaders? | ✅ Sim. Ver D-004 (2026-12-10) |
| P-003 | Qual é o conceito do jogo (gênero, loop principal)? | ✅ Descrito. Ver D-005 (2026-12-10) |
| P-004 | O que os jogadores procuram nas bases e qual a recompensa do saque? | Aberta (o usuário vai definir depois; ver I-007) |
| P-005 | Detalhes do matchmaking: tamanho das partidas e das parties, atacantes por base, quando o defensor constrói, duração, ganhos de cada lado, se existe lobby, se o estilo Tycoon continua | Aberta (o usuário ainda não disse; ver I-010 e I-011) |
| P-006 | Medidas de construção (D-007): unidade das medidas (studs?), a altura e a **profundidade** do bloco padrão (o arame farpado foi feito com 1 stud de profundidade por suposição), e as medidas das demais peças (parede, janela, escada) | ✅ Respondida em 2026-12-10: grade de 4 studs, cubos 4x4x4, exceções por bloco (mina 2, arame 1). Ver D-014. Ainda **não respondido**: medidas de janela e escada (ficam para quando existirem) |
| P-007 | Sistema de porta: quem pode abrir e trancar (qualquer jogador? só o dono da base? defensor/atacante?), se abre para os dois lados, se pode ser arrombada ou destruída, se bloqueia a visão/tiro, som, tempo de animação | Aberta (perguntar antes de implementar) |
| P-008 | **Onde a base é construída e quanto pode ter.** ✅ **Respondida em 2026-12-11 (D-036):** só nas plataformas de base (D-032); tamanho por progressão; só a plataforma do jogador no mapa; sem limite de blocos; altura máxima 62 studs, maior para plataformas maiores. **Os valores exatos ficam em P-012.** | Respondida (valores em P-012) |
| P-009 | **Remover bloco:** *(2026-12-11: ferramenta Delete feita, só do dono, D-031; falta decidir devolução e se outros podem.)* como o jogador remove (ferramenta, tecla, toque longo?), se devolve algo e quem pode remover (só o dono?) | Aberta (perguntar ao implementar a remoção) |
| P-010 | **Conferir as propostas do Claude:** mina escalada para 2x2 (D-020), torreta e arame virados como a porta (D-019), botão e tecla de ligar a construção (D-022), e se o item pode ser colocado em cima ou ao lado de qualquer outro | ✅ Parcialmente respondida em 2026-12-10: o usuário **confirmou D-019, D-020 e D-022**. Ainda **não perguntado**: se o item pode ser colocado em cima ou ao lado de qualquer outro (hoje pode, se houver apoio e espaço livre) |
| P-011 | **Conferir o mapa com o usuário:** tamanho da ilha, onde ficam as montanhas (hoje nas margens), quantas ilhas menores, e os itens da referência que **não foram pedidos**: lago no meio, nuvens, céu e neblina, parede ou água embaixo da ilha | Aberta (o usuário precisa ver a ilha) |
| P-012 | **Altura máxima por tamanho e progressão.** ✅ **Respondida em 2026-12-11 (D-038):** alturas 24, 44 e 56; começa na Small; progressão na Fase 9 (por enquanto todos liberados para teste) | Respondida |
| P-013 | **Teto técnico escondido de blocos.** ✅ **Respondida em 2026-12-11 (D-042):** **não terá teto**; só limites por item especial, com números a decidir | Respondida |
| P-014 | **Remover item devolve algo?** Com D-040, torreta, mina, porta e arame têm quantidade limitada: ao remover, o item **volta para a quantidade do jogador**? E o `BreakableBlock`, devolve dinheiro? (o usuário respondeu sobre quantidades, não sobre devolução) | Aberta |
| P-015 | **Teste de validação da base (D-039):** qual é o **ponto de chegada** (marcado por quem?), o **tempo limite**, se há **inimigos ou armadilhas ligadas** durante o teste, se o jogador pode **refazer**, e se o servidor de construção é **só do próprio jogador** (o usuário descreveu um jogador por vez construindo, sem dizer se o servidor é privado) | Aberta (perguntar antes da Fase 5B) |
| P-016 | **Câmera: detalhes não ditos (perguntar na hora de implementar, Fase 3):** o **teste de validação da base** (D-039) é em primeira pessoa ou em terceira? O defensor também fica em primeira pessoa durante o ataque (entendi que sim, o usuário disse "todos")? Como o corpo aparece (braços e arma só em primeira pessoa; os outros jogadores veem o corpo inteiro)? A troca de terceira para primeira acontece de que forma ao começar o ataque (corte direto ou transição)? E o campo de visão (FOV) | Aberta |
| P-017 | **Números do limite por jogador** de torreta, mina, porta e arame farpado (e do `BreakableBlock`, ligado à economia); se a interface mostra "2/5"; se o limite sobe com o tamanho da plataforma ou com progressão. Código já preparado (D-042) | Aberta **Treliça (D-047, D-048):** limite **10 por enquanto**, confirmado pelo usuário |
| P-018 | **Ferramentas Shape e Mover/Girar (D-044): detalhes não ditos, perguntados em 2026-12-11 (ver respostas na nota do sistema quando houver).** Shape: muda um bloco **já colocado** ou **coloca** um bloco novo já com o formato? Como o jogador escolhe o formato dentro da ferramenta? Mover/Girar: arrasta com o dedo ou o mouse? Gira de 90 em 90 graus? Vale para quais itens? Slab fica em cima ou embaixo? Treliça: como é (vazada, cruzada)? Formatos esticam? | ✅ Parcialmente respondida em 2026-12-11 (D-045): Shape coloca bloco novo; slab segue a mira; treliça por escolha entre modelos. **Abertas:** como mover e girar (usuário deixou para depois) e se os formatos esticam (assumido que não). **Em 2026-12-11 (D-046, D-047):** Shape, slab, rampa e escada implementados e aprovados no visual; a treliça virou **item separado** (resolvido). **Em 2026-12-11 (D-049):** giro horizontal e de cabeça para baixo, todos os itens do dono e esticados também; **como mover: o usuário vai mandar imagens**; ainda a perguntar: botões de girar no celular, o que significa "virar" em cada item, nome da ferramenta. **Em 2026-12-11 (D-050):** mover e girar resolvidos e implementados; **abertas:** se o item que sustenta outros leva os de cima; se os formatos esticam |
