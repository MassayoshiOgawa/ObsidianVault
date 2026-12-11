---
tipo: roadmap
status: ativo
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox, roadmap, base-invaders]
---
# Mapa do projeto · Base Invaders

> **Mapa linear do primeiro passo até o lançamento.** Siga as fases **na ordem**. Quando o usuário perguntar **"qual passo estamos?"** ou **"qual o próximo passo?"**, leia só esta nota, ache a **primeira caixa `[ ]` não marcada** da **fase atual** e responda com ela. A ordem vem da conversa de 2026-12-10: construção primeiro, lobby depois ([[14 - Projetos/Base Invaders/03 - Decisões]], D-012).

## Onde estamos
| Item | Valor |
|---|---|
| **Fase atual** | **Fase 0 · Fundação** (quase pronta), depois **Fase 1 · Sistema de construção** |
| **Próximo passo** | Fase 0: **salvar o lugar no Studio** e **confirmar R6 em Game Settings**. Depois, Fase 1, passo 1.1: **responder as perguntas das medidas** (P-006) |
| Atualizado em | 2026-12-10 |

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
- [ ] **Salvar o lugar no Studio** (nada do que foi construído foi salvo ainda)
- [ ] **R6 para todos** configurado no Studio, em Game Settings > Avatar (o usuário fará, D-003)
- [ ] **Backup/versão do lugar** (cópia do arquivo ou versão salva): o código do jogo só existe dentro do Studio
- [ ] Definir a **estrutura de places** (D-012 pede decidir antes da Fase 5): um place só para base e ataque, com modos diferentes, ou places separados?

---

## Fase 1 · Sistema de construção (grade, blocos, modo de construção)
Objetivo: o jogador consegue montar uma base com blocos em grade. Ideias: I-002, I-008, I-017.
**Pré-requisito:** perguntas em [[14 - Projetos/Base Invaders/03 - Decisões]] (P-006).

### 1.1 Decidir antes de codar
- [ ] Responder P-006: unidade das medidas, altura e **profundidade** do bloco padrão, medidas de parede, janela e escada
- [ ] Definir o **formato de dados da base** (bloco, posição na grade, rotação, formato). Isso servirá ao salvamento (Fase 5) e ao carregamento no servidor de ataque (Fase 7)
- [ ] Decidir onde a base é construída (área do jogador, tamanho do terreno) e o limite de blocos
- [ ] Confirmar a **estrutura de pastas e scripts** em [[14 - Projetos/Base Invaders/02 - Arquitetura]]

### 1.2 Núcleo
- [ ] Grade de construção 4x4 (posicionar, girar, fantasma de pré-visualização)
- [ ] Blocos iniciais: madeira, pedra, vidro (já existem como Parts 4x4x4 no Workspace)
- [ ] Colocar e remover bloco, **validado no servidor** (cliente só envia a intenção)
- [ ] Todos os blocos **ancorados** e sem z-fighting
- [ ] Interface de escolha de bloco (inglês, PC e celular)
- [ ] Entrada de controles PC **e** celular, sem quebrar um ao adaptar o outro ([[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]])

### 1.3 Variedade
- [ ] Formatos do bloco: slab, rampa, escada, treliça (I-017)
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

## Fase 6 · Lobby
Objetivo: o place inicial onde o jogador escolhe o que fazer. Ideias: I-006, I-011.
- [ ] Place do lobby criado dentro da mesma experiência
- [ ] Mapa do lobby, spawn e visual
- [ ] Interface **JOGAR**: escolher **atacar** ou **defender** (inglês, PC e celular)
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
| 2026-12-10 | Mapa criado a partir da conversa de planejamento (construção antes do lobby) |
