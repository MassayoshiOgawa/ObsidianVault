---
tipo: roadmap
status: ativo
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-12
resumo: Roteiro linear das fases 0 a 11 até o lançamento, com o próximo passo
tags: [roblox, roadmap, base-invaders]
---
# Mapa do projeto · Base Invaders

> **Mapa linear do primeiro passo até o lançamento.** Siga as fases **na ordem**. Quando o usuário perguntar **"qual passo estamos?"** ou **"qual o próximo passo?"**, leia só esta nota, ache a **primeira caixa `[ ]` não marcada** da **fase atual** e responda com ela. A ordem vem da conversa de 2026-12-10: construção primeiro, lobby depois ([[14 - Projetos/Base Invaders/03 - Decisões]], D-012).

## Onde estamos
| Item | Valor |
|---|---|
| **Fase atual** | **Fase 5 · Salvar e carregar bases** (Fases 0 a 3 fechadas em 2026-12-11; a Fase 4 espera a partida completa, D-077) |
| **Próximo passo** | Fase 6 (lobby): a tela está pronta só como interface (D-093). Falta o usuário ver e validar, decidir se limpa o place do lobby (cópia das ilhas) e depois dar função aos botões (party, ATTACK, BUILD BASE) |
| Atualizado em | 2026-12-12 |

## Como usar e atualizar
1. **Ao terminar qualquer passo:** marque `[x]`, escreva a data entre parênteses e atualize a tabela "Onde estamos" e o [[14 - Projetos/Base Invaders/01 - Estado Atual]] ([[00 - Guias/05 - Como Atualizar a Documentação]]).
2. **Só marque como feito o que foi testado.** Se algo foi feito mas não testado, escreva "(feito, não testado)".
3. **Não pule fases.** Se o usuário quiser mudar a ordem, registre a decisão em [[14 - Projetos/Base Invaders/03 - Decisões]] e ajuste este mapa.
4. **Antes de implementar cada sistema:** faça as perguntas dos pontos "não ditos" da ideia dele (regra do usuário) e espere as respostas.
5. **Nunca apague passos.** Passo cancelado: `[-]` com o motivo.
6. Legenda: `[x]` feito · `[ ]` pendente · `[-]` cancelado.

---

## Fases 0 e 1 · concluídas (2026-12-10 e 2026-12-11)
Fundação e sistema de construção: **validadas pelo usuário**. Lista completa em [[14 - Projetos/Base Invaders/05 - Mapa do Projeto - Fases 0 e 1]].

---

## Fase 2 · Itens da base (porta, armadilhas, armas defensivas)
Objetivo: o que o defensor coloca na base funciona. Ideias: I-003, I-018, I-012, I-013.
- [x] Perguntas P-007 respondidas *(2026-12-11, D-055; arrombar vira I-028)*
- [x] **Porta funcional**: abrir/fechar com animação, trancar, luz da trava *(2026-12-11, feito; testado por mim no PC com teclado real; **o usuário e o celular ainda não testaram**; **sem som**; [[14 - Projetos/Base Invaders/Sistemas/Sistema - Porta]])*
- [x] **Mina**: detectar pisada, explodir, dano, quebrar vidro *(2026-12-11, feito; testado por mim no Play; **o usuário, o visual, o som e o celular ainda não**; não renasce, D-059; [[14 - Projetos/Base Invaders/Sistemas/Sistema - Mina]])*
- [x] **Arame farpado**: atravessável, lentidão e dano por segundo *(2026-12-11, feito; testado por mim no Play; **o usuário, som, visual e celular ainda não**; D-060; [[14 - Projetos/Base Invaders/Sistemas/Sistema - Arame Farpado]])*
- [x] **Torreta minigun**: gira, trava no atacante, atira; **servidor decide** *(2026-12-11, feito; testado por mim no Play; **o usuário, som, visual e celular ainda não**; sem munição por ora; D-061; [[14 - Projetos/Base Invaders/Sistemas/Sistema - Torreta]])*
- [x] **Escuridão e luz**: lâmpada destrutível por tiro e mina (o botão Dia/Noite foi **removido**, D-065; volta como I-040 e I-041) *(2026-12-11, feito; testado por mim no Play; **o usuário, o visual e o celular ainda não**; visão noturna (I-013) fica para depois; D-062; [[14 - Projetos/Base Invaders/Sistemas/Sistema - Escuridão e Luz]])*
- [x] Como o defensor **obtém e posiciona** cada item: **limite por base conforme o tamanho**, contador "2/5" no botão, remover devolve *(2026-12-11, feito; testado por mim no Play; o usuário e o celular ainda não; D-063; recompra com dinheiro: I-038)*
- [ ] Documentado e testado; o usuário validou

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

## Fase 4 · Fatia jogável (tudo em um place)
Objetivo: provar que é divertido **antes** de construir o matchmaking. **Ajuste D-077:** precisa de partida com início e fim e de mais jogadores, então fica **depois da Fase 7B**.
- [ ] Uma base montada, atacantes de teste e defensor no mesmo place, com início e fim de partida
- [ ] Rodada de teste com pessoas reais (amigos) e anotação do que não funcionou
- [ ] Ajustes de equilíbrio e de controle (PC e celular)
- [ ] **Decisão:** o jogo é divertido o suficiente para seguir? Registrar em Decisões

---

## Fase 5 · Salvar e carregar bases
Ideia: I-009. Usa o formato de dados definido em 1.1.
- [x] Salvar a base do jogador (DataStore; chave pelo UserId; limites de tamanho) *(2026-12-12, feito em 2026-12-12 (D-080, D-081); DataStore real ainda não testado: o Studio está com o acesso às APIs desligado)*
- [-] Carregar a base ao entrar e no servidor de ataque *(parcial, 2026-12-12: **ao entrar já carrega** o último save em uso, testado em memória; falta o servidor de ataque carregar a base do defensor, Fase 7)* *(2026-12-12, ao entrar carrega o último save em uso (mantido pelo usuário, I-048); servidor de ataque na Fase 7)*
- [x] Várias bases salvas por jogador? (decidir); limite de blocos *(2026-12-12, decidido: 5 saves, com nome e cor (D-081))*
- [x] Proteção contra perda de dados (tentativas, `pcall`, `BindToClose`) *(2026-12-12, feito: tentativas, pcall, nada é escrito se não leu, BindToClose; BindToClose não testado)*
- [x] Testado com sair e voltar; o usuário validou *(2026-12-12, o usuário testou e validou em 2026-12-12: funciona perfeitamente)*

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
- [ ] Interface **JOGAR** (a **tela do lobby**, sem mapa): escolher **atacar** ou **hostear uma base** (inglês, PC e celular) *(parcial, 2026-12-12: **tela pronta só como interface** (D-093), copiada da imagem de referência, com LOADOUT; PC testado, celular testado só no Studio; os botões ainda não fazem nada; [[14 - Projetos/Base Invaders/Sistemas/Sistema - Lobby (Tela Inicial)]])*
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
- [ ] **Sistema de partida bem feito (D-071):** morreu vira **espectador**; quando **todos os atacantes morrem** aparece a **cena de vitória com recompensas**; fim da partida; condições de derrota
- [ ] Voltar ao lobby ao terminar; pontuação e recompensas
- [ ] Tratar falhas: jogador sai, fila vazia, teleporte que falha
- [ ] Testado com vários jogadores (Party Simulator e teste real); o usuário validou

---

## Fase 7B · Partida completa (depois do matchmaking, D-077)
Objetivo: o que acontece **dentro** da partida, quando já dá para juntar vários jogadores. O usuário decidiu **pular isso agora** (está sozinho no teste) e fazer **só depois que o matchmaking funcionar**. Já decidido (D-071 a D-073): 100 de vida sem regeneração; **morreu = espectador** (atacante ou defensor), vendo pela câmera de um colega vivo, com **botão para trocar de colega**; **time todo morto = câmera livre** atravessando blocos; a partida acaba quando **todos os atacantes morrem** (vitória dos defensores, com tela de vitória e recompensas) ou quando **todos os defensores morrem** ou **um atacante leva o objeto valioso para fora da base** (vitória dos atacantes).
- [ ] Perguntas respondidas na hora (como trocar de colega, tela de fim de partida, tempo máximo, o que acontece com o objeto ao morrer)
- [ ] **Vida e morte** de verdade (matar jogadores, derrubar o papel, soltar a arma) e **espectador** (câmera do colega, botão de trocar, câmera livre quando o time todo morre)
- [ ] **Saque / objetivo**: os atacantes invadem para pegar **algo especial** e levar para **fora da base** (D-073); definir o objeto, como se carrega e a recompensa (P-004, I-007); implementar
- [ ] **Condições de vitória e derrota** e **fim da partida** com a UI de vitória e **recompensas**
- [ ] Testado com vários jogadores (Party Simulator e teste real); o usuário validou

---

## Fase 8 · Classes e habilidades
Ideias: I-014, I-015, I-016.
- [ ] Perguntas respondidas (quantas classes, escolha, cooldown, vale para os dois lados)
- [ ] **Granadas e flashbang** (I-005), vindos da Fase 3 (D-078): são habilidades; o usuário quer o básico funcionando antes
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
- [ ] **Refazer o visual das armas** (modelos, animações de saque como no CS2, I-047), **a interface das armas** (caixa de munição, botões de toque) e **um pouco do visual da mira** (o funcionamento da mira foi aprovado, D-075); os atuais são provisórios (D-076)
- [ ] Performance (muitos blocos e peças): [[10 - Performance/_Índice]]
- [ ] Revisão anti-exploit de todos os RemoteEvents
- [ ] Teste final em PC e celular, controle e interface
- [ ] Tutorial curto para o jogador novo

---

## Fase 11 · Lançamento
Ver [[11 - Teste e Publicação/Checklist de Lançamento]].
- [ ] Ícone, miniatura e descrição ([[11 - Teste e Publicação/Thumbnail e Descrição]])
- [ ] Testes em dispositivos ([[11 - Teste e Publicação/Teste em Dispositivos]])
- [ ] Textos do jogo conferidos: **tudo em inglês**. **Pendência (D-054, P-019): a barra de Tools ainda mostra `Excluir` e `Mover` em português (tradução automática do Roblox); o usuário adiou para o fim. Refazer antes do lançamento**
- [ ] Publicar, observar os primeiros jogadores, corrigir o que aparecer

---

## Histórico do mapa
Tabela de mudanças do mapa: [[14 - Projetos/Base Invaders/05b - Mapa do Projeto - Fase 0 e Histórico]]. Última mudança: 2026-12-11, Move concluída (D-049 a D-051) e Mapa dividido.
