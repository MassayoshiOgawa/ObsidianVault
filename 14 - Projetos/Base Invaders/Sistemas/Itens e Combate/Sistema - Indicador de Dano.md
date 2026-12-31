---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-30
atualizado: 2026-12-30
resumo: Meia-lua vermelha com ponta em volta da mira, uma por fonte de dano (D-316)
tags: [roblox, sistema, base-invaders]
---
# Sistema - Indicador de Dano

## Como funciona (D-316, 2026-12-30)
- Servidor: `DamageFrom.tell(personagem, fonte, lugar)` manda ao jogador atingido um número da fonte e o lugar do golpe pelo remoto `ReplicatedStorage/DamageFrom`. Nunca manda onde o inimigo está depois.
- Quem chama: `CombatServer` (tiro de jogador), `BotBrain`, `TurretServer`, `MineBlast`, `DispenserServer`, `WireServer`. Queda não chama. Arma ou armadilha nova com direção: chamar `DamageFrom.tell` logo depois do `TakeDamage`.
- Cliente: `DamageFromClient` copia o molde `StarterGui/DamageGui/Arrow` (45 pedaços do arco e 12 da ponta, tudo em Scale), segue o centro da mira (ou o meio da tela sem mira) e gira com a câmera.
- Tamanho fixo: raio = 1,6 x o círculo **grande** da mira (o de mirar). Ajustes no topo do script: `AROUND`, `STAY`, `FADE`, `POP`.

## Testado (Studio)
Torreta, dispenser, mina e arame de verdade: a seta bate com a conta pela câmera (diferença de até 1 grau, e a do dispenser difere só durante a virada do personagem); três fontes ao mesmo tempo; mesmo tamanho com e sem mirar; queda sem seta; some em 2 s; celular simulado (A16).

## Não testado
Tiro de outro jogador e tiro de bot (mesma chamada, conferida no código); espectador não vê as setas de quem ele assiste.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas - Planejado]]
