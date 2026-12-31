---
tipo: ideias-detalhes
status: ativo
verificacao: n/a
criado: 2026-12-11
atualizado: 2026-12-30
resumo: Texto completo das ideias I-031 a I-045 do Base Invaders (tabela de campos de cada uma)
tags: [roblox, ideias, base-invaders]
---
# Ideias I-031 a I-045 · detalhes · Base Invaders

Resumo de todas as ideias (ID, título, status): [[14 - Projetos/Base Invaders/Ideias/Ideias]]. **Nunca apague uma ideia**; mude o status na tabela-resumo **e** aqui.

### I-031 · Sistema de times (atacantes e defensores) e tela de Tab própria
| Campo | Valor |
|---|---|
| Status | ✅ feita |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | 2026-12-15 |
| Relacionada a | [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]], D-059 |

**Descrição:** O jogo precisa de **times** (atacantes e defensores), mas **sem** o sistema antigo de times do Roblox, com a lista de classificação que aparece ao apertar **Tab** (o usuário acha ruim e não quer usar). No lugar, uma **UI própria** ao apertar Tab. O usuário quer decidir **como o jogo detecta quem é defensor e quem é atacante**; esse sistema **tem que ser bem feito**.

**Notas:** 2026-12-11: dito pelo usuário ao implementar a mina (que precisa saber quem é defensor). **Papéis definidos em D-066 (2026-12-11)**: o host é sempre o defensor; o atacante é quem entra pelo matchmaking. **Enquanto isso não existe**, a mina trata como defensor o **dono da mina** e quem tiver o atributo `Role = "Defender"` no jogador (D-059). **Não dito:** como se atribui o papel (o dono da base é o defensor? sorteio? lobby?), o que a tela de Tab mostra, se desliga a lista padrão do Roblox (`StarterGui:SetCoreGuiEnabled(PlayerList, false)`). 2026-12-15: Confirmado pelo usuário em 2026-12-15.

### I-032 · VFX melhor para a explosão da mina
| Campo | Valor |
|---|---|
| Status | 💡 ideia (por enquanto vale a explosão simples) |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | |
| Relacionada a | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Mina]] |

**Descrição:** Trocar a explosão visual atual (a padrão do Roblox, sem som) por uma **explosão com VFX mais detalhado**: ao explodir, **levanta uma nuvem de fumaça**, para deixar o jogo bem mais interessante.

**Notas:** 2026-12-11: dito pelo usuário, que disse que por enquanto a mina explodindo está ok. **Não dito (perguntar só ao implementar):** partículas (fogo, faíscas, poeira), duração da fumaça, som, tremor de câmera, se vale para granadas e torreta também.

### I-033 · Sem regeneração automática de vida; cura só por itens
| Campo | Valor |
|---|---|
| Status | ✅ feita (script Health vazio; itens de cura ficam para depois) |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | 2026-12-15 |
| Relacionada a | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Mina]], [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Arame Farpado]], [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]] |

**Descrição:** **Desligar a regeneração automática de vida** do Roblox. O jogador só **recupera vida por meio de itens**, que serão discutidos depois.

**Notas:** 2026-12-11: dito pelo usuário. Hoje a mina e o arame sofrem a cura automática do Roblox (os testes mostraram alguns pontos a mais). **Não dito (perguntar só ao implementar):** quais itens curam (kit médico, bandagem, outros), quanto curam, se podem ser usados em combate, se valem para atacante e defensor, se a vida volta cheia a cada rodada. 2026-12-15: Confirmado pelo usuário em 2026-12-15. Regeneração desligada pelo script StarterCharacterScripts/Health vazio (D-071); conferido no Studio em Edit, não testado no Play.

### I-034 · Sons da torreta
| Campo | Valor |
|---|---|
| Status | ✅ feita (D-242) |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | 2026-12-22 |
| Relacionada a | D-061, [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Torreta]] |

**Descrição:** Colocar **sons** na torreta: um quando **detecta** um jogador, um para os **tiros** e um para ela **girando**.

**Notas:** 2026-12-11: dito pelo usuário. **Não dito:** quais áudios, volume e distância em que se ouve, se o som do giro para quando ela trava no alvo.

### I-035 · Variações da torreta (giro total ou ângulo fixo)
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | |
| Relacionada a | D-061, [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Torreta]] |

**Descrição:** Ter **variações** da torreta: uma que **gira 360°** (a primeira, D-061) e outra que **prende a visão num ângulo específico designado** (fica parada olhando para uma direção e só vê dentro desse ângulo).

**Notas:** 2026-12-11: dito pelo usuário. **Não dito:** como o dono define o ângulo (alças? valores fixos?), se a de ângulo fixo varre de um lado ao outro, se são itens separados na lista de construção.

### I-036 · Maestria e árvore de habilidades
| Campo | Valor |
|---|---|
| Status | 💡 ideia (desenvolver conforme o projeto avançar) |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | |
| Relacionada a | I-030 (passivas) |

**Descrição:** Criar um sistema de **maestria** e uma **árvore de habilidades (skills)**. O usuário vai desenvolver isso mais para a frente, conforme o projeto avançar.

**Notas:** 2026-12-11: dito pelo usuário, só como conceito. **Não dito (perguntar só ao implementar):** o que dá maestria (usar armas, itens, vitórias), o que a árvore desbloqueia, se é separada para atacante e defensor, se liga às passivas (I-030) e à economia.

### I-037 · Cone de perigo visível na torreta
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | |
| Relacionada a | D-061, I-035, [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Torreta]] |

**Descrição:** Colocar na torreta um **indicador visual**, um **cone** que gira junto com ela, mostrando a **área de perigo**: quem entrar nesse cone passa a ser rajado.

**Notas:** 2026-12-11: dito pelo usuário. O cone de detecção já existe na lógica (±10°, alcance 80 studs, D-061); a ideia é **mostrá-lo**. **Não dito (perguntar só ao implementar):** cor e transparência, se todos veem (atacante e defensor) ou só o dono, se some quando a torreta trava no alvo, se o cone para na primeira parede ou atravessa, se muda com a variação de ângulo fixo (I-035).

### I-038 · Recomprar com dinheiro o item especial destruído
| Campo | Valor |
|---|---|
| Status | 💡 ideia (por enquanto vale a vaga voltar de graça, D-063) |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | |
| Relacionada a | D-063, D-040, [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]] |

**Descrição:** Quando um item especial (mina, torreta, lâmpada etc.) é **destruído na invasão**, o defensor precisaria **recomprá-lo com dinheiro**, ligando o limite à **economia**.

**Notas:** 2026-12-11: o usuário achou **interessante** a recompra com dinheiro; **por enquanto vale a opção A**: a vaga volta na preparação seguinte e o defensor recoloca de graça. **Não dito:** preço de cada item, de onde vem o dinheiro (saque, I-007), se vale para item removido por vontade própria, se o dinheiro é por rodada.

### I-039 · Skins pré-definidas de atacante e defensor
| Campo | Valor |
|---|---|
| Status | ✅ feita (D-315) |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | 2026-12-30 |
| Relacionada a | D-062 (noite), I-031 (times), I-013 (visão noturna) |

**Descrição:** Quando a partida começar e houver **defensores e atacantes**, a **skin de ambos deve ser pré-definida** pelo jogo, para evitar que alguém use uma skin muito escura (preta) e fique **difícil de enxergar no escuro**, já que o dono pode escolher a noite.

**Notas:** 2026-12-11: dito pelo usuário. **Não dito (perguntar só ao implementar):** como são as skins de cada lado (cores, uniforme), se o jogador mantém a aparência original fora da partida (lobby e construção), se acessórios e rosto continuam, se há variações por classe (Fase 8), se a cor ajuda a distinguir os times.

### I-040 · Configurações globais da base antes de hostear
| Campo | Valor |
|---|---|
| Status | ✅ feita |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | 2026-12-15 |
| Relacionada a | D-062, D-064, I-041, [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Escuridão e Luz]] |

**Descrição:** Antes de **hostear a base**, haverá um **botão de configuração** com as **configurações globais da base**. Uma delas é escolher se o **ataque será de dia ou de noite**.

**Notas:** 2026-12-11: dito pelo usuário. Isso **substitui no futuro** o botão Dia/Noite do modo de construção (D-062), que fica só como solução provisória de teste. **Não dito:** o que mais entra nas configurações (dificuldade, tempo de ataque, quantos atacantes), onde fica o botão (lobby, menu), se a escolha é guardada junto com a base salva (Fase 5). 2026-12-15: Marcada como concluída. Pedido do usuário em 2026-12-15.

### I-041 · Painel de teste no modo de construção
| Campo | Valor |
|---|---|
| Status | ✅ feita (D-186) |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | 2026-12-15 |
| Relacionada a | D-064, I-040, [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Escuridão e Luz]] |

**Descrição:** Criar um **painel no modo de construção** para alterar algumas coisas **só como teste**. Uma das opções é deixar **de dia ou de noite**, para o jogador **ver como a base fica visualmente** nos dois casos.

**Notas:** 2026-12-11: dito pelo usuário. **Não dito:** quais outras opções o painel terá, se o painel aparece junto do painel de itens, se o teste volta sozinho para o dia ao sair do modo de construção (pela D-064, sim). 2026-12-15: Teste da base à noite quando o dono escolheu noite, volta ao dia ao fim.

### I-042 · Mínimo e máximo de atacantes escolhidos pelo host
| Campo | Valor |
|---|---|
| Status | ✅ feita (D-187) |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | 2026-12-15 |
| Relacionada a | D-066, I-040, I-011 |

**Descrição:** O **host da base** poderá escolher a **quantidade mínima e máxima de jogadores** que quer para atacar a base dele. Os **atacantes** também poderão **filtrar** a quantidade de atacantes das bases que estão procurando.

**Notas:** 2026-12-11: dito pelo usuário, para desenvolver depois. Provavelmente fica nas configurações da base (I-040) e no matchmaking (Fase 7). **Não dito:** os limites permitidos, o que acontece se faltar gente, tempo de espera. 2026-12-15: Defensor filtra atacantes (D-114) e atacante filtra defensores no Lobby, de 1 a 6.

### I-043 · Defensores causam menos dano nos atacantes
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | |
| Relacionada a | D-066, I-004 |

**Descrição:** Os **defensores causam menos dano** nos atacantes, para que **priorizem a arquitetura da base** (armadilhas, torretas, portas) e usem as armas só para **aparecer, dar uns tirinhos e se reposicionar**, um jogo mais **tático**.

**Notas:** 2026-12-11: dito pelo usuário. Tanto atacantes quanto defensores terão **armas para atirar uns nos outros**. **Não dito:** quanto menos dano (percentual), se vale para todas as armas do defensor ou só as de mão, se a torreta (34 por segundo, D-061) também entra.

### I-044 · Skins de blocos e itens
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | |
| Relacionada a | I-039, I-038 |

**Descrição:** Haverá **skins para os blocos e itens da base**, para dar uma diferenciada: **skin de portas, skin de torretas** e coisas parecidas (minas, arames, lâmpadas, blocos).

**Notas:** 2026-12-11: dito pelo usuário. Os 75 modelos candidatos da Vitrine (`Workspace/VitrineCandidatos`) já têm 5 formatos em 3 acabamentos por item e podem servir de ponto de partida. **Não dito:** como se ganha ou compra, se muda só o visual (sem efeito no jogo), se vale para quem vê a base (atacantes) ou só para o dono.

### I-045 · Decorações para a base
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | |
| Relacionada a | I-044 |

**Descrição:** Poder colocar **decorações** na base: **vasos de planta, quadros** e outras coisas do tipo.

**Notas:** 2026-12-11: dito pelo usuário. **Não dito:** se contam no limite de itens da base (D-063), se o atacante pode destruí-las, se ocupam a grade ou ficam soltas, se ganham categoria própria na interface.

