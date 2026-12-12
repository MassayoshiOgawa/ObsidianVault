---
tipo: sistema-parte
status: implementado
verificacao: parcial (testado por mim no Play, PC; o usuário viu as formas e aprovou o visual; celular não testado)
criado: 2026-12-11
atualizado: 2026-12-11
resumo: Construção: ferramenta Shape (slab, rampa, escada em madeira, pedra, vidro) e treliça como item separado 2x2x4 com limite (D-044 a D-047)
tags: [roblox, sistema, construção, formatos, shape, base-invaders]
---
# Construção · formatos e ferramenta Shape · Base Invaders

Parte da nota [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] (passo 1.3 do mapa). Decisões: D-044, D-045 e D-047 (do usuário) e D-046 (minhas escolhas de implementação).

## O que o usuário pediu
Quatro formatos (slab, rampa, escada, treliça) em madeira, pedra e vidro, colocados por uma ferramenta própria `Shape`, que **coloca um bloco novo já com o formato**. O slab **segue a mira**. **Mudança em 2026-12-11 (D-047, D-048):** a treliça **não é mais um formato da Shape**: é um **item separado**, **escalável** (dá para subir), com limite de quantidade, base 2x2 e 4 de altura (ver a seção da treliça). Mover e girar é outra ferramenta (I-025), ainda não feita.

## Como funciona (implementado em 2026-12-11)
- **Ferramenta:** `StarterPack/Shape` (Tool sem Handle, atributo `BuildTool = "Shape"`), igual às outras. A leitura da ferramenta equipada é a mesma do `BuildClient`.
- **Menu:** cada categoria de `BuildConfig.Categories` ganhou o campo **`Tool`** (`"Build"` ou `"Shape"`). A ferramenta **Build** mostra só Blocks, Utilities e Hostile; a **Shape** mostra só a categoria **Shapes** (9 itens). Ao equipar uma ferramenta, o menu pula para a primeira categoria dela (`BuildState.setTool`), e `BuildState.categoryBelongsToTool` diz ao menu quais botões de categoria mostrar. **Delete** e **Stretch** continuam sem menu.
- **Itens** (categoria `Shapes`, grade 4): `WoodSlab`, `WoodRamp`, `WoodStairs`, `StoneSlab`, `StoneRamp`, `StoneStairs`, `GlassSlab`, `GlassRamp`, `GlassStairs`. Os moldes estão em `ReplicatedStorage/Build/Templates` e usam material, cor e transparência dos moldes `Wood`, `Stone` e `Glass`.
- **Moldes:** **slab** = Part 4x2x4. **Rampa** = `WedgePart` 4x4x4. **Escada** = Model com 4 degraus (cada um 1 stud mais alto e 1 mais fundo; 4x4x4 no total). Itens com giro (`Oriented = true`): rampa e escada **sobem para longe do jogador**, como as outras peças com giro.
- **Slab segue a mira** (`HalfSnap = true` no item, tratado em `BuildGrid`): se o ponto mirado está na **metade de baixo** da célula, o slab fica na metade de baixo; se está na **metade de cima**, fica na de cima. Mirando o **topo** de um bloco, o `BuildClient` passa a grade a começar exatamente nesse topo (`gridY` = altura do topo), então o slab ou bloco seguinte encaixa sem folga, também em cima de outro slab (inclui o caso de o topo não ser múltiplo de 4).
- **Não esticam:** o `Stretch` só vale para a categoria `Blocks` (`Config.StretchCategory`), então os formatos não esticam na primeira versão (**não dito pelo usuário**, assumido; P-018).

## Treliça (item separado, D-047 e D-048)
- **O que o usuário disse:** a treliça é um **bloco real e separado**, não uma transformação de bloco; tem **limite de quantidade** (**10 por enquanto**, confirmado por ele); **2x2 de base e 4 de altura**; grade **2x2**; e é **escalável**: dá para **subir nela, como numa treliça normal do Roblox** (D-048). Ele aprovou o visual de slab, rampa e escada.
- **Molde:** `ReplicatedStorage/Build/Templates/Truss` é um **`TrussPart` do Roblox** (2x4x2, metal, estilo `AlternatingSupports`), por isso o personagem **escala** (estado `Climbing`). O molde anterior, de barras sólidas, foi substituído.
- **Onde está:** item `Truss` (nome na tela `Truss`) na categoria **Utilities** da ferramenta **Build** (**escolha minha**: não é `Blocks` porque essa categoria pode ser esticada; não dito).
- **Medidas e grade:** `Footprint = 2x4x2`, `Grid = 2`. Alinha em múltiplos de 2 e empilha (em cima de outra treliça ou de um bloco).
- **Limite:** `MaxPerPlayer = 10` (**confirmado pelo usuário "por enquanto"**). Apagar devolve a vaga. Mensagem: `Limit reached for this item`.
- **Não dito:** se o estilo visual da treliça deve ser outro (`NoSupports`, `BracedSupports`); se ela aparece só na Build; se o limite depende da economia.
- **Mostra:** `Workspace/VitrineFormatos/Showcase_Truss`.

## Testes (por mim, Play, PC, 2026-12-11)
- Menu: com `Shape` equipada, só a categoria Shapes aparece e a lista traz 9 itens; sem ferramenta o painel some; com `Build`, 3 categorias e 4 blocos na primeira. Respostas do servidor: todas as colocações válidas aceitas.
- Colocados: slab, rampa de pedra, escada de madeira, slab de vidro e bloco em cima do slab (centro y = 6, topo do slab em 4).
- **Rampa:** subida medida por raio no servidor: de y = 2,2 (ponta baixa) a 5,8 (alta), e a escada: 3, 4, 5 e 6 nos quatro degraus (plataforma em y = 2).
- **Slab:** miras na lateral de um bloco: em y = 2,5 vira a metade de baixo (faixa 2 a 4); em y = 5,5 vira a de cima (4 a 6); slab sobre o bloco fica em 6 a 8. **Mirar por baixo** foi testado só pela conta (faixa 8 a 10, recusado por falta de apoio, como esperado sem teto real).
- Z-fighting das peças novas: 0 pares coplanares (formas e treliça, medido pela mesma checagem das árvores). Na primeira versão da treliça de 4x4 havia 8 conflitos; refiz as diagonais em profundidades que fogem das faces dos anéis e postes (agora 0).
- **Treliça escalável (TrussPart, 2026-12-11, Play, PC):** com duas empilhadas (altura 8), o personagem andou até elas e **subiu** (estado `Climbing`, altura máxima 13 contra o topo em 10); de 11 pedidos, o servidor aceitou 10 e recusou o 11º com `Limit reached for this item`; o molde mede 2x4x2 e a grade de 2 continua valendo.
- **Treliça 2x2x4, primeira versão com barras (2026-12-11, Play, PC):** mirando entre células ela cai no múltiplo de 2 (centro x = -121, tamanho 2x4x2); vizinha a 2 studs passou; empilhada sobre a treliça e sobre um bloco de madeira passou; deslocada de 1 stud foi recusada (`Misaligned`); **de 12 tentativas na fileira, o servidor aceitou as 10 que cabiam no limite e recusou as demais com `Limit reached for this item`**.
- **Não testado:** celular; olho humano em Play (só captura em Edit); vidro com transparência vista de perto no jogo.

## Pendências
- O usuário **testar a treliça** (escalar, empilhar, limite 10).
- **Ferramenta de mover e girar** (I-025): método a propor.
- Se os formatos esticam (P-018) e se aparecem em outras categorias.
- A Vitrine está **girada 90 graus** (a medida X do bloco corre no eixo Z do mundo); a área útil é x 165 a 333 e z -166 a 110 (ver [[14 - Projetos/Base Invaders/Sistemas/Construção/Vitrine de Modelos]]).
