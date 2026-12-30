---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-27
atualizado: 2026-12-27
resumo: Bot que ataca a base como um jogador (tutorial, I-122; serve de base para a I-110): sentidos, estados, luta, números, a regra das duas surpresas e os testes
tags: [roblox, sistema, base-invaders]
---
# Sistema - Bot Atacante (Noob)

Pedido em I-122 e D-288. Hoje só luta no tutorial ([[Sistema - Tutorial Obrigatório]]); foi feito separado para servir também à ideia dos bots na partida (I-110).

## O que o usuário pediu
- O visual é o `Noob` do Workspace. Tem que parecer um jogador: segurar a arma, andar, ter animações e sons.
- "Cérebro bem desenvolvido": segue os passos verdes até o diamante; ferido, recua e olha para onde veio o tiro.
- Mesma velocidade de um jogador na partida; 25% menos vida e 25% menos dano.
- Depois de levar dano, demora **2 segundos** para virar e atirar.
- O jogador precisa surpreendê-lo **pelo menos 2 vezes** para matar.

## Números (`Combat/BotConfig`)
| O quê | Valor |
|---|---|
| Vida | 75 |
| Dano do tiro | 75% do de um jogador |
| Velocidade | 11,2 (na procura, 75% disso) |
| Reação ao dano | 1,8 s a partir do primeiro tiro (D-292) |
| Surpresas para morrer | 2 (antes disso a vida não passa de 25 para baixo) |
| Visão | 50° para cada lado, 95 studs; depois da primeira surpresa, 56° |
| Ouvido | passos a 7 studs ou menos, atrás dele |
| Pegar o diamante | de até 6,5 studs, segura 3 s |

## O que ele sabe
Só o que um jogador saberia: precisa de linha de visão livre dentro do campo de visão, ou de um tiro que o acertou, ou de passos muito perto. Não enxerga através da parede.

## Estados
| Estado | O que faz |
|---|---|
| Wait | Parado no spawn, ainda não solto |
| Mission | Segue as pegadas de ida, segura o diamante e volta pelas pegadas de volta; olha para os lados enquanto anda; desvia de mina que vê |
| Hurt | Levou tiro de surpresa: estremece, se afasta, vira; recua e, 1,8 s depois do primeiro tiro, atira |
| Fight | Vê o jogador: anda de lado, atira em rajadas, recarrega atrás de cobertura |
| Hunt | Perdeu o jogador de vista: espera, vai devagar até onde o viu, olha em volta, volta à missão |

Depois de duas derrotas do jogador, ele erra mais, para por mais tempo e demora mais para notar (até 3 níveis).

## Aparência e som
É um modelo com `Humanoid` e a tag `BotCharacter`. `BodyPoser`, `CombatClient` e `SoundClient` o tratam como um jogador em combate: arma nas duas mãos, pernas andando, passos, tiros, recarga, gemidos e som de morte. A mina explode com ele. **A torreta e o arame farpado ainda não o reconhecem:** a base do tutorial não tem nenhum dos dois, mas a I-110 vai precisar.

## Defeito achado e corrigido (2026-12-27)
O jogador pode pegar o diamante de até 10 studs, mas o bot só pegava de perto. Quando as pegadas acabavam longe, ele ficava **parado até o tempo acabar**. Agora, no fim das pegadas, ele anda reto até o diamante e, se não conseguir chegar, pega dali, como o jogador fez. Nunca pega através de parede.

## Testes no Studio (2026-12-27)
- Um "jogador obediente" automático, que faz só o que a tela manda, com reação e erro de mira de uma pessoa: 9 lutas, 9 vitórias, sempre com 2 surpresas; as 3 últimas, já com o cérebro final, levaram de 41 a 43 s. Primeiro tiro do bot entre **2,00 e 2,02 s** depois do dano.
- Pega o diamante a 8,5 studs, foge e vence: derrota certa; a luta recomeça sozinha.
- Pisa na mina: perde 49 de vida e continua a missão.
- Arma nas mãos e andar conferidos por foto.

**Não testado:** sons ouvidos por uma pessoa; bases feitas por jogadores (só a base do tutorial); mais de um defensor.

## Reação ao tiro (D-292)

Vale no lugar do tempo de 2 s: ao levar tiro de surpresa, o bot estremece, **recua** virando a câmera aos poucos até o jogador e atira 1,8 s depois do primeiro tiro (`ReactSeconds`). Áreas proibidas (`keepOut`): a escada e o piso alto do cenário; ele fica no chão. A mira instantânea do jogador está em `CombatConfig.walkSpeed` (cliente e `WalkSpeedServer` usam a mesma conta).

Relacionados: [[Sistema - Tutorial Obrigatório]] · [[Mapa de Código - Tutorial]] · [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
