---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2027-01-01
atualizado: 2027-01-01
resumo: Wiki dos bots: cenários de entrada e porcentagens, limite de 30 s, aviso, caça, desvio de armadilhas e torretas (D-388).
tags: [roblox, sistema, base-invaders]
---
# Sistema - Comportamentos dos Bots

## Cenários de entrada (sorteado por partida, nunca repete o anterior)
| Cenário | Chance | Como entram |
|---|---|---|
| Rush | 22% | todos juntos |
| Scout | 18% | um vai na frente, os outros depois |
| Pairs | 16% | em duplas |
| OneByOne | 15% | um de cada vez |
| Ambush | 12% | esperam do lado de fora e entram juntos |
| Straggler | 10% | um fica bem para trás |
| Chaos | 7% | cada um num tempo aleatório |

Com 1 bot só valem Rush, Ambush e Chaos. Números em `BotConfig.Scenarios`; os planos em `MatchBots.PLANS`.

## Limite de 30 segundos fora da base
Nenhum bot fica mais de `MaxOutside` (30 s) fora da plataforma. Perto do limite ele recebe a ordem de entrar: segue as pegadas, atira andando e não para para brigar. Dentro, volta ao normal; o relógio só zera depois de 4 s dentro (`InsideSeconds`). Quem foge com o diamante não conta.

## Ferido e aviso
- Levou tiro: vira para onde foi acertado (com erro de até `ChaseError`) e vai atrás olhando por mais 6 s depois de virar.
- Médio e Difícil: o bot que **vê** o ferido assim também olha e vai para lá (`Alerts`). No Fácil não.

## Arame farpado e minas
- Os caminhos contornam arame e mina (zonas de custo); cada passo é conferido de novo (`Bot:guard`).
- Só passa ao lado de uma mina onde quem validou a base andou no chão (pegadas gravadas, mesma altura). Onde o validador pulou, o bot não pula: contorna; sem outro caminho, fica parado ali.
- Os bots colidem entre si (D-389).

## Torreta (só Difícil)
Ouviu o TEC da mira (`HearsTurret`, 110 studs): procura a torreta e atira. Sem linha de visão, anda até o som olhando para os lados e abre portas. Destruída, volta ao normal. Desiste em 20 s e ignora aquela por 30 s.

## Dificuldades
| Nível | Vida | Dano | Aviso | Torreta |
|---|---|---|---|---|
| Fácil | 75 | 80% | não | não |
| Médio | 100 | 100% | sim | não |
| Difícil | 125 | 150% | sim | sim |

## Testado no Studio (2027-01-01)
- Com o ajuste final: Chaos 16 a 21 s; Scout (Difícil) 18 a 23 s; Rush com colisão 15 a 17 s; Straggler 14, 15, 15 e 23 s.
- Antes do último ajuste de tempo: OneByOne 14, 18, 22 e 26 s; Pairs 16 a 27 s; Ambush juntos aos 24 s.
- Colisão ligada (D-389): ninguém parado mais de 3 s, diamante pego aos 47 s.
- Aviso no Médio e no Difícil; no Fácil ninguém é avisado. Caça: olhou para o ponto (erro de 10 a 20 graus) e andou até ele.
- Limite de 30 s no Difícil, jogador fora e tiros a cada 3 s por 90 s: maior tempo fora 26,6 s, todos entraram.
- Dano no Difícil: 27 por tiro (18 da pistola x 1,5).
- Nenhum toque em arame nem mina explodida nas rodadas.
- Torretas à vista: ouvidas por todos e destruídas.

## Não testado
- Corredor estreito com mina que o validador pulou; torreta atrás de porta e a desistência aos 20 s; bot que sai sozinho várias vezes numa partida longa; partida no lugar publicado.
- O texto das dificuldades no Match Setup não cita o aviso entre bots nem a caça à torreta.

Relacionados: [[Sistema - Partidas contra Bots e Amigos]]
