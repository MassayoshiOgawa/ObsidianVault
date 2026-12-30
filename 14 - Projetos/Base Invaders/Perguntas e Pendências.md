---
tipo: decisões
status: ativo
verificacao: n/a
criado: 2026-12-11
atualizado: 2026-12-27
resumo: Perguntas e pendências de decisão do Base Invaders (P-001 em diante): abertas e respondidas
tags: [roblox, decisões, perguntas, base-invaders]
---
# Perguntas e pendências · Base Invaders

Perguntas que dependem do usuário. **Pergunte só na hora de implementar** o sistema afetado. Respondida: marcar ✅ com a data e o ID da decisão, **nunca apagar**. Decisões tomadas: [[14 - Projetos/Base Invaders/03 - Decisões]].

**Respondidas:** [[14 - Projetos/Base Invaders/Histórico/Perguntas Respondidas]]

| ID | Pergunta | Resolução |
|---|---|---|
| P-008 | **Onde a base é construída e quanto pode ter.** ✅ **Respondida em 2026-12-11 (D-036):** só nas plataformas de base (D-032); tamanho por progressão; só a plataforma do jogador no mapa; sem limite de blocos; altura máxima 62 studs, maior para plataformas maiores. **Os valores exatos ficam em P-012.** | Respondida (valores em P-012) |
| P-011 | **Conferir o mapa com o usuário:** tamanho da ilha, onde ficam as montanhas (hoje nas margens), quantas ilhas menores, e os itens da referência que **não foram pedidos**: lago no meio, nuvens, céu e neblina, parede ou água embaixo da ilha | ✅ Respondida em 2026-12-24: quer nuvens estilo Minecraft a 150 studs acima da base; nada mais pedido sobre a ilha |
| P-012 | **Altura máxima por tamanho e progressão.** ✅ **Respondida em 2026-12-11 (D-038):** alturas 24, 44 e 56; começa na Small; progressão na Fase 9 (por enquanto todos liberados para teste) | Respondida |
| P-013 | **Teto técnico escondido de blocos.** ✅ **Respondida em 2026-12-11 (D-042):** **não terá teto**; só limites por item especial, com números a decidir | Respondida |
| P-014 | **Remover item devolve algo?** Com D-040, torreta, mina, porta e arame têm quantidade limitada: ao remover, o item **volta para a quantidade do jogador**? E o `BreakableBlock`, devolve dinheiro? (o usuário respondeu sobre quantidades, não sobre devolução) | **Resolvida em 2026-12-11 (D-063):** remover devolve a vaga de graça; item destruído volta a vaga na preparação seguinte (recompra com dinheiro: I-038) |
| P-016 | **Câmera: detalhes não ditos (perguntar na hora de implementar, Fase 3):** o **teste de validação da base** (D-039) é em primeira pessoa ou em terceira? O defensor também fica em primeira pessoa durante o ataque (entendi que sim, o usuário disse "todos")? Como o corpo aparece (braços e arma só em primeira pessoa; os outros jogadores veem o corpo inteiro)? A troca de terceira para primeira acontece de que forma ao começar o ataque (corte direto ou transição)? E o campo de visão (FOV) | Aberta | ✅ Encerrada em 2026-12-24: espectador troca de colega pelo botão NEXT e vê a visão dele |
| P-017 | **Números do limite por jogador** de torreta, mina, porta e arame farpado (e do `BreakableBlock`, ligado à economia); se a interface mostra "2/5"; se o limite sobe com o tamanho da plataforma ou com progressão. Código já preparado (D-042) | Aberta **Treliça (D-047, D-048):** limite **10 por enquanto**, confirmado pelo usuário | ✅ Encerrada em 2026-12-24: limites por base existem (D-063); o bloco quebrável é vendido na loja e não tem limite |
| P-020 | ~~Escolher o estilo do ProximityPrompt~~ **Resolvida em 2026-12-11:** o usuário escolheu o nº 13 (Reticle), sem o brilho branco (D-056). Nota: [[12 - Boas Práticas/Estilo do ProximityPrompt (Reticle)]] |
| P-023 | Quando uma base é hospedada para ser atacada, os atacantes entram no servidor onde os defensores construíram, ou defensores e atacantes vão para um servidor novo, separado, onde a base é carregada do save? (recomendado: servidor novo) | Respondida em 2026-12-12 (D-086): defensores e atacantes vão para um servidor novo, onde a base é carregada do save; o servidor da construção fecha. |
| P-027 | Loja: a frase do pedido veio cortada ("Então vamos fazer uma alteração rápida aqui. Que é o seguinte,"). Tirei só os itens fictícios (a loja mostra NO ITEMS YET). Havia mais alguma alteração? | ✅ Encerrada em 2026-12-24: superada pelas mudanças seguintes da loja |
| P-028 | Porta de segurança: quem a fecha? Assumi só defensores; um atacante parado perto da porta segura impede o fechamento (espera o caminho livre). Os limites por base (Small 1, Medium 2, Big 3) são provisórios. A porta fechada deve contar na validação da base? | ✅ Respondida em 2026-12-24: fecha no teste (já era assim desde 2026-12-17) |
| P-029 | Dano dos defensores: entendi "5% a mais" como +5 pontos de redução (70, 75, 80) e "10% a mais" como +10% do dano base por atacante excedente. Mortos contam no número de defensores e atacantes? Hoje contam (todos com Role). Está certo? | ✅ Respondida em 2026-12-24: sem teto de dano; mortos continuam contando (escolheu 'sem teto') |
| P-030 | Mira de 1,25 s: vale para mina e bloco quebrável (a torreta não tem espera). O servidor continua sem conferir o tempo de mira (só o cliente), limitação já conhecida. Quer que o servidor confira? | ✅ Respondida em 2026-12-24: conferir no servidor, e a mira passa a 0,2 s |
| P-031 | Alçapão 1 (item): terá trava como a porta? Pegada 4x1x4, categoria Utilities e limites por base (2, 5, 6) são provisórios; o prompt usa o estilo padrão do Roblox e não o da porta. Pode ficar assim? | ✅ Respondida em 2026-12-24: deixar como está (sem trava; limites 2, 5 e 6) |
| P-032 | Opções do jogador: o padrão da construção no celular é Default (novo)? As opções (otimização e celular) só são salvas fora do Studio; no Studio valem só na sessão. O texto da linha do celular ficou PHONE BUILDING (inglês). Pode ficar? | ✅ Respondida em 2026-12-24: pode ficar (Default e PHONE BUILDING) |
| P-033 | Espectador: clarão do cano, fumaça e cápsula ejetada do espectado não são espelhados (só câmera, braços, arma, mira, ponto, círculo, munição, recarga e tremida). Basta ou quer o resto? | ✅ Respondida em 2026-12-24: quer clarão, fumaça e cápsula no espectador |
| P-035 | Notas do Vault perto do limite: Mapa de Código - HUD e Partida (15,7 KB de 16) e Mapa de Código - Construção (13,1 KB). Posso dividir quando você mandar? | ✅ Encerrada em 2026-12-24: o Vault divide as notas automaticamente |
| P-036 | A trava de parede vale só para trancar/destrancar; estender ao prompt de abrir a porta? | ✅ Respondida em 2026-12-24: sim, travar também o abrir |
| P-037 | Arame: o defensor mantém o dano anterior (1,25 por tick). Era essa a intenção? | ✅ Respondida em 2026-12-24: arame e mina não ferem o defensor na partida |
| P-038 | A porta de segurança fecha mesmo com atacante no vão (pode prender ou empurrar); aceitável? | ✅ Respondida em 2026-12-17: atacante no vão não impede o fechamento (pedido do usuário, está no SecurityDoorServer) |
| P-039 | Showcases de UI: eram 3 ou 4? Qual estilo aplicar ao jogo e o que fazer com os demais? | ✅ Encerrada em 2026-12-24: o estilo foi escolhido (D-069) |
| P-040 | Lobby: a distância de 200 studs da câmera é horizontal (com 150 de altura, a distância real é 250). Era isso, ou 200 em linha reta? | Obsoleta: o redesenho do lobby foi desfeito (D-222) |
| P-041 | Lobby: blur de 20% virou BlurEffect Size 12 (20% de 56). Está bom ou quer mais/menos? | Obsoleta: o redesenho do lobby foi desfeito (D-222) |
| P-042 | A partida real não aplica a escolha DAY/NIGHT do anfitrião (MatchNight só vale no teste e na prévia). Implementar? | ✅ Respondida em 2026-12-24: sim, aplicar DAY/NIGHT na partida |
| P-043 | No teste da base a mina volta na mesma hora e pode explodir de novo embaixo de quem testa (já era assim). Ela deve voltar só depois de alguns segundos? | ✅ Respondida em 2026-12-24: deixar como está (a mina volta na hora no teste da base) |
| P-044 | Tutorial, 6 dúvidas: (a) as 5 paredes iniciais contam nos 15 blocos? hoje sim; (b) save automático só para quem fez o tutorial, ou para todos? (c) 200 moedas de prêmio está bom? (d) ATTACK SOMEONE no fim leva ao lobby (hoje) ou direto para a busca? (e) manter a câmera que vira sozinha uma vez? (f) quais sons: luz andando, passo concluído, bot chegando, vitória | Aberta |
