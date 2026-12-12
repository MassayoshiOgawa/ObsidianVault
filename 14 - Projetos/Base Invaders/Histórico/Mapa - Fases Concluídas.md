---
tipo: roadmap
status: ativo
verificacao: n/a
criado: 2026-12-11
atualizado: 2026-12-12
resumo: Fases concluídas do roteiro do Base Invaders (0, 1, 3 e 5) com todos os passos, movidas do Mapa do Projeto (guia 10, regra 3)
tags: [roblox, roadmap, base-invaders]
---
# Mapa do projeto · Fases concluídas (0, 1, 3 e 5)

Parte do [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]]. As fases abaixo estão **concluídas**; o mapa principal guarda as fases a fazer.

## Fase 0 · Fundação (concluída em 2026-12-10)
Os passos da Fase 0, todos marcados `[x]`, estão em [[14 - Projetos/Base Invaders/Histórico/Mapa - Fase 0 e Histórico do Mapa]].

---

## Fase 1 · Sistema de construção (grade, blocos, modo de construção)
Objetivo: o jogador consegue montar uma base com blocos em grade. Ideias: I-002, I-008, I-017.
**Pré-requisito:** perguntas em [[14 - Projetos/Base Invaders/03 - Decisões]] (P-006).

### 1.1 Decidir antes de codar
- [x] Responder P-006: unidade das medidas, altura e **profundidade** do bloco padrão, medidas de parede, janela e escada (2026-12-10: grade principal de 4 studs, blocos cubos 4x4x4, grade própria por item, D-014; **janela e escada** ficam para quando existirem)
- [x] Definir o **formato de dados da base** (bloco, posição na grade, rotação, formato). Serve ao salvamento (Fase 5) e ao carregamento no servidor de ataque (Fase 7). (2026-12-11: decidido, D-037: versão, `ItemId`, posição relativa à plataforma, giro, `GridY`, tamanho exato, estado e aparência; **ainda não implementado**)
- [x] Decidir onde a base é construída (área do jogador, tamanho do terreno) e o limite de blocos (2026-12-11, D-036: só a plataforma do jogador; tamanho por progressão; **sem limite de blocos; altura máxima 62 studs**, maior em plataformas maiores)
- [x] **Definir os valores** de altura por tamanho de plataforma e a progressão (2026-12-11, D-038: Small 24, Medium 44, Big 56, do topo da plataforma; começa na Small; progressão na Fase 9, todos liberados para teste)
- [x] **Implementar o limite de altura** no servidor e no fantasma do cliente, para colocar e para esticar (2026-12-11, D-038; testado por mim no Play, no PC; falta o usuário ver no celular e testar Medium e Big)
- [x] **Mapa visual:** ilha flutuante de blocos (grama, terra, pedra) em volta das plataformas `Small/Medium/Big`, com ilhas menores e montanhas (I-020, D-023; pedido do usuário em 2026-12-10) (2026-12-10: ilha gerada por [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Mapa Ilha Flutuante]]; testada por mim no Play: o personagem nasce, anda, constrói no plano e na montanha e sobe a montanha pulando; **o usuário ainda não viu o visual** (P-011); celular não testado)
- [x] Confirmar a **estrutura de pastas e scripts** em [[14 - Projetos/Base Invaders/02 - Arquitetura]] (2026-12-10: criada e documentada; ver [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]])

### 1.2 Núcleo
- [x] Grade de construção 4x4 (posicionar, girar, fantasma de pré-visualização) (2026-12-10; cada item com a própria grade, D-014 e D-018; girar é automático para o jogador, D-015; testado por mim no PC com mouse real; celular não testado)
- [x] Blocos iniciais: madeira, pedra, vidro (já existem como Parts 4x4x4 no Workspace) (2026-12-10; também o `BreakableBlock`; os quatro foram colocados no teste)
- [x] Colocar e remover bloco, **validado no servidor** (cliente só envia a intenção) *(colocar: feito e testado; **remover: feito em 2026-12-11 com a ferramenta Delete (só do dono), testado por mim no PC, celular não testado**, P-009; esticar: feito, mesmo status)* **[2026-12-11: o usuário testou a construção no celular e não relatou problemas; colocar, apagar e esticar; limite de altura implementado e testado por mim no PC]**
- [x] Todos os blocos **ancorados** e sem z-fighting *(2026-12-11: o usuário confirmou no jogo que não há mais z-fighting nas árvores)* · histórico: *(ancorados: verificado, 0 peças soltas; **z-fighting: o usuário apontou as árvores ao redor da ilha e eu corrigi em 2026-12-11 (0 pares coplanares medidos); falta ele confirmar visualmente**)*
- [x] Interface de escolha de bloco (inglês, PC e celular) *(feito, por categorias; PC testado; celular só por cálculo de layout, **não testado em aparelho**)* **[2026-12-11: o usuário testou a construção no celular e não relatou problemas; menu de itens]**
- [x] Entrada de controles PC **e** celular, sem quebrar um ao adaptar o outro ([[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]]) *(feito, **não testado no celular**; PC testado com mouse real; a lógica do toque foi testada por chamadas diretas)* **[2026-12-11: o usuário testou a construção no celular e não relatou problemas; toque]**

### 1.3 Variedade
- [x] Formatos do bloco (I-017): ferramenta `Shape` com slab, rampa e escada em madeira, pedra e vidro; **treliça como item separado, escalável**, 2x2x4, limite 10 (D-044 a D-048). *(2026-12-11, feito; **o usuário testou no PC em 2026-12-11 e disse que está tudo ok, treliça incluída**; celular não testado; [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Formatos e Ferramenta Shape]])*
- [x] **Ferramenta de mover e girar** (I-025, D-049, D-050, D-051): ferramenta `Move`, modos Move e Rotate, item pode flutuar *(2026-12-11, testado pelo usuário no PC: o flutuar funcionou e o lugar foi salvo; **celular não testado**; [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Ferramenta Mover e Girar]])*
- [-] Novos tipos de bloco (tijolo, metal, etc.) *(2026-12-11: **adiado a pedido do usuário**; ele diz que os blocos atuais bastam; guardado como I-026)*
- [ ] *(adiado: fazer depois de tiro e explosão da mina, Fases 2 e 3; D-053)* Bloco quebrável (`BreakableBlock`, já existe como Part). *Dito (D-052): quebra com tiro e explosão; não estica; limitado por jogador; estágios de rachadura (I-027). **A decidir ao implementar:** vida, número do limite, estágios e visual*
- [x] Bloco de luz (lâmpada) destrutível (I-012) *(feito em 2026-12-11 junto com a escuridão, D-062; o bloco quebrável continua adiado)*

### 1.4 Fechamento da fase
- [x] Testado no Studio (PC) e conferido o fluxo no celular *(2026-12-11, o usuário testou no celular e disse que está tudo certo)*
- [x] Documentado *(2026-12-11, o usuário conferiu)* em `Sistemas/` e [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
- [x] **O usuário validou** *(2026-12-11: Fase 1 validada; pendentes adiados: novos tipos de bloco I-026, bloco quebrável e bloco de luz D-053, barra em inglês D-054)*

---

## Fase 3 · Combate e invasão
Objetivo: atacar e defender é jogável. Ideias: I-004, I-005, I-007.
- [x] **Câmera em primeira pessoa travada durante o ataque** (D-041, D-066): entra **junto das armas** (precisa de **animação de puxar a arma**); atacantes e defensores têm armas e atiram entre si (defensor com menos dano, I-043); a terceira pessoa só no modo de construção. Perguntas P-016 antes de implementar *(2026-12-11, feito com as armas; aprovado pelo usuário, D-074 e D-076)*
- [-] **Sistema de times**: papéis decididos em D-066 (host = defensor; atacante vem do matchmaking); a **detecção real** liga com o lobby e o matchmaking (Fases 6 e 7); a **tela de Tab própria** (I-031) fica para **depois de finalizar o projeto**. Até lá vale o provisório (dono e atributo `Role`) *(2026-12-11, a detecção real vai com o lobby e o matchmaking, Fases 6 e 7, D-078)*
- [x] **Armas** (feito e testado só no Play com boneco, 2026-12-11; falta 2 jogadores e celular) (D-071: **só pistola e rifle** por enquanto; atacantes **e** defensores; câmera em primeira pessoa junto, **só braços e arma**), dano, munição e **vida** (100 de vida; a morte e o espectador vão para a Fase 7B, D-077) (sem regeneração, I-033; skins pré-definidas, I-039) *(2026-12-11, aprovadas pelo usuário, D-076)*
- [-] Granadas e **flashbang** (I-005): **movidas para a Fase 8** (habilidades), D-078
- [x] **Anti-exploit** do dano das armas: o servidor decide tudo (rate, munição, raio, dano); a **revisão completa** de todos os remotos fica na Fase 10 (2026-12-11, D-078). Regra: tudo que causa dano é validado no servidor ([[12 - Boas Práticas/Segurança e Anti-Exploit]])
- [x] Testado e validado: armas e mira **aprovadas pelo usuário** (D-076); os testes com **2 jogadores** e no **celular** vão para a Fase 7B

---

## Fase 5 · Salvar e carregar bases
Ideia: I-009. Usa o formato de dados definido em 1.1.
- [x] Salvar a base do jogador (DataStore; chave pelo UserId; limites de tamanho) *(2026-12-12, feito em 2026-12-12 (D-080, D-081); DataStore real ainda não testado: o Studio está com o acesso às APIs desligado)*
- [-] Carregar a base ao entrar e no servidor de ataque *(parcial, 2026-12-12: **ao entrar já carrega** o último save em uso, testado em memória; falta o servidor de ataque carregar a base do defensor, Fase 7)* *(2026-12-12, ao entrar carrega o último save em uso (mantido pelo usuário, I-048); servidor de ataque na Fase 7)*
- [x] Várias bases salvas por jogador? (decidir); limite de blocos *(2026-12-12, decidido: 5 saves, com nome e cor (D-081))*
- [x] Proteção contra perda de dados (tentativas, `pcall`, `BindToClose`) *(2026-12-12, feito: tentativas, pcall, nada é escrito se não leu, BindToClose; BindToClose não testado)*
- [x] Testado com sair e voltar; o usuário validou *(2026-12-12, o usuário testou e validou em 2026-12-12: funciona perfeitamente)*

---
