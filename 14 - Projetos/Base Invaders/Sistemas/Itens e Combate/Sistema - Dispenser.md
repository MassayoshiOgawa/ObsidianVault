---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-18
atualizado: 2027-01-01
resumo: Item hostil da loja: bloco 2x2x2 escondido que atira 10% da vida em quem ficar 1 s na sua linha (D-232)
tags: [roblox, sistema, base-invaders]
---
# Sistema - Dispenser

## O que o usuário pediu (2026-12-18)
- Item hostil da loja: bloco 2x2x2 com cara de dispenser do Minecraft (círculo na frente). Design inventado por mim; pode ser um pouco maior que 2x2x2.
- Na parede aponta para esquerda, frente, trás ou direita; no teto aponta para baixo.
- Se um jogador ficar na linha do bloco (peça vermelha que ele fez na Vitrine: 30 de comprimento, 0,9 de largura, saindo do buraco; depois triplicado para 90, D-233) por pelo menos 1 segundo, sem nada sólido na frente, leva um tiro de 10% da vida total.
- Um tiro a cada 5 segundos. 600 moedas na loja. Limite de 2 por base (e 2 comprados no máximo).
- Pediu 5 milhões de moedas na conta dele e 10 modelos de design na Vitrine.
- Partes do modelo dele (Workspace/Dispenser, intocado): `dispenser`, `bloco`, `buraco`.

## Como funciona (eu fiz)
- Modelo: `ReplicatedStorage/Build/Templates/Dispenser` (estilo 2, Stone Brick, de `_DispenserLib`, desde D-233; o industrial está em `ServerStorage/OldTemplates_Backup`). Corpo `bloco` (PrimaryPart), buraco `buraco`, luz `Lens`. Frente = lado +Z; como todo item Oriented, a frente olha para o jogador ao colocar (R gira).
- Item em `BuildConfig`: `Dispenser`, categoria Hostile, Grid 1, Oriented, Footprint 2x2x2, `CeilingDown = true`. Limite da base 2 (Pequena, Média, Grande).
- Teto: `BuildGrid.hangsFromCeiling` (algo sólido encostando em cima e nada embaixo = vira para baixo). Entra em `compute` e `fromCenter`, então o fantasma, o servidor e mover/girar concordam.
- Loja: `ShopConfig` (id `Dispenser`, 600, máximo 2). Só aparece no catálogo depois de comprado.
- Tiro: `DispenserServer`. A cada 0,1 s olha a linha (caixa de 0,9 x 0,9 x 90 saindo do buraco), vê os atacantes vivos dentro dela e confere visão livre até o tronco ou a cabeça (só bloqueia o que é sólido). Quem fica 1 s é alvo; recarga de 5 s por dispenser; o tiro vai até o alvo e só machuca se de fato o alcança (10% da vida máxima). Luz do buraco pisca enquanto trava. Nunca machuca defensores nem o dono (`MineBlast.isDefender`) e não atira na construção (`TrapsLive`).
- Números em `ReplicatedStorage/Build/DispenserConfig`.
- Dono do lugar: `EconomyService` (principal e lobby) garante pelo menos 5.000.000 moedas ao entrar para o criador do lugar (e só ele).

## Testes (Play, principal, 2026-12-18)
- Compra: 5.000.000 moedas, comprou 2 (saldo 4.998.800), terceira "Max"; cartão 2/2 na loja, botão MAX OWNED.
- Colocação: na parede olha +Z; no teto olha (0, -1, 0); terceiro recusado (limite da base).
- Tiro: 1º tiro com cerca de 1,2 s, depois a cada cerca de 5,1 s, sempre -10 (de 100).
- Sem dano: parede na frente, 3,5 studs ao lado, entrar e sair antes de 1 s (4 vezes), dono/defensor na linha (8 s). Teto: tiro para baixo ok.
- Não testado: celular, partida real com atacante e defensor de verdade, comprar no Lobby, mover/girar um dispenser já colocado, base salva e carregada com dispenser.

## Não dito (perguntar na hora de mexer)
- Som do tiro e efeito de dano para quem leva; se o tiro deve poder quebrar vidro; se a linha deve aparecer para o atacante.
- Variação de lentidão (I-104): ainda não feita.

## Duas vezes mais rápido (D-347, 2026-12-31)

`DispenserConfig.Cooldown` de 5 para 2,5 s. Medido: 2,55 a 2,60 s entre tiros.

## Destruir o dispenser (D-365, D-366, 2027-01-01)

- **Usuário disse:** o atacante destrói o dispenser com 2 tiros, de até 20 studs além do alcance dele, e acertar tem de ser fácil como na torreta.
- **Como ficou:** `ShotTargets.Config.DispenserShots = 2` e `DispenserExtraRange = 20`, somados a `DispenserConfig.Range` (90): 110 studs. `ShotTargets.pulls(tipo)` diz quem usa a mira fácil (torreta e dispenser); `CombatClient` e `CombatServer` perguntam a ela. Ao quebrar: 10 pedacinhos de pedra e o som `BreakRubble`, que já existia (eu escolhi).
- **Testado (sozinho, partida em memória):** a 112 studs não atira; a 108, 60 e 30 quebra com 2 tiros, mesmo com o ponto fora dele e só o círculo encostando; longe do círculo não atira; defensor não atira; torreta continua caindo com 5. Sem erros no servidor e no cliente.
- **Não testado:** dois jogadores de verdade, celular, dispenser no teto ou dentro de parede, volta do dispenser no teste da base.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
