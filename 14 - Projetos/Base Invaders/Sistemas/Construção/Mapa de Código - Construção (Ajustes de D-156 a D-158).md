---
tipo: referência
status: ativo
verificacao: lido diretamente do Studio em 2026-12-11 (lista de scripts, pastas, tags e remotos conferida por código)
criado: 2026-12-14
atualizado: 2026-12-30
resumo: Parte de Mapa de Código - Construção: Mudanças desta sessão (D-156 a D-158)
tags: [roblox, arquitetura, mapa-de-código, consulta, base-invaders]
---
# Mapa de Código - Construção (Ajustes de D-156 a D-158)

Parte de [[14 - Projetos/Base Invaders/Sistemas/Construção/Mapa de Código - Construção]] (separada em 2026-12-14 para a nota principal não passar de 16 KB).

## Mudanças desta sessão (D-156 a D-158)

- `BuildMove` reescrito (D-158): `STEP` (45 graus), `turn`, `turnedBox` (substitui `rotatedBox`), `cleanRotation` (tira a deriva e diz se está reto), `aabbSize`, `shapeOf` (centro, AABB, giro, tamanho local), `setShape` (grava `BoxCenter`, `BoxSize`, `BoxRot`, `BoxLocal`); `placement` aceita giro e tamanho local e tem `free = true`.
- `BuildGrid.validate`: pula `isAligned` quando `placement.free`; sobreposição com `placement.boxSize` (caixa girada).
- `BuildStretch` (D-156, D-158): sem checagem de apoio; `compute(cf, size, ...)` e `validate(part, cf, size, ...)` trabalham no eixo do próprio bloco; **D-183:** `BuildConfig.StretchIgnoresPlayers = true` (padrão) faz o Stretch ignorar jogador no caminho (`false` volta a recusar com "A player is in the way").
- `BuildServer`: rotate, move e stretch usam `BuildMove.shapeOf`/`setShape`; bloco simples inclinado vira peça girada.
- `BaseSerializer`: campos `r` e `l` no registro; `m` arredondado; `makeItem` reconstrói a inclinação. `BuildHistory.keyOf` inclui `r` e `l`.
- `BuildGrid.checkFree` e `placement.free` (D-159: Mover, Girar e Esticar sobrepõem, enterram e passam até 3 studs da borda; `Config.OverhangTolerance`); `BuildMove.turnedBox` mantém o centro. `MoveClient`: anel em passos de 45 graus com `simRot`/`simLocal`; `pivot`/`pivotSize` fixos durante o arrasto (ângulo e anéis não andam com a caixa). `StretchClient`: alças e arrasto no eixo do bloco (`serverBox`, `handleLocal`).
- `BuildState` (D-157): `lastModeOf` lembra o modo da ferramenta Move.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]]

## Mudanças desta sessão (D-154, D-155)

- `BuildGuiController` (D-154): `focusAlert` equipa Build, abre a aba do item e o seleciona; o quadro vermelho `Alert` de cada bloco pisca em `paintAlertBlink` (RenderStepped) e `clearAlertIfPlaced` (a cada 0,4 s) para quando o item existe na base.
- `MoveClient` e `StretchClient` (D-155): o `onAction` trata o estado Change do toque à parte (antes, o primeiro movimento do dedo encerrava o arrasto no celular); setas, anéis e alças ficam 50% transparentes quando uma está segurada.
