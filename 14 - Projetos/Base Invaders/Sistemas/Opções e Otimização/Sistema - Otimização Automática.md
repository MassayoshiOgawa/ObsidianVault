---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-17
atualizado: 2026-12-31
resumo: Otimização do jogo inteiro (D-210, D-246, D-249, D-271): o que roda sozinho, onde fica cada coisa, o que NÃO ajuda, cuidados ao mexer e como criar um módulo novo; as rodadas estão em notas próprias.
tags: [roblox, sistema, base-invaders]
---
# Sistema - Otimização Automática

## Pedido do usuário
- **2026-12-17:** sistema de otimização completo e escalável, **transparente** ao jogador. **Ligado por padrão**; opção nas Settings para desligar.
- **2026-12-22 (D-246):** o fps cai bastante dependendo da situação; estudar o jogo e aprimorar o sistema atual. **O jogador só pode notar diferença no desempenho, nunca na gameplay.**
- **2026-12-23 (D-249):** melhorar a otimização **ao máximo**, aumentar o fps **durante as partidas** sem mudar mais nada, sem perguntas e com registro no Vault. O usuário avisou que vai **repetir este pedido de tempos em tempos**: começar pela lista "O que NÃO ajuda" e pelo [[Kit de Medição de FPS (Luau)]].
- **2026-12-25 (D-271):** otimizar mais e aumentar **bastante** o fps, sem alterar nada na gameplay; medir como está e comparar com depois. Resultado, números e testes: [[Otimização - Rodada D-271 (2026-12-25)]].
- **2026-12-31 (D-343):** depois de muita coisa nova, mais fps sem mudar nada na gameplay. Placares de doação, nuvens e amostras antigas: [[Otimização - Rodada D-343 (2026-12-31)]].

## O que pesava e o que foi feito (D-246)

Movido para [[14 - Projetos/Base Invaders/Sistemas/Opções e Otimização/Otimização - Rodadas D-246 e D-249 (Causas e Soluções)]] em 2026-12-25. Terceira rodada (pedra e pegadas escondidas, arma soldada, mira): [[14 - Projetos/Base Invaders/Sistemas/Opções e Otimização/Otimização - Rodada D-271 (2026-12-25)]].

## Números (PC do usuário: i5-8265U, Intel UHD 620, 1920x1080, Play no Studio, qualidade gráfica 1)

Movido para [[14 - Projetos/Base Invaders/Sistemas/Opções e Otimização/Otimização - Números e Testes]] em 2026-12-23.

## O que NÃO ajuda (medido, não refazer)
- **Esconder cenário com `LocalTransparencyModifier`:** a peça invisível continua sendo processada, na fila das transparentes. O Roblox já descarta sozinho o que está fora da tela, mas **não** o que está atrás de uma parede (corrigido na D-249: por isso existem os miolos).
- **Tirar a sombra das peças pequenas** (1.174 peças da Vitrine, qualidade 17): nenhum ganho.
- **Base cheia** (465 itens, 4.761 peças) quase não pesa: não vale limitar itens por fps.
- **Medido na D-249, sem ganho:** tirar a sombra das peças pequenas, das ilhas flutuantes ou das plantas; tirar também a sombra da grama (+0,07 ± 0,31 ms, e mexe na beirada das outras sombras); desligar Bloom, raios de sol ou atmosfera; fundir as ilhas menores; girar a torreta no cliente ou a 20 vezes por segundo; tirar a luz das lâmpadas; igualar o giro dos arbustos; reaproveitar `RaycastParams`; soldar a folha da porta; fundir a arma dos outros jogadores; escrever menos na tela (HUD).
- **Placas do chão:** 634 (uma por grama) não são melhores que 78.
- **Pegadas, todas as variações:** borda por `BorderSizePixel` (pior), fileiras com degradê (bem pior), quadrados sem giro (igual), 49, 16, 4 ou 1 folha (igual), uma imagem por pegada (~0,3 ms melhor, não vale). Deixar como está.
- **`GlobalShadows = false` e `PrioritizeLightingQuality = false`** dão fps da qualidade 10 para cima, mas mudam o visual: não usar sem o usuário pedir (números na [[Otimização - Rodada D-271 (2026-12-25)]]; ideia I-116).
- **Medido na D-271, sem ganho:** placas do chão saindo junto com a pedra, fundir ou esconder plantas, aparar sombras por grupo, mexer nos miolos, guardar o HUD, manter as duas armas prontas, nuvens, grama do terreno, lobby. O que ainda dá para ganhar está espalhado em pedaços de 1,4 ms ou menos (`P.limite`): antes de criar outro módulo, ler a nota da rodada.
- **Medido na D-343, sem ganho:** arbustos e a sombra deles, bonecos de teste, arma na mão e arma de fora.

## Mapa rápido (onde está cada coisa)
| O quê | Onde |
|---|---|
| Controlador (carrega módulos, nível adaptativo, liga/desliga) | `StarterPlayer/StarterPlayerScripts/OptimizerClient` (LocalScript) |
| Todos os números | `ReplicatedStorage/Optimization/OptimizerConfig` |
| Técnicas (um ModuleScript cada) | `ReplicatedStorage/Optimization/Modules/*` |
| Miolos das paredes (D-249) | `Modules/WallCores`; números em `OptimizerConfig.WallCores` |
| Sombra do chão na partida (D-249) | `Modules/GroundShadows`; números em `OptimizerConfig.GroundShadows` |
| Pedra e terra de dentro da ilha (D-271) | `Modules/HiddenGround`; números em `OptimizerConfig.HiddenGround` |
| Pegadas atrás das paredes (D-271) | `Modules/HiddenFootprints`; números em `OptimizerConfig.HiddenFootprints`; quem liga e desliga a folha é `FootprintLook.apply` |
| Placares de doação de longe (D-343) | `Modules/FlatBoards`; números em `OptimizerConfig.FlatBoards` |
| Placas dentro da grama (D-249) | `Workspace/MapIsland/HiddenFloor` (78 peças), feitas por `ServerStorage/MapTools/HiddenFloor` |
| Cópias de antes da D-249 | `ServerStorage/OldTemplates_Backup`: `*_D249_before` e a pasta `Map_D249_before` (não apagar) |
| Cópias de antes da D-271 | mesma pasta: `*_D271_before`, com o atributo `Alvo` = caminho do script (não apagar) |
| Medidas e testes | [[Otimização - Números e Testes]] |
| Opção do jogador | Settings > AUTOMATIC OPTIMIZATION, atributo `SettingOptimization` (ver [[Sistema - Opções do Jogador]]) |
| Verificação à mão | atributo do jogador `OptimizerStats` (nível, fps e o que cada módulo faz) |

## O que roda sozinho
- **FarEffects**: partículas, feixes, rastros, fogo, fumaça, brilhos e luzes **do cenário** (pastas em `OptimizerConfig.FarEffects.Folders`: `MapIsland`, `Trees`, `TreesAroundBig`, `BushesAroundMap`) a mais de 160 studs da câmera ficam desligados nesta tela e voltam a 88% da distância. Desde a D-246 **nunca toca em efeito de luta** (clarão, fumaça, traçante, explosão): antes vigiava o Workspace inteiro e podia apagar um de longe. Hoje o cenário não tem nenhum efeito, então ele não faz nada: está pronto para quando houver.
- **WallCores** (D-249): só enquanto ninguém constrói (teste da base, fila e partida). Um miolo por bloco `Part` opaco que esteja direto em `PlacedItems` (87 na base do usuário), 40 por passo, sem colisão, toque, raio nem sombra. Some junto com o bloco quebrado, quando o bloco fica transparente, quando a construção reabre e na câmera livre de quem morreu (ela atravessa paredes). Bloco de plástico não ganha miolo: já é desenhado primeiro. Desde a D-271 o miolo também sai enquanto a câmera está dentro do bloco (câmera de vigia escondida na parede).
- **GroundShadows** (D-249): só na partida e só para quem está vivo. As 52 peças de terra e pedra de `MapIsland/MainIsland` ficam com `CastShadow = false` nesta tela e voltam no fim da partida, na morte ou ao desligar a opção. **A grama continua projetando sombra de propósito** (`OptimizerConfig.GroundShadows.Keep`): quase não custa, e o motor precisa do chão atrás de uma sombra para suavizar a beirada dela. Nunca na construção: visto de fora, o alto do paredão fica um pouco mais claro.
- **HiddenGround** (D-271): sempre, também na construção. As uniões de pedra e terra de `MapIsland/MainIsland` que a câmera não pode ver ficam fora desta tela (`Parent = nil`), 4 por passo, e voltam **todas no mesmo quadro** em que alguma poderia aparecer. Olha o mapa das células com grama, da câmera e do personagem (a colisão da parede do poço nunca some). Hoje saem 18 das 43 de cima da ilha.
- **HiddenFootprints** (D-271): na partida, a folha de pegadas atrás de um bloco sólido de `PlacedItems` fica desligada nesta tela e volta antes de o bloco descobri-la, ou no mesmo quadro se ele quebra, some ou anda.
- **FlatBoards** (D-343): os três placares de doação a mais de 45 studs viram uma imagem só cada um (`CanvasGroup`), e voltam ao normal a menos de 35 ou pela luneta.
- **Nível adaptativo**: abaixo de 45 fps por 3 s sobe um nível (distâncias x 0,8, 0,62, 0,45); acima de 57 fps por 8 s desce. Celular começa no nível 2. Travada acima de 0,5 s (`FreezeSeconds`: carregamento, janela em segundo plano) não conta.
- Desligar a opção chama `stop` de cada módulo e tudo volta na hora; `OptimizerStats` vira "off". O mapa fundido, as placas do chão, as pegadas, as plantas, a torreta e a mira valem sempre: não dependem da opção. Desde a D-249 a opção **faz diferença**: desligada, tira os miolos e devolve a sombra, a pedra, a terra e as pegadas escondidas.

## Como criar um módulo novo (sem mexer no controlador)
1. ModuleScript em `ReplicatedStorage/Optimization/Modules` com `Name`, `start(ctx)`, `step(ctx, dt)` (10 vezes por segundo), `stop(ctx)` (desfaz tudo) e `stats() -> string`.
2. `ctx` = `{ config, camera, scale (multiplicador de distância do nível), level, fps, touch }`.
3. Números novos em `OptimizerConfig` e uma linha em `Modules` (false desliga o módulo).
4. Um módulo que dá erro é desligado sozinho com um aviso no console; os outros seguem.
5. **Medir antes e depois** (roteiro em [[Medir FPS no Studio (Método e Lições)]]); sem ganho no processador principal ou na placa de vídeo (`Stats.RenderGPUFrameTime`), não entra.
6. Registrar com `vault script ... --area "Opções e Otimização"`.

## Testado (Play, 2026-12-22)

Movido para [[14 - Projetos/Base Invaders/Sistemas/Opções e Otimização/Otimização - Números e Testes]] em 2026-12-23.

## Cuidados ao mexer no jogo (D-249)

- **Mexeu na grama da ilha?** Refazer as placas (modo Edit): `print(require(game.ServerStorage.MapTools.HiddenFloor).build(workspace.MapIsland))`. Uma placa sem grama por cima apareceria. O `IslandGenerator` já faz isso no fim.
- **Bloco novo que anda durante a partida:** o miolo não acompanha. Fazer o item como `Model` (não ganha miolo) ou deixá-lo de fora no `WallCores`.
- **Parte da parede virar vidro** (ideia I-106): o miolo some sozinho quando o bloco fica transparente; se for um bloco novo de vidro no lugar, ele nem ganha miolo.
- **Câmera escondida dentro da parede** (ideia I-108): resolvido na D-271, o miolo daquele bloco sai enquanto a câmera está dentro dele.
- **Buraco na grama, peça nova embaixo dela, pegada ou arma nova** (D-271): ler "Cuidados ao mexer" na [[Otimização - Rodada D-271 (2026-12-25)]].
- **Quem cai da ilha na partida**, da qualidade 10 para cima, vê o alto do paredão um pouco mais claro durante a queda. É a única diferença de aparência conhecida.
- **Atualização do Roblox:** os miolos e as placas dependem de o plástico ser desenhado primeiro. Conferir com `P.order` do [[Kit de Medição de FPS (Luau)]]; se a ordem mudar, eles param de ajudar (mas não atrapalham o visual).
