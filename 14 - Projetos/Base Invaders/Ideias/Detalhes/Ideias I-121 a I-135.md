---
tipo: ideias-detalhes
status: ativo
verificacao: n/a
criado: 2026-12-27
atualizado: 2027-01-01
resumo: Texto completo das ideias I-121 a I-135 do Base Invaders (tabela de campos de cada uma)
tags: [roblox, ideias, base-invaders]
---
# Ideias I-121 a I-135 · detalhes · Base Invaders

Resumo de todas as ideias (ID, título, status): [[14 - Projetos/Base Invaders/Ideias/Ideias]]. **Nunca apague uma ideia**; mude o status na tabela-resumo **e** aqui.

### I-121 · Fio de armadilha esticado entre dois pontos
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-27 |
| Concluída | |
| Relacionada a | I-061 |

**Descrição:** Usuário disse: um fio que o jogador estende e prende em 2 pontas; cada ponta pode ir numa parede, num chão ou num teto. Quando um jogador passa por cima, ele ativa, como o fio de armadilha do Minecraft (duas peças nas paredes ligadas por fio de aranha). A ativação faz parte de um futuro sistema de "redstone" do jogo, que também terá botões, alavancas etc.; este mecanismo é um deles.

**Notas:** 2026-12-27: Não dito: o que ele aciona, alcance máximo, preço e limite, se quem é do time ativa, se aparece para o atacante, se dá para destruir.

### I-122 · Tutorial obrigatório com bot
| Campo | Valor |
|---|---|
| Status | 🟡 pronto no Studio, falta publicar e o teste do usuário (D-288, D-289) |
| Origem | usuário |
| Registrada | 2026-12-27 |
| Concluída | |
| Relacionada a | I-110, D-237, D-236, D-223 |

**Descrição:** **Usuário disse (2026-12-27):** o jogo não é nada intuitivo, então na primeira vez o jogador faz um tutorial **obrigatório**: sem concluir, não joga normalmente. Ele entra no lobby, que pede para entrar no BUILD BASE. Lá a base já está com as paredes erguidas e uma entrada de porta; ele constrói, coloca o diamante e o spawn principal (o amarelo), com explicação do que é cada um. Ensinar também: a validação da base, que no teste não se pode tomar dano, e que o corpo fica maior para não passar em frestas de 1 stud. Só o básico: nada de estação de vigia, medkit, dispenser ou arame farpado. **Tela:** escurece e um círculo claro mostra onde clicar, com animações suaves. **Para terminar, vencer um bot** "muito esperto": segue os passos verdes até o diamante; quando toma dano, recua e olha para onde veio o tiro; mesma velocidade de um jogador na partida; 25% menos vida e 25% menos dano.

**Notas:** 2026-12-27: O usuário pediu só o mapa de passos em texto, para dizer o que tirar, mudar ou acrescentar. Nada foi programado. O mapa proposto está logo abaixo desta ideia.

#### Mapa de passos da I-122 (proposta de 2026-12-27, esperando o usuário)

Luz = tela escura com o círculo claro no alvo; Livre = tela normal, com frase no topo e marca no chão (em primeira pessoa o mouse fica preso, então nada pede clique). ⭐ = ideia minha, o usuário não pediu. No celular mudam só as palavras (TAP, HOLD, CONFIRM).

| Passo | Tela | O que acontece | Frase na tela |
|---|---|---|---|
| 1 | Luz | Lobby: apresentação de 3 s | `BUILD A BASE. PROTECT YOUR DIAMOND. STEAL FROM OTHERS.` |
| 2 | Luz | Lobby: luz no BUILD BASE; o resto travado | `PRESS BUILD BASE.` |
| 3 | Livre | A câmera passeia pela base pronta: paredes, entrada sem porta e o spawn lá fora | `THIS IS YOUR BASE. ATTACKERS ENTER HERE.` |
| 4 | Luz | BUILD | `PRESS BUILD.` |
| 5 ⭐ | Luz | Buraco em uma parede: madeira, 2 blocos | `CLOSE THE HOLE IN THE WALL.` |
| 6 ⭐ | Luz | Aparece um bloco solto na entrada: DELETE | `THIS BLOCK IS IN THE WAY. DELETE IT.` |
| 7 | Luz | UTILITIES, diamante, no fundo da base | `ATTACKERS WANT YOUR DIAMOND. IF THEY CARRY IT TO THE SPAWN OUTSIDE, YOU LOSE.` |
| 8 | Luz | Spawn amarelo | `MAIN SPAWN: YOU START HERE WHEN YOU DEFEND.` |
| 9 ⭐ | Luz | HOSTILE, mina no corredor (serve para a lição do passo 13) | `MINES EXPLODE UNDER ATTACKERS.` |
| 10 ⭐ | Luz | Guardar a ferramenta (o MENU só aparece sem ela), MENU, SAVES, NEW SAVE | `SAVE YOUR BASE. IT DOES NOT SAVE BY ITSELF.` |
| 11 | Luz | START MATCH, START TEST | `NOW INVADE YOUR OWN BASE, TO PROVE IT IS POSSIBLE.` |
| 12 | Livre | O personagem cresce ao lado de uma fresta de 1 stud com um X (em primeira pessoa ele não perceberia) | `IN THE TEST YOU ARE BIGGER AND CANNOT JUMP. SMALL GAPS DO NOT COUNT.` |
| 13 | Livre | Entra e desvia da mina; dano volta ao começo | `ANY DAMAGE SENDS YOU BACK, EVEN FROM YOUR OWN TRAPS. GO AROUND THE MINE.` |
| 14 | Livre | Segura 3 s no diamante | `HOLD E TO TAKE THE DIAMOND.` |
| 15 | Livre | Leva ao spawn de fora | `BRING IT TO THE SPAWN OUTSIDE.` Depois: `BASE VALIDATED! IF YOU CHANGE IT, TEST AGAIN.` |
| 16 | Luz | START MATCH; a busca acha o bot em 3 s | `NOW DEFEND IT. FIND AN ATTACKER.` |
| 17 ⭐ | Livre | A partida abre com o bot parado e 2 alvos: pistola (já na mão) e rifle (tecla 2) | `AIM AT THE TARGET. THE GUN SHOOTS BY ITSELF.` Depois: `PRESS 2 FOR THE RIFLE.` |
| 18 | Livre | Os passos verdes acendem e o bot é solto | `THE GREEN STEPS ARE THE PATH YOU WALKED. THE BOT FOLLOWS THEM.` |
| 19 | Livre | A luta | `TAKE THE BOT DOWN, OR KEEP THE DIAMOND SAFE UNTIL TIME RUNS OUT.` |
| 20 | Livre | Vitória e moedas | `VICTORY!` |
| 21 | Luz | Tudo liberado: continuar na base ou voltar ao lobby | `TO ATTACK, DO WHAT YOU DID IN THE TEST, IN ANOTHER PLAYER'S BASE.` |

**O bot:** 75 de vida, 13,5 por tiro de pistola (18 menos 25%), 11,2 de velocidade, sem pulo; nasce no spawn dos atacantes; só vê o que um jogador veria e erra alguns tiros; ferido, recua até a última esquina, vira para o tiro, espera uns 2 s e volta mirando ali; segura o diamante 3 s e foge pelos passos da volta.

**Escolhas minhas, a confirmar:** dano do jogador no bot cheio (pela D-223, em 1 contra 1 seriam 30%: 14 tiros de pistola contra 8 do bot; cheio são 5); perder = morrer ou o diamante chegar lá fora, e só a luta recomeça; depois de 2 derrotas o bot enfraquece; relógio do teste (1:30) recomeça se acabar; na partida (3:20) o relógio só começa quando o bot é solto (passo 18) e o tempo acabado conta como vitória, como no jogo; a base do tutorial fica como o primeiro save do jogador (ocupa uma vaga de save); cada peça só entra no lugar iluminado; saiu no meio, volta ao começo da fase; pula quem já tinha base salva antes de o tutorial existir (nunca "quem tem save", porque o passo 10 salva); 200 moedas em vez de 120 (item mais barato da loja = 200); quem não terminou não entra em party.

**Fora de propósito:** portas (no teste não abrem, D-237), STRETCH, EDIT, torreta, lâmpada, loja, dia/noite e os itens que o usuário excluiu.

**Para a hora de programar (lido no Studio em 2026-12-27):** não existe bot, NPC nem tutorial no código. Mina e torreta só enxergam jogadores de verdade (`MineServer.onTouched`, laço de `TurretServer`), e `MatchQueueServer.checkEnd` só conta jogadores: o bot precisa entrar nos três. `CombatServer.damageScale` já devolve dano cheio para quem não é jogador. As pegadas só são publicadas na partida (`FootprintPhase`). `BuildState.setHighlight` já faz um item piscar no painel. Caminho medido: 129 studs do spawn fundo até o spawn geral e mais 25 até a base, cerca de 14 s a 11,2. O tutorial passa por dois lugares (lobby e ilhas): marca de "concluído" lida nos dois, teste de verdade só com os dois publicados. O mesmo bot serve para a I-110. Lembrar o usuário dos sons e da `UIAspectRatioConstraint` (D-273).

### I-123 · Skins para os personagens
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-30 |
| Concluída | |
| Relacionada a | I-039, I-044 |

**Descrição:** Criar skins para os personagens.

**Notas:** 2026-12-30: Não dito: quais, para quem e como se ganha.

### I-124 · Recompensas de ranqueada
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-30 |
| Concluída | |
| Relacionada a |  |

**Descrição:** Recompensas de ranqueada, tipo blocos de decoração, por exemplo, um troféu.

**Notas:** 2026-12-30: Não dito: quais blocos e em que posição se ganha.

### I-125 · Upgrades nas armas
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-31 |
| Concluída | |
| Relacionada a | I-090 |

**Descrição:** Ideia do usuário (2026-12-31): melhorar partes das armas, como o pente, a mira e a cadência de tiros. Cada melhoria tem um custo no jeito de jogar: por exemplo, com um pente maior o jogador fica mais lerdo.

**Notas:** 2026-12-31: Não dito: como se ganha ou compra cada upgrade, quais peças existem, quantas por arma e os números. Perguntar só na hora de implementar.

### I-126 · Item decorativo para quem gasta Robux
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-31 |
| Concluída | |
| Relacionada a |  |

**Descrição:** Se o jogador gastar qualquer quantia de Robux no jogo, ganha um item decorativo para colocar na base e mostrar que gastou Robux no jogo.

**Notas:** 2026-12-31: Não dito: qual é o item, se cresce com o valor gasto, se quem já gastou ganha também, limite por base

### I-127 · Leaderboard de moedas e de vitórias
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2027-01-01 |
| Concluída | |
| Relacionada a | I-124 |

**Descrição:** **Usuário disse:** um leaderboard (placar de classificação) de quantidade de moedas e um de quantidade de vitórias.

**Notas:** 2027-01-01: Não dito: onde fica (lobby, base ou os dois), se moedas conta o saldo atual ou o total já ganho, se vitórias conta atacante e defensor juntos, quantos jogadores aparecem, se zera por período e se dá prêmio. Já existe o ranking de doações, que pode servir de modelo: Sistema - Doações em Robux (Ranking e Pódio).

### I-128 · Aba no Match Setup: contra bots, jogadores reais ou só amigos
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2027-01-01 |
| Concluída | |
| Relacionada a |  |

**Descrição:** No Match Setup vai ter uma aba em que o jogador escolhe se quer jogar contra bot, contra jogador real ou só com amigos; depois ele inicia o matchmaking conforme a escolha. O bot aparece com o apelido (nome de exibição, não o @) do maior doador global seguido de [Bot] e com a skin dele.

**Notas:** 2027-01-01: Não dito: como é cada modo, quantos bots, recompensa contra bot. Só ideia por enquanto (usuário, 2027-01-01).
