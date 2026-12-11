---
tipo: roadmap
status: ativo
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-11
resumo: Roteiro linear das fases 0 a 11 até o lançamento, com o próximo passo
tags: [roblox, roadmap, base-invaders]
---
# Mapa do projeto · Base Invaders

> **Mapa linear do primeiro passo até o lançamento.** Siga as fases **na ordem**. Quando o usuário perguntar **"qual passo estamos?"** ou **"qual o próximo passo?"**, leia só esta nota, ache a **primeira caixa `[ ]` não marcada** da **fase atual** e responda com ela. A ordem vem da conversa de 2026-12-10: construção primeiro, lobby depois ([[14 - Projetos/Base Invaders/03 - Decisões]], D-012).

## Onde estamos
| Item | Valor |
|---|---|
| **Fase atual** | **Fase 1 · Sistema de construção** (a Fase 0 foi concluída em 2026-12-10) |
| **Próximo passo** | **O usuário testa a ferramenta `Move`** (setas, anéis, passo da grade, parar no último válido), a `Shape` e a treliça; depois, os **novos tipos de bloco** (1.3). Também: olhar z-fighting das árvores e salvar o lugar (Ctrl+S) |
| Atualizado em | 2026-12-11 |

## Como usar e atualizar
1. **Ao terminar qualquer passo:** marque `[x]`, escreva a data entre parênteses e atualize a tabela "Onde estamos" e o [[14 - Projetos/Base Invaders/01 - Estado Atual]] ([[00 - Guias/05 - Como Atualizar a Documentação]]).
2. **Só marque como feito o que foi testado.** Se algo foi feito mas não testado, escreva "(feito, não testado)".
3. **Não pule fases.** Se o usuário quiser mudar a ordem, registre a decisão em [[14 - Projetos/Base Invaders/03 - Decisões]] e ajuste este mapa.
4. **Antes de implementar cada sistema:** faça as perguntas dos pontos "não ditos" da ideia dele (regra do usuário) e espere as respostas.
5. **Nunca apague passos.** Passo cancelado: `[-]` com o motivo.
6. Legenda: `[x]` feito · `[ ]` pendente · `[-]` cancelado.

---

## Fase 0 · Fundação
Objetivo: base do projeto organizada e segura.
- [x] Vault organizado e projeto `Base Invaders` criado, testes antigos arquivados (2026-12-10)
- [x] Conceito do jogo descrito pelo usuário e registrado ([[14 - Projetos/Base Invaders/04 - Design do Jogo]]) (2026-12-10)
- [x] Lugar publicado confirmado: placeId `78887852201083` (D-004) (2026-12-10)
- [x] Regras fixas registradas: medidas múltiplos de 4 (D-007), blocos ancorados (D-008), sem z-fighting (D-011) (2026-12-10)
- [x] Modelos visuais prontos: torreta, mina, arame farpado, porta (sem script) (2026-12-10)
- [x] **Salvar o lugar no Studio** (2026-12-10, informado pelo usuário; ele também **publicou** o jogo)
- [x] **R6 para todos** configurado no Studio, em Game Settings > Avatar (2026-12-10, feito pelo usuário; D-003; não conferi eu mesmo)
- [x] **Backup/versão do lugar** (2026-12-10, feito pelo usuário)
- [x] Definir a **estrutura de places** (2026-12-10): **base e ataque no mesmo place**, com modos diferentes (D-013). O **lobby** continua sendo um place à parte (Fase 6)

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
- [x] **Mapa visual:** ilha flutuante de blocos (grama, terra, pedra) em volta das plataformas `Small/Medium/Big`, com ilhas menores e montanhas (I-020, D-023; pedido do usuário em 2026-12-10) (2026-12-10: ilha gerada por [[14 - Projetos/Base Invaders/Sistemas/Sistema - Mapa Ilha Flutuante]]; testada por mim no Play: o personagem nasce, anda, constrói no plano e na montanha e sobe a montanha pulando; **o usuário ainda não viu o visual** (P-011); celular não testado)
- [x] Confirmar a **estrutura de pastas e scripts** em [[14 - Projetos/Base Invaders/02 - Arquitetura]] (2026-12-10: criada e documentada; ver [[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção]])

### 1.2 Núcleo
- [x] Grade de construção 4x4 (posicionar, girar, fantasma de pré-visualização) (2026-12-10; cada item com a própria grade, D-014 e D-018; girar é automático para o jogador, D-015; testado por mim no PC com mouse real; celular não testado)
- [x] Blocos iniciais: madeira, pedra, vidro (já existem como Parts 4x4x4 no Workspace) (2026-12-10; também o `BreakableBlock`; os quatro foram colocados no teste)
- [x] Colocar e remover bloco, **validado no servidor** (cliente só envia a intenção) *(colocar: feito e testado; **remover: feito em 2026-12-11 com a ferramenta Delete (só do dono), testado por mim no PC, celular não testado**, P-009; esticar: feito, mesmo status)* **[2026-12-11: o usuário testou a construção no celular e não relatou problemas; colocar, apagar e esticar; limite de altura implementado e testado por mim no PC]**
- [ ] Todos os blocos **ancorados** e sem z-fighting *(ancorados: verificado, 0 peças soltas; **z-fighting: o usuário apontou as árvores ao redor da ilha e eu corrigi em 2026-12-11 (0 pares coplanares medidos); falta ele confirmar visualmente**)*
- [x] Interface de escolha de bloco (inglês, PC e celular) *(feito, por categorias; PC testado; celular só por cálculo de layout, **não testado em aparelho**)* **[2026-12-11: o usuário testou a construção no celular e não relatou problemas; menu de itens]**
- [x] Entrada de controles PC **e** celular, sem quebrar um ao adaptar o outro ([[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]]) *(feito, **não testado no celular**; PC testado com mouse real; a lógica do toque foi testada por chamadas diretas)* **[2026-12-11: o usuário testou a construção no celular e não relatou problemas; toque]**

### 1.3 Variedade
- [ ] Formatos do bloco (I-017): ferramenta `Shape` com slab, rampa e escada em madeira, pedra e vidro; **treliça como item separado, escalável**, 2x2x4, limite 10 (D-044 a D-048). *(2026-12-11, feito, **não testado pelo usuário**; testado por mim no Play, PC; [[14 - Projetos/Base Invaders/Sistemas/Construção - Formatos e Ferramenta Shape]])*
- [ ] **Ferramenta de mover e girar** (I-025, D-049, D-050): ferramenta `Move`, modos Move e Rotate *(2026-12-11, feito, **não testado pelo usuário**; testado por mim no Play, PC; [[14 - Projetos/Base Invaders/Sistemas/Construção - Ferramenta Mover e Girar]])*
- [ ] Novos tipos de bloco (tijolo, metal, etc.; lista a escolher com o usuário)
- [ ] Bloco quebrável (`BreakableBlock`, já existe como Part)
- [ ] Bloco de luz (lâmpada) destrutível (I-012)

### 1.4 Fechamento da fase
- [ ] Testado no Studio (PC) e conferido o fluxo no celular (Device Simulator)
- [ ] Documentado em `Sistemas/` e [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
- [ ] **O usuário validou**

---

## Fase 2 · Itens da base (porta, armadilhas, armas defensivas)
Objetivo: o que o defensor coloca na base funciona. Ideias: I-003, I-018, I-012, I-013.
- [ ] Perguntas P-007 respondidas (porta: quem abre e tranca, dois lados, arrombar)
- [ ] **Porta funcional**: abrir/fechar com animação, trancar, luz da trava, som (arquitetura pronta, D-009)
- [ ] **Mina**: detectar pisada, explodir, dano, respawn do item
- [ ] **Arame farpado**: efeito ao encostar (dano, lentidão, etc.; a definir)
- [ ] **Torreta minigun**: mirar, atirar, dano, munição, alcance; **servidor decide**
- [ ] **Escuridão e luz**: lâmpada que se destrói a tiros e visão noturna (I-013)
- [ ] Como o defensor **compra e posiciona** cada item (inventário ou loja de construção)
- [ ] Documentado e testado; o usuário validou

---

## Fase 3 · Combate e invasão
- [ ] **Câmera em primeira pessoa travada durante o ataque** (D-041): ao começar o ataque, todos (atacantes e defensor) em primeira pessoa sem poder sair; a terceira pessoa só no modo de construção/preparação. Perguntas P-016 antes de implementar
Objetivo: atacar e defender é jogável. Ideias: I-004, I-005, I-007.
- [ ] Armas do atacante (quais, dano, munição) e **vida/morte/respawn**
- [ ] Granadas e **flashbang** (I-005)
- [ ] **Anti-exploit**: tudo que causa dano é validado no servidor ([[12 - Boas Práticas/Segurança e Anti-Exploit]])
- [ ] **Saque**: definir o que se procura nas bases e a recompensa (P-004, I-007); implementar
- [ ] Condições de vitória e derrota da invasão, e fim da partida
- [ ] Testado e validado

---

## Fase 4 · Fatia jogável (tudo em um place)
Objetivo: provar que é divertido **antes** de construir o matchmaking.
- [ ] Uma base montada, atacantes de teste e defensor no mesmo place, com início e fim de partida
- [ ] Rodada de teste com pessoas reais (amigos) e anotação do que não funcionou
- [ ] Ajustes de equilíbrio e de controle (PC e celular)
- [ ] **Decisão:** o jogo é divertido o suficiente para seguir? Registrar em Decisões

---

## Fase 5 · Salvar e carregar bases
Ideia: I-009. Usa o formato de dados definido em 1.1.
- [ ] Salvar a base do jogador (DataStore; chave pelo UserId; limites de tamanho)
- [ ] Carregar a base ao entrar e no servidor de ataque
- [ ] Várias bases salvas por jogador? (decidir); limite de blocos
- [ ] Proteção contra perda de dados (tentativas, `pcall`, `BindToClose`)
- [ ] Testado com sair e voltar; o usuário validou

---

## Fase 5B · Teste de validação da base (novo em 2026-12-11, D-039)
Objetivo: provar que a base salva é **possível e justa** antes de poder ser hospedada. Perguntas em aberto: P-015.
- [ ] Perguntas P-015 respondidas (ponto de chegada, tempo limite, inimigos ou armadilhas durante o teste, refazer, servidor só do jogador)
- [ ] **Ponto de chegada** definido na base (marcado pelo jogador ou pelo jogo) e **tempo limite** configurável (ModuleScript)
- [ ] Fluxo: nascer no spawn, entrar na base e chegar ao ponto dentro do tempo; **o servidor decide** se passou
- [ ] Só quem **passou no teste** pode hostear a base (guardar o resultado junto do salvamento)
- [ ] Testado em PC e celular; o usuário validou

---

## Fase 6 · Lobby
Objetivo: o place inicial onde o jogador escolhe o que fazer. Ideias: I-006, I-011.
- [ ] Place do lobby criado dentro da mesma experiência
- [-] ~~Mapa do lobby, spawn e visual~~ (cancelado em 2026-12-11, D-039: o lobby é só uma **tela**, o jogador não anda por um mapa)
- [ ] Interface **JOGAR** (a **tela do lobby**, sem mapa): escolher **atacar** ou **hostear uma base** (inglês, PC e celular)
- [ ] **Party**: formar grupo antes de buscar partida ([[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]]; usar `Player.PartyId` e `SocialService`)
- [ ] Ir para a **base própria** e construir (passa pela Fase 1)
- [ ] Botão "estou pronto" para a base entrar na fila de defesa
- [ ] Testado; o usuário validou

---

## Fase 7 · Matchmaking e teleporte (o sistema que liga tudo)
Objetivo: parear atacantes com uma base que se defende. Ideias: I-010, I-011.
- [ ] Perguntas P-005 respondidas (tamanho das partidas e parties, atacantes por base, duração, o que cada lado ganha)
- [ ] **Fila de defensores** e **fila de atacantes** (por exemplo, `MemoryStoreService`)
- [ ] Parear e criar o servidor da partida (**servidor reservado**)
- [ ] **Teleportar a party inteira** numa chamada só, mantendo o grupo no mesmo time
- [ ] Carregar a base do defensor no servidor de ataque (usa Fase 5)
- [ ] Voltar ao lobby ao terminar; pontuação e recompensas
- [ ] Tratar falhas: jogador sai, fila vazia, teleporte que falha
- [ ] Testado com vários jogadores (Party Simulator e teste real); o usuário validou

---

## Fase 8 · Classes e habilidades
Ideias: I-014, I-015, I-016.
- [ ] Perguntas respondidas (quantas classes, escolha, cooldown, vale para os dois lados)
- [ ] Sistema de classes (uma habilidade por jogador na partida)
- [ ] Habilidade: câmera que vê o jogador é apagada em 1 s (I-015); câmeras como item (decidir)
- [ ] Habilidade: drone controlável por alguns segundos (I-016), em PC e celular
- [ ] Testado e equilibrado

---

## Fase 9 · Economia e progressão
Pasta de apoio: [[09 - Economia e Monetização/_Índice]].
- [ ] Definir moedas, recompensas e progressão
- [ ] Loja de blocos e itens
- [ ] **`BreakableBlock` comprado com dinheiro** (D-040) e quantidade limitada de torreta, mina, porta e arame (números a perguntar)
- [ ] **Como se libera Medium e Big** (progressão da plataforma, D-038)
- [ ] Monetização (gamepasses e produtos, se houver) sem pay-to-win injusto
- [ ] Salvar progresso do jogador

---

## Fase 10 · Polimento e segurança
- [ ] Som, efeitos, feedback de dano na tela, animações
- [ ] Performance (muitos blocos e peças): [[10 - Performance/_Índice]]
- [ ] Revisão anti-exploit de todos os RemoteEvents
- [ ] Teste final em PC e celular, controle e interface
- [ ] Tutorial curto para o jogador novo

---

## Fase 11 · Lançamento
Ver [[11 - Teste e Publicação/Checklist de Lançamento]].
- [ ] Ícone, miniatura e descrição ([[11 - Teste e Publicação/Thumbnail e Descrição]])
- [ ] Testes em dispositivos ([[11 - Teste e Publicação/Teste em Dispositivos]])
- [ ] Textos do jogo conferidos: **tudo em inglês**
- [ ] Publicar, observar os primeiros jogadores, corrigir o que aparecer

---

## Histórico do mapa
| Data | Mudança |
|---|---|
| 2026-12-11 | **Regra da câmera registrada (D-041):** ataque em primeira pessoa travada, terceira pessoa só na construção; novo passo na Fase 3 |
| 2026-12-11 | **Fluxo do jogador registrado (D-039):** lobby é só uma tela (passo do mapa do lobby cancelado), novo **teste de validação da base (Fase 5B)**; alturas por plataforma decididas (D-038); regra de quantidade dos itens (D-040) |
| 2026-12-11 | **Passo 1.1 respondido pelo usuário** (D-036, D-037): regras da base e formato de dados decididos; novo passo para os valores de altura (P-012) |
| 2026-12-10 | **Mapa: ilha flutuante** de blocos (grama, terra, pedra) em volta das plataformas, com montanhas e 13 ilhas menores (I-020). Gerada por ferramenta de edição; testada por mim no Play. Falta o usuário aprovar o visual (P-011) |
| 2026-12-10 | **Sistema de construção (primeira versão):** interface por categorias, fantasma, grade própria por item, validação no servidor. Marcados 1.1 (P-006 e estrutura) e 1.2 (grade e blocos iniciais). Faltam: remover bloco, teste no celular, formato de dados, área da base (P-008) |
| 2026-12-10 | **Fase 0 concluída.** Lugar salvo e publicado, R6 ativado, backup feito e estrutura de places decidida (D-013). Fase atual: 1 |
| 2026-12-10 | Mapa criado a partir da conversa de planejamento (construção antes do lobby) |
