---
tipo: sistema
status: implementado
verificacao: parcial (gerado e testado por mim no Play em PC; o usuário ainda não viu nem aprovou o visual; celular e desempenho no celular NÃO testados)
criado: 2026-12-24
atualizado: 2026-12-24
resumo: Parte de Sistema - Mapa Ilha Flutuante: Área funda redonda (D-262, 2026-12-24)
tags: [roblox, sistema, mapa, terreno, ilha-flutuante, base-invaders]
---
# Sistema - Mapa Ilha Flutuante - Área Funda

Parte de [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Mapa Ilha Flutuante]] (separada em 2026-12-24 para a nota principal não passar de 16 KB).

## Área funda redonda (D-262, 2026-12-24; trocada pela D-263 no mesmo dia)

- **`Config.Pit`:** `Ramp` = caixa da rampa (igual à peça `intacto`: ali nada muda); `Bowl` = bacia (centro, raios `West`, `East`, `Side`, `Power`, ruído); `Banks` = colunas de degraus de cada lado da rampa; `Ledges` = pontas de grama perto do céu (X, Z, raio, altura em blocos). Pedras do pé da parede e pedaços no alto saem do ruído, em grupos de 2 x 2 colunas; `bare` = pedra sem terra nem grama.
- **Gerar de novo:** cerca de 90 s (a fusão). Para olhar antes, `Merge = false` leva menos de 1 s.
- **Conferido:** antes de mudar, o mapa era igual ao do gerador (nenhuma edição à mão perdida); dentro da `intacto`, raios iguais aos do mapa antigo; paredes fechadas fora do lado do céu; 43 uniões, como antes; grama de 585 para 707 peças. **No Play (sozinho):** subir e descer a rampa no meio e nas duas laterais em 5 s; parede oeste e sul seguram o jogador; 0 erros. **Não testado:** partida completa, fps e celular.
- **Voltar atrás (não apagar):** `ServerStorage/MapIsland_BeforeRound_D262` (mapa) e `OldTemplates_Backup/IslandGenerator_D262_before` (gerador).

Relacionados: [[00 - Guias/04 - Como Adicionar um Sistema]], [[14 - Projetos/Base Invaders/03 - Decisões]] (D-023 a D-026)

## Área funda dos atacantes (D-255, 2026-12-24)

**Usuário disse:** tudo que o modelo amarelo `Atacante Base` toca vira uma área 35 studs abaixo da grama, com rampa lisa de 45 graus, paredes de pedra com terra e grama em cima, pedra mais funda embaixo; atacantes e nascimento embaixo; beira do lado do céu aberta (dá para cair); árvores e arbustos de dentro saem do mapa.

**Como funciona:** `IslandGenerator.Config.Pit` (nil = ilha sem a área). O contorno em caixas (`Boxes`) virou uma bacia redonda na D-262 (seção abaixo); `Drop = 35` (chão em y = -34); a rampa desce de x = 5 até x = 40 (cunha `Ramp` + uma faixa `RampEdge` de 1 stud no topo). `digPit` tira as colunas de dentro, cria o chão de baixo com terra e pedra próprias e aprofunda as colunas em volta (as paredes passam do chão fundo e vão ficando mais curtas para longe).
- `SpawnLocationAtacantes` (antes `SpawnLocation`): centro do chão fundo, (98, -33,5, -22). Só o começo da partida usa essa peça; o teste da base e a entrega do diamante (a até 16 studs, na horizontal) usam `SpawnLocationNormal` (D-257, D-259).
- Diamante caído (`MatchQueueServer`): o vazio agora é abaixo de `MatchConfig.DropVoidY = -60` (antes eram só 60 studs abaixo do lugar do diamante, e numa base alta a área funda contaria como vazio). Sem chão embaixo, ele volta para o lugar em vez de flutuar no ar.
- Peças em volta da área têm o atributo `KeepShadow`: o `GroundShadows` não desliga a sombra delas na partida.

**Guardado (não apagar):** `ServerStorage/MapIsland_BeforePit_D255` (ilha de antes), `ServerStorage/AtacanteBase_Contorno_D255` (o modelo amarelo), `ServerStorage/AreaAtacante_ArvoresRetiradas_D255` (2 árvores e 8 arbustos; outras 2 árvores voltaram ao mapa na D-262; o atributo `OldFolder` diz a pasta de origem).

**Conferido no Edit:** sem o `Pit` o gerador dá exatamente a ilha de antes (13.367 quadrados iguais, nenhuma edição à mão perdida); alturas da rampa e do chão por raios; paredes fechadas nos três lados de terra; 43 uniões, como antes, sem falhas.

Ver a cópia sem mexer no mapa: `G.generate({ Into = game.ServerStorage, Merge = false })`.

## Área funda: testes no Play (D-255)

Nasce embaixo, virado para a rampa; subiu e desceu no teste da base (11,2 studs/s, cerca de 10 s cada trecho) sem contar queda nem voltar ao spawn; a 16 studs/s a rampa nunca passa do limite de queda da partida. Partida, diamante na área funda e queda pela beira: testados com D-257. **Não testado:** fps e celular.

## Pedras refeitas (D-263, 2026-12-24): vale este desenho

- **`Config.Pit`:** `Bowl` = funil (`Mouth` na rampa até `Side`, curva `East` no lado do céu, `Bay` = ondulação); `Center` = de onde saem os ângulos (0 = céu, 90 = sul, 180 = rampa, 270 = norte); `Slopes` = encostas (ângulo, meia largura, colunas, altura em blocos); `Mounds` = montes (X, Z, raio, altura, grama em cima); `Lips` = abas de terra e grama; `Rocks` = pedras soltas (`Wall`, `Floor`, `Lane` = faixa livre até a rampa, `Gap`). `Ledges` e o ruído da D-262 saíram.
- **Pedras soltas:** peças `Rock` comuns, tortas até 13 graus, em qualquer giro; não entram na fusão.
- **Ninguém preso:** na partida não se pula, então o gerador sobe os buracos cercados de pedra, e a semente das pedras (`cfg.Seed + 9`) foi escolhida por não prender ninguém. Mudou `Slopes`, `Mounds` ou `Rocks`? Conferir de novo.
- **Gerar:** cerca de 107 s com a fusão; `Merge = false` leva menos de 1 s.
- **Conferido:** rampa com 0 raios diferentes em 2.030; 43 uniões, 0 falhas; grama 697 peças (585 antes da D-262); paredes fechadas fora do lado do céu; árvores e arbustos com chão. **No Play (sozinho):** subir a rampa no meio e nas duas laterais em 5 s, descer no meio, andar contra as paredes sul, oeste e parte da norte; 0 erros. **Não testado:** partida completa, fps, celular e a parede norte a partir de 260 graus.
- **Voltar atrás (não apagar):** `ServerStorage/MapIsland_BeforeRound_D262` (mapa de antes das pedras) e, em `OldTemplates_Backup`, `IslandGenerator_D262_before` (gerador de antes) e `IslandGenerator_D263_before` (gera o desenho da D-262).

## Corte na beira do céu (D-264, 2026-12-24)

- **Corte na beira (D-264, 2026-12-24):** `Config.Pit.Cuts` = caixas sem chão (`MinX`, `MaxX`, `MinZ`, `MaxZ`), aplicadas no fim para o resto não mudar. Hoje há uma, a da peça `remover`. Conferido no Edit: nada sobrou dentro dela e o resto do mapa ficou igual por raios. Gerador de antes: `OldTemplates_Backup/IslandGenerator_D264_before`.
