---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-24
atualizado: 2026-12-31
resumo: Nuvens brancas transparentes no estilo Minecraft passando 150 studs acima da base
tags: [roblox, sistema, base-invaders]
---
# Sistema - Nuvens

## O que o usuário pediu (2026-12-24, D-253)
Nuvens do tipo Minecraft: grandes quadrados brancos transparentes voando no céu, 150 studs acima da base.

## Como é
- `SkyClouds` (cliente) desenha em cada aparelho; números em `Build/CloudConfig`: altura, quantidade, velocidade, transparência.
- Sem colisão, sem sombra, não bloqueiam tiro nem construção. Cerca de 130 blocos; somem suavemente nas bordas. Movem 15 vezes por segundo, para pesar menos. Desde a D-343 estão soldadas a uma peça invisível (`Carrier`) e só ela anda; a nuvem que dá a volta muda a própria solda. A `Carrier` segue sempre em frente, sem recomeçar: ver [[Otimização - Rodada D-343 (2026-12-31)]].

## Testado
No Play (1 jogador, PC): 132 nuvens em y = 152. Não testado: celular e efeito no fps.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
