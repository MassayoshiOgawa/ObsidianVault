---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2027-01-01
atualizado: 2027-01-01
resumo: Os três modos do MATCH SETUP: jogadores reais, bots e só amigos com código (D-377, D-378)
tags: [roblox, sistema, base-invaders]
---
# Sistema - Partidas contra Bots e Amigos

## O que o usuário pediu
- MATCH SETUP com três modos: jogadores reais (padrão, nunca junta amigos), bots e só amigos (D-377, D-378).
- Dificuldades dos bots (palavras dele): fácil com 75 de vida, 20% menos dano e 15% mais lento para virar a mira; médio com 100 de vida e dano cheio; difícil com 110 de vida, 25% mais dano, metade do tempo para virar a mira e metade do recuo.
- Uma descrição curta embaixo de cada dificuldade, para o jogador saber a diferença.
- A base precisa estar validada; amigos e bots não dão moedas; código novo a cada visita.

## Como funciona
- **Janela:** `StarterGui/MatchCenterGui/SetupWindow/Body`, linhas `Mode`, `BotCount`, `Level`, `LevelAbout`, `Code` e `CodeHint`. Textos em `MatchConfig.Texts`.
- **Textos das dificuldades:** EASY `75 HEALTH. 20% LESS DAMAGE. AIMS 15% SLOWER.`; MEDIUM `100 HEALTH. FULL DAMAGE. NORMAL AIM.`; HARD `125 HEALTH. 50% MORE DAMAGE. AIMS TWICE AS FAST AND RETREATS HALF AS FAR.`; em todas, `THIS KIND OF MATCH PAYS NO COINS.`
- **Escolhas guardadas** nos atributos do jogador `MatchMode`, `MatchBots`, `MatchBotLevel` (`MatchSetupServer` confere tudo).
- **Bots:** `MatchQueueServer` começa a partida sem fila; `MatchBots` cria a equipe e solta um por vez; `BotBrain` decide; `BotBodies` e `BotWay` cuidam do corpo e do caminho. Os números ficam em `BotConfig.Levels`. O caminho são as pegadas da validação da base.
- **O que os bots fazem:** abrem porta destrancada, atiram na trancada e no bloco quebrável, atacam a torreta, sobem treliça, pegam o diamante, escoltam quem carrega e pegam de onde caiu se ele morrer.
- **Só amigos:** `FriendCode` de 6 letras por visita, gravado na fila por `QueueStore.setFriendCode`. No lobby, ATTACK > FRIENDS procura só a base daquele código. Quem tem código não aparece na busca pública nem no contador.
- **Amigos nunca caem juntos na fila pública:** `AttackServer.friendly()` confere cada membro da party; se a consulta do Roblox falhar, a base é pulada.

## O que eu escolhi
- Bots usam pistola e não somam os 20% a menos dos atacantes (D-381). Padrão: 2 bots, médio.
- O Roblox não deixa um jogo copiar sozinho: clicar no código seleciona o texto (Ctrl+C no PC, COPY no celular).

## Testado no Studio (2027-01-01)
- 2, 3 e 4 bots nas três dificuldades (vida 75, 100 e 110), revanche e zero moedas.
- Cópia em memória da base principal do usuário (130 itens, pegadas reais): 4 bots no difícil foram e voltaram com o diamante em 76 s, sem travar.
- Janela no PC e no celular emulado (Galaxy A16), nos três modos. Tutorial com a janela nova: o destaque aponta certo e o bot luta.
- Busca por código certo, errado, de amigo e de estranho, com bases falsas na fila.

## Não testado
- Alçapão e noite com bots; busca de verdade entre o lobby e a base publicados; duas pessoas.
- Sem pegadas o caminho calculado pode parar do lado de fora numa base fechada. Por isso o `BaseTestServer` só aceita validação que tenha pegadas gravadas: uma validação antiga, de antes da D-237, pede um teste novo (eu escolhi).

## Medido no Studio (2027-01-01)

- Dano por tiro do bot: fácil 14,4, difícil 22,5 (a pistola causa 18). Vida 75 e 110.
- Giro da mira, tempo de reação e recuo: conferidos só no código (`BotConfig.Levels`), não cronometrados.
- Treliça: subida testada antes do último ajuste da mira; não repetida depois dele.

## Foto no Player Showcase (D-385)

`DonationServer` grava `DonorId` no modelo do doador, `VersusServer.look` manda `Photo` e `VersusScreen` mostra a foto da conta. Sem `DonorId`, o rosto 3D do modelo. Vale também para o bot do tutorial, que usa a mesma função (não visto nessa tela).

## Telas e extras (D-388)

- Comportamento dos bots: [[Sistema - Comportamentos dos Bots]].
- Mouse solto sozinho com o Match Setup ou o menu abertos (`MouseUnlockClient`).
- Trocar de modo anima a janela em 0,24 s (`ReplicatedStorage/UI/UiMorph`). Em SÓ AMIGOS o rótulo SEU CÓDIGO é 2x maior, ao lado do código em Roboto Mono Bold.
- Ajustes (só o criador): bloco `BlockShowcase` toca o Player Showcase de 1 a 4 defensores e atacantes (`ShowcasePreviewClient`). Posições dos nomes: `VersusConfig.Cards`.
- A Vitrine ficou vazia: sem botões de play, placas de nomes, sons e pedestais de armas (`WeaponTrialServer` não roda sem `VitrineArmas`).
- Testado: janela no PC e no celular simulado, transição, mouse, showcase 4x4. Não testado: toque num celular real, controles do showcase em outras combinações.

Relacionados: [[Sistema - Matchmaking (Pareamento)]] · [[Sistema - Bot Atacante (Noob)]] · [[Sistema - Lobby (Tela Inicial)]]
