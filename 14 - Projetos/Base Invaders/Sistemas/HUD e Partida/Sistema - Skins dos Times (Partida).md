---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-30
atualizado: 2026-12-30
resumo: Na partida todo atacante é o personagem vermelho e todo defensor o azul (D-315)
tags: [roblox, sistema, base-invaders]
---
# Sistema - Skins dos Times (Partida)

## Como funciona (D-315, 2026-12-30)
- Moldes: `ServerStorage/MatchSkins/Attacker` e `Defender`, cópias dos personagens do usuário na Vitrine (`Workspace/Atacante` e `Workspace/Defensor`, que ficam lá). Para mudar uma skin, edite o molde.
- `ServerScriptService/MatchSkins`: `dress(personagem, lado)` troca só o visual (acessórios, roupas, malhas, cores, rosto); corpo, armas e scripts ficam. `worn(personagem)` diz o lado; o atributo `TeamSkin` do personagem guarda isso.
- Quem decide a hora é o `MatchQueueServer`: atacante ao chegar e em todo corpo novo; defensor quando a partida começa. Corpo novo depois da partida = visual do próprio jogador. No teste da base e no tutorial nada muda.
- O avatar carrega aos poucos: o que chegar depois também é tirado.
- `CombatClient` refaz braços e peito da primeira pessoa quando `TeamSkin` muda.

## Armadilha
O Roblox, ao terminar de carregar o avatar, **escreve as cores dele no `BodyColors` que já existe**, sem criar um novo. Vigiar só a chegada de objetos não basta: o módulo vigia também a cor das peças.

## Testado (Studio, 1 jogador, saves só na memória)
Defensor com chapéu, camisa e cor de teste vira azul no começo; volta ao visual próprio depois da partida; atacante vermelho ao chegar, depois de renascer e na partida; braços amarelos na primeira pessoa.

## Não testado
Jogadores de verdade com avatar cheio de acessórios; revanche com atacantes.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas - Planejado]]
