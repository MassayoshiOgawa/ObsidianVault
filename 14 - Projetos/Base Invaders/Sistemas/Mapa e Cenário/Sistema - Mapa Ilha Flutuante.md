---
tipo: sistema
status: implementado
verificacao: parcial (gerado e testado por mim no Play em PC; o usuário ainda não viu nem aprovou o visual; celular e desempenho no celular NÃO testados)
criado: 2026-12-10
atualizado: 2026-12-24
dependências: []
resumo: Mapa: ilha flutuante de blocos com ilhas menores, gerada por ferramenta de edição
tags: [roblox, sistema, mapa, terreno, ilha-flutuante, base-invaders]
---
# Sistema - Mapa Ilha Flutuante

## Resumo
> **Atualização 2026-12-10 (pedido do usuário): as 6 montanhas da ilha principal foram removidas** (`Config.Mountains` ficou vazio). A parte de baixo não mudou (mesma semente). Os trechos abaixo que falam das montanhas descrevem a versão anterior; as ilhas menores continuam com seus morrinhos. Agora são 10.899 peças.

O mapa deixou de ser um gramado plano e virou uma **ilha flutuante grande feita de blocos de 4 studs** (grama em cima, terra no meio, pedra embaixo em pilares irregulares), com **montanhas em degraus** e **13 ilhas flutuantes menores em volta**. É cenário (não tem script em tempo de jogo): as peças são geradas **uma vez, no Studio**, por uma ferramenta de edição. Pedido do usuário em 2026-12-10 (D-023, I-020); a **disposição** é proposta do Claude (D-025, D-026).

## Objetivo e finalidade
Dar ao jogo um visual "épico" (palavra do usuário) e um chão para as **plataformas de base** `Small`, `Medium` e `Big` (D-024). Referência: [[13 - Referências Visuais/Prints/Mapas/Mapa - Ilha Flutuante (referência)]].

## Descrição do funcionamento
- **Ilha principal:** cerca de **520 x 460 studs** (o chão antigo tinha 344 x 230), forma de retângulo arredondado com borda irregular. O topo do chão continua em **y = 1** (a grade de construção não muda). Por baixo ela afunila em pilares de pedra até **y = -155**.
- **Zona plana reservada** (x -292..48, z -120..96): cabe a plataforma **Big** (x -266..-46, z -93..67) com folga, o spawn e a ponta leste do chão antigo. Nada de montanha ali.
- **Montanhas** só nas margens, em degraus de **1 bloco (4 studs)**, então dá para subir pulando (pulo do R6 = 7,2 studs).
- **Ilhas flutuantes menores:** 13, de raio 8 a 36 studs, em alturas diferentes (topos de y = -39 a y = 21), todas fora da ilha principal. As maiores têm um morrinho.
- Cada coluna de 4x4 tem: **laje de grama de 1 stud** no topo, **terra** e **pedra**. A laje fina faz as faces dos degraus mostrarem terra e pedra (e não só verde).

## Arquitetura e organização interna
O `IslandGenerator` calcula uma grade de colunas (ruído + regras), **funde colunas vizinhas iguais em retângulos de até 8x8 blocos** (menos peças) e cria `Part`s ancoradas. Técnica: [[02 - Construção/Terreno em Blocos por Colunas (Ilha Flutuante)]].

## Scripts, módulos e objetos
| Caminho exato no Studio | Tipo | Executa em | O que faz |
|---|---|---|---|
| `ServerStorage/MapTools/IslandGenerator` | ModuleScript | **Só no Studio (edição)** | Gera e recria o mapa. Nunca roda no jogo |
| `Workspace/MapIsland/MainIsland` | Folder | Servidor/Cliente | Ilha principal e montanhas (Parts ancoradas) |
| `Workspace/MapIsland/FloatingIslands/Island1..13` | Folder | Servidor/Cliente | Uma pasta por ilha menor |
| `ServerStorage/GrassGround_OriginalBackup` | Model | (guardado) | O chão plano antigo (2 Parts); saiu do Workspace para não dar z-fighting com a grama nova |

Pastas (`Folder`) e não `Model` de propósito: `Model` com `ModelStreamingMode` Atomic carregaria as 12 mil peças de uma vez.

## Dependências
Nenhuma. A [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] constrói em cima dele (só precisa de uma superfície com colisão; a grade vertical segue o piso mirado).

## Usado por (outros sistemas)
Sistema de construção (o chão), plataformas de base (`Small` no Workspace; `Medium` e `Big` em `ReplicatedStorage/BaseSizes`).

## Variáveis, atributos, tags, eventos e funções relevantes
`Generator.generate(opts)`: `opts.DryRun = true` só conta as peças; sem opções gera de verdade. Devolve um texto com a contagem e a lista das ilhas. `Generator.Config` tem todos os valores.

## Fluxo de execução
```
IslandGenerator.generate()
  -> confere que a zona plana cabe na ilha (senão dá erro)
  -> colunas da ilha principal (forma + ruído de borda, profundidade, terra, montanhas, degraus pulaveis)
  -> posiciona as ilhas menores (sorteio com Seed, sem encostar na principal nem entre si)
  -> funde colunas iguais em retangulos -> cria as Parts
  -> recria Workspace.MapIsland; guarda o GrassGround antigo em ServerStorage
```

## Comunicação cliente x servidor
Não há. São Parts estáticas.

## Configurações e parâmetros
Tudo em `Generator.Config` (valores atuais; **disposição proposta pelo Claude**):
| Parâmetro | Valor |
|---|---|
| `Seed` | 20261210 (mesma semente = mesmo mapa) |
| `Main` | centro (-122, -30), raios 260 x 230, expoente 3.2 (retângulo arredondado), ruído de borda 7% |
| `Main` profundidade | de 3 a 38 blocos (até 152 studs), em passos de 2 blocos |
| `FlatZone` | x -292..48, z -120..96 |
| `GrassThickness` | 1 stud |
| `MaxRectCells` | 8 (peça fundida de no máximo 32 studs de lado) |
| `MaxStep` | 1 (degrau máximo entre colunas: 4 studs) |
| `Islands` | 13 ilhas, de 1.22 a 1.85 vezes o raio da ilha principal, nível de -10 a +5 |
| Grama | `Grass`, cor 75,151,75 (a mesma do chão antigo) |
| Terra | `Ground`, cor 123,88,58 |
| Pedra | `Slate`, cor 108,110,120 |

Montanhas (x, z, raio da base, altura em blocos):
| Montanha | x, z | Raio | Altura pedida | Topo real |
|---|---|---|---|---|
| Norte grande | -190, -180 | 64 | 14 | 13 blocos (topo em y = 53) |
| Norte menor | -40, -175 | 54 | 11 | ~y 41 |
| Oeste | -330, 20 | 30 | 5 | ~y 21 |
| Sul 1 | -60, 140 | 30 | 3 | ~y 13 |
| Sul 2 | -210, 140 | 28 | 3 | ~y 13 |
| Leste | 93, -40 | 30 | 5 | ~y 21 |

Ilhas menores (x, z, raio, nível; topo em y = 1 + 4 x nível): 1 (-462, 131, 14, -10), 2 (33, -384, 10, 1), 3 (-370, -424, 13, -4), 4 (-462, -176, 29, 0), 5 (-313, 361, 19, 5), 6 (179, -272, 12, -6), 7 (109, -412, 16, 3), 8 (-376, 286, 8, 2), 9 (-458, 269, 27, -4), 10 (177, -192, 16, -9), 11 (107, 268, 36, -9), 12 (184, -419, 21, -2), 13 (-221, 272, 19, -2).

**Como gerar de novo** (Command Bar ou `execute_luau` em Edit). Use uma **cópia** do módulo, porque o `require` guarda a versão antiga em cache:
```lua
local copy = game.ServerStorage.MapTools.IslandGenerator:Clone()
copy.Parent = game.ServerStorage.MapTools
local G = require(copy)
copy:Destroy()
print(G.generate({ DryRun = true }))  -- so conta
print(G.generate())                   -- gera e recria Workspace.MapIsland
```

## Números (gerado em 2026-12-10)
**12.319 peças**: ilha principal 11.147 (grama 1.431, terra 2.798, pedra 6.918) e ilhas menores 1.172 (grama 165, terra 307, pedra 700). Geração: cerca de 1 s. Ponto mais baixo: y = -155 (o jogador morre em y = -500, `FallenPartsDestroyHeight`).

## Textos do jogo (em inglês)
Nenhum.

## PC e celular
Cenário estático, igual nos dois. **Risco não testado:** 12 mil peças em celular fraco (o lugar usa `StreamingEnabled`, o que ajuda). Se pesar, aumentar `MaxRectCells` (menos peças), diminuir `MaxDepth` ou o número de ilhas.

## Limitações conhecidas
- **Não é "grade de cubos visível":** as peças são fundidas (até 32 studs), então as faces mostram o material, não o desenho de cada cubo. O contorno em degraus de 4 studs dá o visual de blocos.
- Sem lago, sem nuvens e sem mudança de céu ou de neblina (o usuário não pediu; a referência tem lago e nuvens em blocos). O fundo embaixo da ilha é a neblina cinza do `Atmosphere` atual.
- Sem parede invisível: quem cai da borda desce até y = -500 antes de renascer.
- Só a plataforma `Small` está no mapa; `Medium` e `Big` ainda não foram colocadas na ilha (cabem na zona plana pelas medidas).
- As montanhas ficam **nas margens (norte, oeste, sul e leste)**, não no centro: o centro é a zona das plataformas de base.

## Problemas e soluções
| Problema | Causa | Solução |
|---|---|---|
| Gerador recusou a ilha: "a zona plana nao cabe" | Canto sudoeste da zona plana com rho 0.88 (muito perto da borda) | Ilha maior (raios 260 x 230) e centro mais ao sul. A conferência fica no gerador |
| Mudei o `Config` e o resultado não mudou | `require` devolve o módulo em cache | Clonar o módulo antes do `require` (ver acima) |
| Montanhas só verdes | Degrau de 1 bloco mostrava só a face da grama | Laje de grama de 1 stud + terra/pedra no resto do bloco |
| Ilha parecia um disco fino | Profundidade máxima baixa | `MaxDepth` 16 -> 38, afunilando com ruído |
| Personagem não pulava no meu teste | O `ControlModule` regrava `Humanoid.Jump` todo frame | No teste, usar `Humanoid:ChangeState(Jumping)` |

## Melhorias futuras
Lago como na referência, nuvens e céu temáticos, parede invisível ou água embaixo, árvores e rochas, mais ilhas ou variação de bioma, colocar `Medium` e `Big`. Tudo depende do que o usuário pedir.

## Testes realizados
**Por mim, no Studio:** geração sem erro (simulação e real); capturas de 5 ângulos (visão geral, de baixo, de perto da montanha, de cima); **Play:** o personagem nasce em R6 no spawn e fica em pé; o topo do chão é **y = 1,00 (Grass)** em 6 pontos da zona plana; **construí** Wood e Landmine no plano e Stone e Glass em degraus da montanha (y = 17 e y = 25; o servidor aceitou, 0 peças soltas, a grade vertical seguiu o piso); **subi a montanha grande** pulando (7,5 studs de pulo, chegou ao topo y = 53 em cerca de 5 s); console sem erro de script.
**Não testado:** desempenho no celular, outros jogadores, `Medium` e `Big` sobre a ilha, z-fighting visto de perto no chão, queda pela borda, o usuário ainda não viu.

## Fusão das peças escondidas (D-246, 2026-12-22)

Movido para [[14 - Projetos/Base Invaders/Sistemas/Opções e Otimização/Otimização - Números e Testes]] em 2026-12-23.

## Menos desenhos e placas escondidas na grama (D-249, 2026-12-23)

Segunda rodada de otimização ([[Sistema - Otimização Automática]]). **Aparência e colisão iguais.**
- **Pedra e terra: 308 uniões viraram 43.** O `IslandMerger` ganhou uma segunda passada, que junta as uniões vizinhas em quadrados de 120 studs (`JoinSize`). Cada união custa um desenho por quadro. Com 120, a colisão é tão fiel quanto antes (24 mil raios contra as colunas originais); com 200 já piora.
- **`Workspace/MapIsland/HiddenFloor`:** 78 placas finas (`FloorPlate`) de plástico liso **dentro** da laje de grama, 0,3 stud abaixo do topo, sem colisão, toque, raio nem sombra. São desenhadas primeiro, e a placa de vídeo deixa de pintar a pedra e a terra que estão embaixo da grama. Ninguém as vê; só de mais de 600 studs, na qualidade mais baixa, o verde delas aparece no lugar do marrom (câmera livre ou construção).
- **Ferramenta:** `ServerStorage/MapTools/HiddenFloor`. O `IslandGenerator` chama sozinho no fim. **Mexeu na grama à mão?** Rodar de novo, no modo Edit: `print(require(game.ServerStorage.MapTools.HiddenFloor).build(workspace.MapIsland))`.
- **Na partida**, a terra e a pedra não projetam sombra na tela de quem está vivo (módulo `GroundShadows`); a grama continua projetando.
- **Lobby:** se ele usar a mesma ilha, falta fazer lá também (D-246 e D-249).
- **Mexer na pedra ou na terra à mão:** partir do mapa original completo, `ServerStorage/MapIsland_PartsBackup` (10.914 objetos, **não apagar**), e fundir de novo com o `IslandMerger`.
- **Voltar atrás:** as 308 uniões e as plantas de antes estão em `ServerStorage/OldTemplates_Backup/Map_D249_before`. **Não apagar.**

## Área funda dos atacantes (D-255, 2026-12-24)

Movido para [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Mapa Ilha Flutuante - Área Funda]] em 2026-12-24.

## Área funda: testes no Play (D-255)

Movido para [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Mapa Ilha Flutuante - Área Funda]] em 2026-12-24.

## Área funda redonda (D-262, 2026-12-24)

Movido para [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Mapa Ilha Flutuante - Área Funda]] em 2026-12-24.
