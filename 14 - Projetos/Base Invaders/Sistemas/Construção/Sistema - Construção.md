---
tipo: sistema
status: implementado
verificacao: parcial (PC testado por mim no Studio com mouse real e RemoteEvent; celular NÃO testado em dispositivo; o usuário ainda não validou)
criado: 2026-12-10
atualizado: 2027-01-01
dependências: [Input Action System]
resumo: Sistema de construção do Base Invaders: colocar, apagar e esticar blocos na plataforma, grade, ferramentas, menu e validação no servidor
tags: [roblox, sistema, construção, grade, base-invaders]
---
# Sistema - Construção

## Resumo
**Implementado (primeira versão), 2026-12-10.** O jogador escolhe um item numa interface por **categorias** (Blocks, Utilities, Hostile) e o posiciona no mundo com um **fantasma** de pré-visualização. **Cada item tem a própria grade** (blocos 4, mina 2, arame farpado 1; D-014). O servidor valida tudo. Testado por mim no PC; **celular e validação do usuário pendentes**.

## Objetivo e finalidade
Fase 1 do [[14 - Projetos/Base Invaders/05 - Mapa do Projeto|mapa]]: o jogador monta a própria base com blocos, porta e armadilhas (I-002, I-008, I-019).

## Descrição do funcionamento
- **Modo de construção = ferramenta Build equipada** (desde 2026-12-11, D-031; antes era um botão BUILD: ON/OFF e a tecla B, que foram removidos). Com a ferramenta guardada, o menu some e clicar não constrói.
- **Interface (à esquerda, painel vertical, um pouco acima do meio da altura: `AnchorPoint` y = 0,5 e posição y = 0,4; pedido do usuário em 2026-12-11, porque no celular ficava em cima do joystick):** título com o item e a grade (ex.: `Landmine - 2x2 grid`), linha de categorias e lista rolável de itens da categoria. Escolhido = branco com texto preto.
- **PC:** o fantasma segue o mouse; **clique esquerdo** coloca. Verde = pode, vermelho = não pode.
- **Celular:** tocar mostra o fantasma; tocar de novo no mesmo lugar (ou no próprio fantasma) coloca; arrastar a câmera ou usar 2 dedos não faz nada.
- **Onde o item cai:** na célula da grade **do próprio item** que contém o ponto mirado, **encostado** na superfície mirada (chão, topo ou lado de outro item), **centrado** nas células que ocupa. A grade vertical começa no piso mirado.
- **Orientação (D-015, D-019):** porta, torreta e arame farpado giram em passos de 90° para o lado **+Z ficar virado para o jogador** (porta: maçaneta e dobradiças para o jogador; torreta: olha para longe do jogador). Para girar, o jogador se posiciona de outro lado. Não há tecla de girar.
- Mensagens rápidas (toast) quando algo é recusado.

## Ferramentas (Build, Delete, Stretch) · 2026-12-11
Pedido do usuário (referência: outro jogo, com as ferramentas na barra de itens): o modo de construção deixou de ser um botão de interface e virou **ferramentas na mochila** (`Tool`, sem `Handle`), nos slots **1, 2 e 3**: **Build**, **Delete**, **Stretch**. Funcionam por toque (tocar no slot) e por teclado (1, 2, 3).
- **Build:** equipada, mostra o menu à esquerda (categorias e itens) e o fantasma. Igual ao fluxo anterior.
- **Delete:** PC: o item sob o mouse ganha contorno vermelho e **clique esquerdo** apaga. Celular: **tocar** no item o marca, **tocar de novo no mesmo item** apaga (tocar em outro lugar cancela). **Só itens do próprio jogador** (decisão do usuário); o servidor confere o dono, a distância e o tempo entre pedidos.
- **Stretch:** clicar (PC) ou tocar (celular) em um **bloco seu** mostra um contorno e **6 bolinhas locais**, uma em cada face (vermelha = X, verde = Y, azul = Z). **Pressionar uma bolinha e arrastar** estica o bloco naquele eixo em **passos de 1 stud** (a face oposta fica parada), **ao vivo**: o bloco cresce junto com o mouse ou o dedo, **sem prévia** (pedido do usuário em 2026-12-11). **O limite é a borda da plataforma de base**: o bloco para ali (ou no primeiro obstáculo) em vez de ficar vermelho. Cada novo tamanho vai ao servidor (no máximo cerca de 14 por segundo no cliente; o servidor aceita 30 por segundo, com rajada de 15), que **valida cada passo**; o cliente só prevê, e ao soltar o bloco assume o que o servidor aceitou. Só **blocos** (categoria `Blocks`); porta, torreta, mina e arame não esticam (decisão do usuário). Mínimo 1 stud; `StretchMax = 256` é só trava de segurança.
  - **Celular (reescrito em 2026-12-11, o usuário relatou que o arrasto não funcionava; a causa exata não foi confirmada):** o toque que começa numa bolinha é "engolido" pelo `ContextActionService` (a câmera não gira) e o arrasto passa a ser seguido pelos eventos de toque do `UserInputService`, com a posição do dedo guardada por evento, **sem depender de um objeto de entrada guardado**. Se o `ContextActionService` não receber o toque, o toque na bolinha ainda inicia o arrasto e a câmera fica congelada até soltar. **Não consigo simular toque pelas minhas ferramentas: precisa do teste do usuário.**
  - A área de toque da bolinha é de 28 px (mouse) e 48 px (toque), e o tamanho aparente da bolinha é constante na tela.
- **Só se constrói em cima das plataformas de base (D-032, pedido do usuário):** `Small`, `Medium` e `Big` têm a tag **`BuildBase`**. O item (e o bloco esticado) precisa ter toda a pegada **dentro da área do topo** de uma plataforma e a base **na altura do topo ou acima** (empilhar em cima de outro item vale). Na grama das ilhas dá `Build on a base platform`. A tag fica também nas cópias de `ReplicatedStorage/BaseSizes`; só conta quem está no Workspace.

## Arquitetura e organização interna
Núcleo sem dispositivo (`BuildGrid`, `BuildState`, `BuildServer`) + dois fluxos de entrada no cliente (mouse e toque), escolhidos por `PreferredInput` ([[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]]). A técnica da grade por item está em [[02 - Construção/Grade por Item e Orientação para o Jogador]].

## Scripts, módulos e objetos

Movido para [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Scripts e Objetos]] em 2026-12-11.

## Dependências
| Depende de | Tipo | Como usa |
|---|---|---|
| Input Action System ([[06 - Código/Input Action System]]) | dura | Ações `Place` e `Toggle` |
| Modelos em `Templates` | dura | O que é colocado |

## Usado por (outros sistemas)
Nenhum ainda. Os futuros sistemas de porta, mina, arame e torreta vão agir sobre os itens colocados (a tag `Door` já vem do modelo).

## Regras e dados (nota própria)
Altura máxima (Small 24, Medium 44, Big 56), limite por item (`MaxPerPlayer`) e formato de dados da base: [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Regras e Dados]].

Formatos (slab, rampa, escada), ferramenta `Shape` e treliça: [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Formatos e Ferramenta Shape]].

Ferramenta `Move` (mover e girar itens): [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Ferramenta Mover e Girar]].

## Variáveis, atributos, tags, eventos e funções relevantes
| Nome | Onde | Descrição |
|---|---|---|
| `ItemId`, `OwnerUserId`, `BoxCenter`, `BoxSize`, `GridY` | Atributos do item em `PlacedItems` | Tipo, dono, caixa da pegada (usada para mirar) e altura onde começa a grade dele |
| `Grid`, `Oriented`, `Scale`, `Footprint` | Campos de cada item no `BuildConfig` | Grade própria; vira para o jogador; escala do modelo; pegada fixa (a porta ignora as maçanetas) |
| `BuildGrid.compute(item, proto, hitPos, normal, playerPos, gridY)` | `BuildGrid` | Devolve centro, giro, pegada e CFrame |
| `BuildGrid.validate(item, placement, character, isServer)` | `BuildGrid` | `(true)` ou `(false, motivo)` |
| `BuildState.Changed` / `BuildState.Notified` | `BuildState` | Mudança de estado / mensagem para o toast |

## Fluxo de execução
```
Cliente (a cada frame):  mouse -> raio -> alvo (ponto + normal + altura do piso) -> BuildGrid.compute -> BuildGrid.validate -> fantasma (verde/vermelho)
PC:      clique (Place) --------------------------------------------+
Celular: tap -> 2o tap na mesma célula (ou no fantasma) -------------+
                                                                     v
                        PlaceItem:FireServer(itemId, centro, giro, gridY)
                                                                     v
Servidor: tipos -> cooldown -> limites -> personagem vivo -> fromCenter -> validate (alcance com folga, alinhamento,
          espaço livre, jogador no caminho, apoio) -> clona o template, ancora, atributos, Parent por último
          -> PlaceResult(ok, mensagem)
```

## Comunicação cliente x servidor
`PlaceItem(itemId: string, center: Vector3, yawIndex: 0..3, gridY: number)`. O servidor ignora tipos errados, NaN, giro diferente de 0 em item que não gira, e refaz **toda** a conta (o cliente não manda tamanho nem pivô). `PlaceResult(ok, message)` só serve para o toast.

## Configurações e parâmetros
Tudo em `ReplicatedStorage/Build/BuildConfig`. Valores **provisórios** até P-008: `Reach = 60` (+ `ReachSlack = 12` no servidor), `WorldLimit = 1000`, (sem limite global de blocos, D-042; limite opcional por item com o campo `MaxPerPlayer`), `PlaceCooldown = 0.08`. Também: `GridOrigin = (0, 1, 0)` (X/Z da grade; Y só é o piso de reserva), `OverlapShrink = 0.2`, `SupportGrow = 0.2`, `TapDragThreshold = 12`, `TapMaxDuration = 0.6`, `StartEnabled = true`.

Itens atuais: `Wood`, `Stone`, `Glass`, `BreakableBlock` (categoria Blocks, grade 4); `Door` (Utilities, grade 4, gira, pegada 4x8x1); `TripodTurret` (Hostile, grade 4, gira); `Landmine` (Hostile, grade 2, escala 0.8); `BarbedWireBlock` (Hostile, grade 1, gira).

## Textos do jogo (em inglês)
`BUILD: ON`, `BUILD: OFF`; categorias `Blocks`, `Utilities`, `Hostile`; itens `Wood Block`, `Stone Block`, `Glass Block`, `Breakable Block`, `Door`, `Tripod Turret`, `Landmine`, `Barbed Wire`; título `<nome> - <N>x<N> grid`; mensagens: `Height limit reached`, `Limit reached for this item`, `Something is in the way`, `A player is in the way`, `Needs a surface to attach to`, `Too far away`, `Outside the build area`, `Can't build here`, `Build limit reached`, `Slow down`, `You need a character to build`.

## PC e celular
- **UI** em Scale + `UIAspectRatioConstraint` ([[03 - Interface (UI)/Regra de Ouro - Responsividade Mobile]]). Em tela estreita (retrato) o painel fica mais largo e mais alto, longe do manche e do botão de pulo.
- **Fluxos separados** por `PreferredInput`: PC usa `candidate` e o clique; toque usa `pending` e o `BuildTapDetector`. Troca de dispositivo zera tudo.
- Conferido por cálculo (painel, botões e texto em 844x390, 667x375, 1024x768, 1920x1080, 390x844 e 768x1024). **Não testado em aparelho nem no Device Emulator.**

## Limitações conhecidas
- **Não há remover bloco** (P-009). Só pelo Studio.
- **Celular não testado de verdade** (só a lógica do tap, por chamadas diretas).
- Sem gamepad.
- Pode construir em **qualquer superfície** do mapa: ainda não há área de base nem limite definitivo (P-008). As peças originais no Workspace (porta, torreta, mina, arame, blocos de teste) contam como cenário e **bloqueiam**.
- A grade X/Z parte de (0, 0). Os blocos de teste do usuário (`Wood`... em z = -32) e as bordas das plataformas `Small/Medium/Big` ficam **fora** dessa grade (2 studs de diferença), então um bloco novo ao lado deles sai deslocado.
- O item colocado em cima de outro **não herda** a grade dele, só a altura (`GridY`).
- Os itens não são salvos (Fase 5).
- A mina usa escala 0.8 (D-020, confirmada pelo usuário em 2026-12-10) e as maçanetas da porta passam 0.77 stud da pegada de 4x8x1.

## Testes, problemas e melhorias (nota própria)
Problemas e soluções, melhorias futuras e testes realizados: [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Testes e Problemas]]. **Para registrar um teste ou problema novo, escreva lá.**


## Desfazer/refazer só das próprias ações (D-236)

Usuário disse: Ctrl+Z e Ctrl+Y devem valer para blocos posicionados e apagados, e só para os do próprio jogador; se um colega constrói, o meu Ctrl+Z não apaga o bloco dele e o dele não apaga o meu.
Como funciona: o histórico continua um só por base (`BuildHistory`), mas cada ação ganhou `by` (UserId de quem fez), passado por `BuildServer` em `recordPlace`, `recordRemoved` e `recordChange`, e por `removeAll`. `stepBack` procura da mais recente para trás a primeira ação do próprio jogador (ação sem `by`, de save antigo, conta como do dono da base) e só ela vai e volta entre as listas `u` e `r`; os contadores enviados ao cliente (`mine`) também contam só as ações do jogador. Mover/esticar seguidos só se juntam se forem do mesmo jogador. `by` entra no histórico gravado junto do save (`plain`/`cleanList`).
Testado só o caminho sem colega; NÃO testado com dois jogadores. Caso de borda: se a ação de um colega mexeu no mesmo bloco, o passo pode não casar e é descartado com o aviso de histórico mudado.

## Diamante e spawns protegidos; alçapão (D-237)

Usuário disse: só o diamante, o MainSpawn (amarelo) e o MySpawn (azul) não podem ter sobreposição, nem ficar abaixo da plataforma de construção (em cima de blocos pode). O resto continua com as regras livres de D-159.
Como funciona: `BuildGrid.protectedClash(itemId, caixa, tamanho, centro, aabb, ignorar)` recusa (`ProtectedOverlap`) se a caixa encosta por dentro em outra peça quando uma das duas é protegida, e (`ProtectedOffBase`) se a protegida não passa no `isOnBase`. Chamado em `BuildGrid.validate` quando a colocação é livre (mover e girar) e em `BuildStretch.validate`. Testado: mover o diamante para dentro de um bloco e enterrado foi recusado; para lugar livre, aceito; mover um bloco para dentro do diamante, recusado; encostar, aceito.
Alçapão (substitui D-220): todos usam, mas não fecha com alguém no vão embaixo e não abre com alguém em cima (`bodyNear` com a caixa da tampa fechada); ninguém usa durante o teste. Testado: em cima não abriu; do lado abriu e fechou.

## Sobreposição livre de madeira, pedra e vidro (D-256)

`BuildConfig.OverlapFree = { Wood, Stone, Glass }` (vale para a família: rampas e escadas também). `BuildGrid.mayOverlap(item)` é usado por `BuildGrid.validate` (fantasma no cliente e decisão no servidor): esses itens não recebem mais "Something is in the way" nem "A player is in the way".
- Continua recusado: dentro do diamante ou dos spawns (D-237), sem apoio nenhum, e a peça **idêntica no mesmo lugar exato** (`hasTwin`), para um clique duplo não criar um bloco invisível dentro do outro.
- Os outros itens (Breakable Block, porta, torreta...) seguem a regra antiga.
- `BaseSerializer.findOverlaps` ignora esses pares, então o save carrega (exceção ao D-236). `BuildHistory` guarda uma lista por ponto e escolhe o bloco pelo registro completo, para o Ctrl+Z não tirar o bloco errado.
- Conferido no Edit chamando `BuildGrid.validate` como servidor (9 casos).

## Testes de D-256 (2026-12-24)

No Play, pelo servidor: Stone e Glass no mesmo lugar de um Wood e Wood em cima do próprio jogador aceitos; peça idêntica e Breakable Block recusados; desfazer tirou a peça certa; a conferência do save não acusou sobreposição. A torreta movida com o mouse no EDIT andou inteira (base e arma).

## Pulo automático desligado ao construir (D-363, 2027-01-01)

`StarterPlayerScripts/AutoJumpClient` liga `AutoJumpEnabled` só com `MatchPlaying` ou `BaseTestActive`. Testado no iPhone emulado: andando contra um bloco de 3 studs, desligado o boneco não sobe; ligado, sobe. No PC não muda nada.

Relacionados: [[00 - Guias/04 - Como Adicionar um Sistema]], [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Construção em Grid]] (referência antiga, não é este sistema)
