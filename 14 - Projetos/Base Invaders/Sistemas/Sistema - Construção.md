---
tipo: sistema
status: implementado
verificacao: parcial (PC testado por mim no Studio com mouse real e RemoteEvent; celular NÃO testado em dispositivo; o usuário ainda não validou)
criado: 2026-12-10
atualizado: 2026-12-11
dependências: [Input Action System]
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
| Caminho exato no Studio | Tipo | Executa em | O que faz |
|---|---|---|---|
| `ReplicatedStorage/Build/BuildConfig` | ModuleScript | Ambos | Só valores: grade, limites, categorias, itens, mensagens (inglês) |
| `ReplicatedStorage/Build/BuildGrid` | ModuleScript (`--!strict`) | Ambos | Mede o item, calcula a célula, orientação, validação (`compute`, `validate`, `isAligned`, `faceOfBox`, `rayBoxDistance`) |
| `ReplicatedStorage/Build/BuildState` | ModuleScript | Cliente | Modo ligado, categoria e item escolhidos, ponteiro sobre a UI, eventos `Changed` e `Notified` |
| `ReplicatedStorage/Build/BuildTapDetector` | ModuleScript | Cliente | Lógica pura: toque curto (tap) x arrastar x 2 dedos |
| `ReplicatedStorage/Build/Templates/<Id>` | Part / Model | Ambos | Modelos dos itens: `Wood`, `Stone`, `Glass`, `BreakableBlock`, `Door`, `TripodTurret`, `Landmine`, `BarbedWireBlock` (cópias dos modelos do Workspace) |
| `ReplicatedStorage/Build/Remotes/PlaceItem` | RemoteEvent | Ambos | Cliente → servidor: `(itemId, center, yawIndex, gridY)` |
| `ReplicatedStorage/Build/Remotes/PlaceResult` | RemoteEvent | Ambos | Servidor → cliente: `(ok, mensagem)` |
| `ReplicatedStorage/Build/BuildStretch` | ModuleScript (`--!strict`) | Ambos | Regras do esticar: `compute` (caixa nova), `clampLength`, `validate` (base, alcance, espaço livre, apoio), `distanceToBox` |
| `ReplicatedStorage/Build/BuildPick` | ModuleScript (`--!strict`) | Cliente | "Qual item está sob este ponto da tela?" (`itemAt`, `rayAt`), para Delete e Stretch |
| `ReplicatedStorage/Build/Remotes/RemoveItem` | RemoteEvent | Ambos | Cliente → servidor: `(item)` |
| `ReplicatedStorage/Build/Remotes/StretchItem` | RemoteEvent | Ambos | Cliente → servidor: `(item, eixo 1..3, sinal ±1, comprimento inteiro)` |
| `StarterPack/Build`, `StarterPack/Delete`, `StarterPack/Stretch` | Tool (sem Handle, atributo `BuildTool`) | Cliente | As 3 ferramentas na mochila |
| `StarterPlayer/StarterPlayerScripts/DeleteClient` | LocalScript | Cliente | Contorno vermelho, clique e dois toques para apagar |
| `StarterPlayer/StarterPlayerScripts/StretchClient` | LocalScript | Cliente | Seleção, 6 bolinhas (`SphereHandleAdornment`), arrasto ao vivo com limite na base, envio dos passos |
| `ReplicatedStorage/Build/BuildInput/BuildContext` | InputContext | Cliente | Ação `Place` (botão esquerdo do mouse). A ação `Toggle` (tecla B) foi removida em 2026-12-11 |
| `ServerScriptService/BuildServer` | Script | Servidor | Valida o pedido e cria o item |
| `StarterPlayer/StarterPlayerScripts/BuildClient` | LocalScript | Cliente | Fantasma, mira, envio do pedido, fluxo de mouse e de toque, e detecta qual ferramenta está equipada |
| `StarterGui/BuildGui` | ScreenGui (`ResetOnSpawn=false`) | Cliente | `Panel`, `ToggleButton`, `Toast` e dois modelos de botão, tudo em Scale |
| `StarterGui/BuildGui/BuildGuiController` | LocalScript | Cliente | Gera os botões de categoria e de item, liga/desliga, toast, composição retrato x paisagem |
| `Workspace/PlacedItems` | Folder | Servidor | Itens colocados (cada um com os atributos abaixo) |
| `Workspace/BuildGhost` | Folder | Cliente (local) | Fantasma; não replica |

## Dependências
| Depende de | Tipo | Como usa |
|---|---|---|
| Input Action System ([[06 - Código/Input Action System]]) | dura | Ações `Place` e `Toggle` |
| Modelos em `Templates` | dura | O que é colocado |

## Usado por (outros sistemas)
Nenhum ainda. Os futuros sistemas de porta, mina, arame e torreta vão agir sobre os itens colocados (a tag `Door` já vem do modelo).

## Formato de dados da base (decidido em 2026-12-11, D-037; ainda **não implementado**)
Requisito do usuário: **salvar e carregar de forma completamente idêntica**; o formato foi escolha minha. Base para a Fase 5 (salvar) e a Fase 7 (carregar no servidor de ataque).
| Campo | Conteúdo | Observação |
|---|---|---|
| `v` | número da versão do formato | permite migrar saves antigos |
| `id` | `ItemId` (ex.: `WoodBlock`) | se o item deixar de existir, o carregador pula e avisa |
| `pos` | posição **relativa ao centro da plataforma** (x, y, z) | assim a base carrega em qualquer servidor e em qualquer plataforma |
| `yaw` | giro 0 a 3 | |
| `gy` | `GridY` | |
| `size` | tamanho exato, só para blocos esticados (`BoxSize`) | o centro (`BoxCenter`) sai de `pos` e `size` |
| `state` | estado do item (porta aberta/trancada etc.) | campo reservado; Fase 2 |
| `look` | cor e material | campo reservado; ferramenta de pincel (I-021) |
Regras: números **exatos, sem arredondar** (o esticar pode sair da grade de 4); ordem estável (para comparar saves); o dono é **o dono do save**, não vai no item; ao carregar, o servidor **recria os itens sem passar pela validação de colocação** (que pode mudar com o tempo), só checando o **formato** e a **altura/plataforma** do que estiver salvo. Isso depende de P-012 (altura máxima).
**A decidir ao implementar:** os limites técnicos do código (`500` itens por jogador e `3000` no total, provisórios, D-022) **entram em conflito com "sem limite de blocos" (D-036)**; sugestão minha: manter só um teto **técnico escondido** contra exploit e travamento, bem alto, e não mostrá-lo ao jogador. Perguntar ao usuário antes.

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
Tudo em `ReplicatedStorage/Build/BuildConfig`. Valores **provisórios** até P-008: `Reach = 60` (+ `ReachSlack = 12` no servidor), `WorldLimit = 1000`, `MaxPerPlayer = 500`, `MaxTotal = 3000`, `PlaceCooldown = 0.08`. Também: `GridOrigin = (0, 1, 0)` (X/Z da grade; Y só é o piso de reserva), `OverlapShrink = 0.2`, `SupportGrow = 0.2`, `TapDragThreshold = 12`, `TapMaxDuration = 0.6`, `StartEnabled = true`.

Itens atuais: `Wood`, `Stone`, `Glass`, `BreakableBlock` (categoria Blocks, grade 4); `Door` (Utilities, grade 4, gira, pegada 4x8x1); `TripodTurret` (Hostile, grade 4, gira); `Landmine` (Hostile, grade 2, escala 0.8); `BarbedWireBlock` (Hostile, grade 1, gira).

## Textos do jogo (em inglês)
`BUILD: ON`, `BUILD: OFF`; categorias `Blocks`, `Utilities`, `Hostile`; itens `Wood Block`, `Stone Block`, `Glass Block`, `Breakable Block`, `Door`, `Tripod Turret`, `Landmine`, `Barbed Wire`; título `<nome> - <N>x<N> grid`; mensagens: `Something is in the way`, `A player is in the way`, `Needs a surface to attach to`, `Too far away`, `Outside the build area`, `Can't build here`, `Build limit reached`, `Slow down`, `You need a character to build`.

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

## Problemas e soluções
| Problema | Causa | Solução |
|---|---|---|
| Botões de categoria e de item com tamanho 0 | `Size = (0, 1)` + `UIAspectRatioConstraint` não calcula a largura | `Size` com Scale nos dois eixos (0.3x1 e 0.25x1); a constraint só limita |
| Mina "deitada" na medida | O pivô do `Landmine` está girado 90° em Z | Medir em eixos do **mundo** e guardar `pivotOffset = CFrame(centro):ToObjectSpace(pivô)` |
| Porta medida com 2.54 de profundidade | Maçanetas saem de cada lado | `Footprint = 4x8x1` no `BuildConfig` |
| Clique no painel construía no mundo | O Input Action não sabe se o ponteiro está sobre a UI | `MouseEnter/MouseLeave` em `Panel` e `ToggleButton` -> `BuildState.setPointerOverUI` |

## Melhorias futuras
Remover bloco, formatos de bloco (I-017), gamepad, miniatura do item no botão, área de base e limite (P-008), salvar a base (Fase 5). Ideias: [[14 - Projetos/Base Invaders/Ideias/Ideias]] (I-002, I-008, I-019).

## Testes realizados
**Por mim, no Studio (PC):** botões de categoria e de item com tamanhos certos; troca de item e de categoria por clique real; clicar na UI **não** constrói; `BUILD: OFF` e tecla `B`; fantasma verde seguindo o mouse; **clique real** colocou bloco e mina (em cima de um bloco, grade 2); a porta virou para o jogador (giro de 90° quando o jogador está no lado +X); pelo RemoteEvent o servidor aceitou os 8 itens e **recusou**: duplicado (`Something is in the way`), flutuando (`Needs a surface...`), fora da grade, longe demais (`Too far away`), jogador no caminho, tipos inválidos, NaN e giro inválido; todas as peças colocadas ficam **ancoradas** (0 desancoradas); `BuildTapDetector` com 9 testes diretos (tap, arrasto, arrasto e volta, toque longo, pinça, cancelar). Console sem erros de script.
**Não testado:** celular em aparelho ou Device Emulator; vários jogadores ao mesmo tempo; z-fighting visual entre peças colocadas; o usuário ainda não validou.

**Ferramentas e base (2026-12-11), por mim no Play (PC, Studio):** mochila com Build, Delete e Stretch; equipar Build mostra o menu e guardar esconde; construir **na plataforma** funciona, **na grama** e **com metade para fora da borda** são recusados com `Build on a base platform`; esticar (Z+ até 7, X- até 30, Y reduzido a 3, Z até 32 chegando na borda da base), tamanho 33, comprimento 2.5 e eixo 4 recusados, crescer **por cima da borda** recusado, crescer **para dentro do vizinho** recusado (`Something is in the way`); item de **outro dono** não apaga nem estica (`That isn't yours`); item que não é bloco não estica; apagar o próprio funciona. **Com mouse de verdade** (entrada simulada): clicar no bloco mostrou o contorno e as 6 bolinhas, arrastar a bolinha mostrou a prévia verde de 4x4x7 e soltar fez o servidor aplicar 4x4x7; com Delete, o contorno vermelho marcou só o bloco e o clique apagou. Console sem erros. Corrigido no teste: um `Highlight` sem alvo marcava o mundo todo de vermelho.
**Não testado nesta rodada:** **celular** (toque, bolinhas sob o dedo, câmera parada durante o arrasto) em aparelho ou emulador; dois jogadores ao mesmo tempo; o usuário ainda não viu.

**Ajuste do menu (2026-12-11, segunda captura do usuário no celular): posição Y de 0,5 para 0,4 porque no meio ainda ficava baixo; não verificado visualmente em aparelho.**

**Rodada de 2026-12-11 (depois do teste do usuário no celular), por mim no Play com mouse simulado:** com o botão ainda apertado o bloco já estava com 13 studs, no cliente e no servidor, e **não existe mais peça de prévia**; arrastando muito além da borda da base o bloco parou em 60 studs (borda da base em x = -48) no cliente e no servidor; arrastar de volta encolheu para 7 com a face oposta parada em x = -108. Console sem erros.
**Não verificado:** o arrasto por **toque** (corrigido às cegas, ver acima) e o menu centralizado em aparelho ou emulador; parar no **primeiro obstáculo** (a mesma busca binária cobre, mas só testei a borda da base).

Relacionados: [[00 - Guias/04 - Como Adicionar um Sistema]], [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Construção em Grid]] (referência antiga, não é este sistema)
