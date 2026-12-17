---
tipo: ideias-detalhes
status: ativo
verificacao: n/a
criado: 2026-12-11
atualizado: 2026-12-17
resumo: Texto completo das ideias I-016 a I-030 do Base Invaders (tabela de campos de cada uma)
tags: [roblox, ideias, base-invaders]
---
# Ideias I-016 a I-030 · detalhes · Base Invaders

Resumo de todas as ideias (ID, título, status): [[14 - Projetos/Base Invaders/Ideias/Ideias]]. **Nunca apague uma ideia**; mude o status na tabela-resumo **e** aqui. Outras faixas: [[14 - Projetos/Base Invaders/Ideias/Ideias]] (seção Detalhes).

## Ideias
### I-016 · Habilidade: drone controlável por alguns segundos
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-10 |
| Concluída | |
| Relacionada a | [[14 - Projetos/Base Invaders/04 - Design do Jogo]] |

**Descrição:** Outra habilidade: **jogar um drone** que o jogador pode **controlar por alguns segundos**.

**Notas:** Depende de I-014. Não dito: duração exata, se o drone ataca ou só observa, controles no celular e no PC (regra geral: PC e celular).

### I-017 · Ferramentas de formato do bloco no modo de construção
| Campo | Valor |
|---|---|
| Status | ✅ implementada em 2026-12-11 (slab, rampa e escada pela Shape; treliça como item separado, D-044 a D-047); falta o usuário testar |
| Origem | usuário |
| Registrada | 2026-12-10 |
| Concluída | |
| Relacionada a | [[14 - Projetos/Base Invaders/04 - Design do Jogo]] |

**Descrição:** No **modo de construção** haverá **ferramentas para mudar o formato do bloco**: deixá-lo em formato de **slab** (como no Minecraft), de **rampa**, de **escada**, de **treliça**, entre outros tipos de formato que serão discutidos mais tarde.

**Notas:** Depende de I-002. Deve respeitar as regras de medidas e de ancoragem (D-007 e D-008). Só anotado como ideia; a lista final de formatos e os detalhes ficam para depois.

### I-018 · Sistema de porta (dobradiça, maçaneta, animação)
| Campo | Valor |
|---|---|
| Status | ✅ feita (D-055) |
| Origem | usuário |
| Registrada | 2026-12-10 |
| Concluída | 2026-12-11 |
| Relacionada a | [[14 - Projetos/Base Invaders/02 - Arquitetura]] |

**Descrição:** O usuário criou um modelo de porta e pediu que ele fosse melhorado e **arquitetado** para, no futuro, receber um **sistema de porta** funcional, com **dobradiça**, **maçaneta**, **animação** e o que mais fizer sentido.

**Notas:** 2026-12-10: o modelo foi reformado e preparado (porta 4x8, ver "Porta" em [[14 - Projetos/Base Invaders/02 - Arquitetura]] e D-009). O **sistema ainda não foi programado**. Depende de I-002 (blocos) e da regra de medidas (D-007: porta 4x8). Pontos em aberto em P-007. 2026-12-15: Conferido em 2026-12-15: DoorServer, DoorClient e DoorConfig no Studio; o modelo antigo dizia 'não programado'.

### I-019 · Interface de construção com categorias
| Campo | Valor |
|---|---|
| Status | ✅ feita |
| Origem | usuário |
| Registrada | 2026-12-10 |
| Concluída | 2026-12-15 |
| Relacionada a | [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]] |

**Descrição:** O sistema de construção deve ter uma **UI para trocar os blocos**, selecionados por **categoria** (por exemplo: posicionáveis, utilitários, blocos hostis e outras). O jogador escolhe qual bloco quer posicionar na base dele. Deve seguir a regra de UI (Scale, `UIAspectRatioConstraint`) e funcionar em celular e PC.

**Notas:** 2026-12-10: o usuário mandou começar o sistema de construção; a UI faz parte da Fase 1 do mapa. Baseada no sistema de testes arquivado, que serve só de referência. **Primeira versão feita:** categorias `Blocks`, `Utilities` e `Hostile`, botão BUILD e tecla B ([[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]]). Falta o usuário testar no PC e no celular. 2026-12-15: Confirmado pelo usuário em 2026-12-15. Usuário validou a interface.

### I-020 · Mapa: ilha flutuante com ilhas menores e montanhas
| Campo | Valor |
|---|---|
| Status | ✅ feita |
| Origem | usuário |
| Registrada | 2026-12-10 |
| Concluída | 2026-12-15 |
| Relacionada a | [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]], [[13 - Referências Visuais/Prints/Mapas/Mapa - Ilha Flutuante (referência)]] |

**Descrição:** O usuário achou o mapa atual "muito simples" e mandou uma imagem de referência: uma **ilha flutuante** feita de **blocos de pedra, terra e grama**, com **ilhas flutuantes menores em volta** e **montanhas**. A ilha deve ficar **em volta das plataformas de base** (`Small` no Workspace; `Medium` e `Big` em `ReplicatedStorage/BaseSizes`).

**Notas:** 2026-12-10: o usuário anexou o print do jogo e a referência (guardados em [[13 - Referências Visuais/Prints/Mapas/Mapa - Ilha Flutuante (referência)]]). Detalhes **não ditos** (decididos por proposta do Claude e a confirmar): tamanho da ilha, quantas ilhas menores, onde ficam as montanhas, lago e céu. **Primeira versão feita:** ilha de ~520 x 460 studs, 6 montanhas em degraus e 13 ilhas menores, gerada por ferramenta de edição ([[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Mapa Ilha Flutuante]]). Não pedidos e **não feitos**: lago, nuvens, céu e neblina da referência (P-011). 2026-12-15: Confirmado pelo usuário em 2026-12-15. Usuário aprovou o visual.

### I-021 · Ferramentas de construção (esticar blocos, pincel de cor, outras)
| Campo | Valor |
|---|---|
| Status | ✅ feita |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | 2026-12-15 |
| Relacionada a | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]], [[14 - Projetos/Base Invaders/Ideias/Ideias]] (I-017, I-019) |

**Descrição:** O jogo terá **ferramentas de construção**, por exemplo: uma para **esticar os blocos** e um **pincel para pintar a cor dos blocos**. O usuário disse "entre outros", ou seja, haverá **outras ferramentas, ainda não definidas**.

**Notas:** 2026-12-11: só anotado como ideia, sem implementar. **Não dito (perguntar só ao implementar):** como o esticar funciona (arrastar? até onde? respeita a grade de 4?), se o bloco esticado continua de 4x4x4 ou vira outra medida, paleta de cores do pincel (livre ou fixa), se pintar vale para todos os blocos, quais são as outras ferramentas, custo ou limite, e como aparecem na interface (provável nova categoria no painel de construção, I-019). Deve seguir as regras de medidas e ancoragem (D-007, D-008, D-014), valer em PC e celular (D-017) e ser validada no servidor (D-021). Parente de I-017 (formatos do bloco). **2026-12-11:** a ferramenta de **esticar** (passos de 1 stud, só blocos) e a de **apagar** foram implementadas (D-031; ver [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]]); o **pincel de cor** e as outras seguem como ideia. 2026-12-15: Confirmado pelo usuário em 2026-12-15. Esticar, apagar e Move & Rotate; o pincel de cor continua na I-056.

### I-022 · Área de base como efeito visual (no lugar das plataformas)
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | |
| Relacionada a | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]], [[14 - Projetos/Base Invaders/Ideias/Ideias]] (I-020), D-032, P-008 |

**Descrição:** Hoje a área de construção é uma **parte** (as plataformas `Small`, `Medium`, `Big`). No futuro, em vez de uma parte, a área será um **elemento visual**, do tipo **efeito visual** (**transparente e brilhante**), que **mostra a área demarcada** onde se pode construir.

**Notas:** 2026-12-11: só anotado como ideia, sem implementar. **Não dito (perguntar só ao implementar):** formato do efeito (caixa, borda, chão brilhante, partículas), cor e animação, como o tamanho (Small, Medium, Big) é escolhido, se a regra de construção passa a ler a área do efeito em vez da tag `BuildBase` das peças, e o que fica sob o efeito (a grama da ilha?). Até lá vale a regra atual de D-032.

### I-023 · Habilidade: flashbang
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | |
| Relacionada a | [[14 - Projetos/Base Invaders/04 - Design do Jogo]], I-014 (classes), I-005 (flashbang e granadas), I-015, I-016 |

**Descrição:** A **flashbang** entra na lista de **habilidades especiais**, junto com a câmera que é apagada em 1 s (I-015) e o drone (I-016). Regra já registrada em I-014: **cada jogador tem uma habilidade só durante a partida**.

**Notas:** 2026-12-11: o usuário disse que depois desenvolve mais. Depende de I-014. **Não dito (perguntar só ao implementar):** se esta habilidade é a mesma flashbang de I-005 (item) ou uma versão própria, quantos usos por partida, duração e alcance do efeito, se cega atacantes, defensores ou ambos, e como se usa no celular e no PC.

### I-024 · Cooldown de pulo durante a partida
| Campo | Valor |
|---|---|
| Status | ❌ descartada |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | |
| Relacionada a | [[14 - Projetos/Base Invaders/04 - Design do Jogo]] |

**Descrição:** Durante a partida, os jogadores que estão jogando **um contra o outro** terão um **cooldown de pulo**: o jogador só pode pular de novo **cerca de 1 segundo depois de ter pulado E ter tocado o chão** (exemplo dado pelo usuário: "1 segundo").

**Notas:** 2026-12-11: só anotado como ideia, sem implementar. O "1 segundo" foi dado como exemplo, então o valor final está em aberto. **Não dito (perguntar só ao implementar):** se o tempo conta a partir do pouso ou do pulo; se vale para atacantes, defensores ou ambos; se vale só na fase de combate (e não ao construir); se há aviso na tela (barra ou ícone) e como fica no celular e no PC (regra geral: PC e celular). Ao implementar, o servidor deve decidir (D-021). 2026-12-15: Descartada. Pedido do usuário em 2026-12-15.

### I-025 · Ferramenta de mover e girar itens colocados
| Campo | Valor |
|---|---|
| Status | ✅ implementada em 2026-12-11 (D-049, D-050); falta o usuário testar |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | |
| Relacionada a | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]], I-017, I-021 |

**Descrição:** Além das ferramentas Build, Delete e Stretch, haverá **uma ferramenta para movimentar e girar** os itens já colocados, e **outra (`Shape`) que coloca os formatos** (slab, rampa, escada, treliça: I-017).

**Notas:** 2026-12-11: dito pelo usuário na conversa do passo 1.3. **Não dito (perguntado ao implementar, P-018):** como mover (arrastar, setas), passos de giro, quais itens, regras de validação (as mesmas da colocação).

### I-026 · Adicionar mais tipos de bloco
| Campo | Valor |
|---|---|
| Status | 💡 ideia (adiada pelo usuário; pular o 1.3 por ora) |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | |
| Relacionada a | [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]], I-017 |

**Descrição:** Mais tipos de bloco de construção (tijolo, metal etc.) além de madeira, pedra e vidro. O usuário disse que **por enquanto os blocos existentes bastam** e que ele mesmo vai inserir mais depois.

**Notas:** 2026-12-11: o usuário mandou **pular o passo 1.3 "Novos tipos de bloco"** e deixar registrado para lembrar no futuro. **Não dito (perguntar só ao implementar):** quais tipos, material e cor, transparência, se entram em Blocks (esticáveis) e se ganham formatos (Shape).

### I-027 · Bloco quebrável com estágios de rachadura
| Campo | Valor |
|---|---|
| Status | ✅ feita (D-205: 3 estágios de rachadura, quebra no 8º tiro) |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | 2026-12-17 |
| Relacionada a | [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]], I-012 |

**Descrição:** O bloco quebrável (`BreakableBlock`) **não quebra de uma vez**: ele passa por **estágios de rachadura** conforme leva dano e, **ao chegar no estágio final, quebra**.

**Notas:** 2026-12-11: o usuário achou boa a ideia e mandou registrar. **Não dito (perguntar só ao implementar):** quantos estágios, vida total, visual de cada estágio, som.

### I-028 · Arrombar a porta
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | |
| Relacionada a | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Porta]], I-012 |

**Descrição:** Um **sistema de arrombamento de porta**: dá para arrombar ou destruir a porta (hoje ela só abre, fecha e tranca). O usuário disse que faremos isso no futuro.

**Notas:** 2026-12-11: dito pelo usuário ao implementar a porta. **Não dito (perguntar só ao implementar):** como arromba (tiro, explosão, ferramenta, tempo), quanta vida a porta tem, se quebra de vez ou tem estágios, se o defensor pode consertar. Depende do sistema de tiros e explosão (D-053).

### I-029 · Lockpick
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | |
| Relacionada a | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Porta]], I-028, I-030 |

**Descrição:** O conceito de **lockpick**: abrir uma porta trancada sem arrombá-la. Hoje a porta trancada só destranca do mesmo lado em que foi trancada (D-055); o lockpick seria um jeito de o outro lado abrir.

**Notas:** 2026-12-11: dito pelo usuário. Uma **passiva** (I-030) poderia fazer o lockpick **não fazer barulho nenhum**, para o defensor da base não ouvir nada. **Não dito (perguntar só ao implementar):** quem usa, como funciona (tempo, minijogo), se faz barulho por padrão, se gasta, se o defensor percebe de outro jeito. Hoje a porta nem tem som.

### I-030 · Sistema de passivas
| Campo | Valor |
|---|---|
| Status | 💡 ideia (a desenvolver mais para a frente) |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | |
| Relacionada a | I-029, [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]] (Fase 8, classes e habilidades) |

**Descrição:** Um **sistema de passivas**: habilidades que ficam ativas sem o jogador acionar. **Tanto o atacante quanto o defensor** podem ter passivas.

**Exemplo dado pelo usuário:** usar o lockpick **sem fazer nenhum barulho**, para o defensor da base não escutar nada (I-029).

**Notas:** 2026-12-11: o usuário pediu para registrar **só como ideia**; é um sistema para desenvolver bem mais para a frente. **Não dito:** quais passivas existem, quantas por jogador, como se ganha ou escolhe, se ligam às classes (Fase 8) ou à progressão (Fase 9).
