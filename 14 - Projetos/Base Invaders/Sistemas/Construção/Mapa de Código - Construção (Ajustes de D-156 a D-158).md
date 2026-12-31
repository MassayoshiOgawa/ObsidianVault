---
tipo: referência
status: ativo
verificacao: lido diretamente do Studio em 2026-12-11 (lista de scripts, pastas, tags e remotos conferida por código)
criado: 2026-12-14
atualizado: 2026-12-31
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

## Famílias de blocos, sem Shapes e sem lajes (D-147)
- `BuildConfig`: a categoria `Shapes` não tem mais aba nem ferramenta; rampas e escadas (`WoodRamp`, `WoodStairs`, e as de pedra e vidro) têm `Category = "Shapes"` e `Family = "<bloco>"`. As 3 lajes e o campo de uso `HalfSnap` saíram dos itens; os moldes `*Slab` e a ferramenta `Shape` foram apagados.
- `BuildState`: `familyId`, `getFamily`, `setFamily` e `familyMembers(headId)`; trocar de aba ou de ferramenta fecha a família. Evento novo `"family"`.
- `BuildGuiController`: `TOOL_ORDER` com 4 ferramentas; clicar num bloco que tem variantes abre a família (bloco, rampa, escada) e a linha de abas vira o botão RETURN; o bloco acende na lista se uma variante dele estiver escolhida; botão X (`TitleBar/Close`) no lugar das listras chama `Humanoid:UnequipTools()`.
- Esticar continua só para a categoria `Blocks` (`StretchCategory`), então rampas e escadas não esticam. Lajes de saves antigos são puladas pelo `BaseSerializer` ("unknown item") e contadas como não carregadas.

## Mudanças de 2026-12-30 (D-295, D-297)

- `BuildGrid`: `isOnBase` e `isUnderHeightLimit` recebem uma folga opcional em X e Z; o `validate` passa `Config.OverhangTolerance` (3), menos para diamante e spawns. `countOnBase` conta também o que está para fora. `BuildServer` e `BuildClient` usam a mesma folga ao achar a base.
- `StretchClient`: `drags` (até 2, um por dedo) no lugar de um só; `live` é a caixa atual, e cada dedo soma o próprio avanço (`applied`) nela; `freezeCamera` e `releaseCamera` param a câmera e o zoom enquanto há bolinha segurada por toque; `others` guarda dedos que não começaram numa bolinha.
- Testado: colocar 1 e 3 studs fora (aceito) e 4 (recusado); dois arrastos ao mesmo tempo por gancho temporário (já removido), servidor igual à tela; um dedo com toque simulado; mouse e Ctrl no PC. Não testado: dois dedos num celular de verdade.
- `StretchClient`: um dedo por eixo (a bolinha oposta do mesmo eixo é recusada). O fim do toque chega duas vezes; `others` marca o dedo já solto para não encerrar o outro. Testado pelos dois caminhos.
