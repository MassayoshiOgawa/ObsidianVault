---
tipo: técnica
seção: construção
tags: [roblox, construção, grid, input-action-system, servidor]
status: ativo
verificado-em: 2026-12-10
verificacao: verificado-no-studio
criado: 2026-12-10
atualizado: 2026-12-10
---
# Sistema de Construção em Grid (estilo Minecraft)

Colocar blocos 4x4x4 em uma grade, com um **fantasma** (cópia a 50% de transparência) mostrando onde o bloco vai cair. Testado no Studio: funciona.

## Resultado
- Blocos só entram em células inteiras da grade: em cima, ao lado ou no chão. Nunca no meio de outro.
- O fantasma segue o mouse, não tem colisão e some quando a célula é inválida.
- O servidor decide tudo. O cliente só pede "qual bloco, qual célula".

## Estrutura
| Onde | O que |
|------|-------|
| `ReplicatedStorage/Blocks` | Templates dos blocos (Parts 4x4x4). Novo bloco = nova Part aqui, e o botão da UI aparece sozinho |
| `ReplicatedStorage/Shared/BuildGrid` | Matemática da grade e `canPlace` (usado por cliente e servidor) |
| `ReplicatedStorage/Shared/BuildState` | Estado do cliente: bloco selecionado e se o ponteiro está sobre a UI |
| `ReplicatedStorage/Shared/BuildTapDetector` | Separa tap de arrasto no celular (lógica pura, testável) |
| `ReplicatedStorage/Remotes/PlaceBlock` | RemoteEvent `(blockName, cell)` |
| `ReplicatedStorage/BuildInput/BuildContext` | InputContext com as ações `Place` e `Pointer` |
| `ServerScriptService/Build_Server` | Valida e coloca o bloco |
| `StarterPlayerScripts/Build_Client` | Fantasma e envio do pedido |
| `StarterGui/BuildGui` | UI (ver [[03 - Interface (UI)/Padrão - Painel Preto e Branco]]) |
| `Workspace/PlacedBlocks` | Blocos colocados |

Os templates ficam em `ReplicatedStorage` (e não em `ServerStorage`) porque o cliente precisa deles para criar o fantasma.

## Ideias principais

**1. Célula a partir do raio.** O mouse lança um raio. A célula-alvo é a que está logo à frente da face atingida, então vale para chão, topo e lados:
```lua
cell = floor((hitPosition + normal * 0.01) / 4)   -- por eixo
center = (cell + 0.5) * 4                          -- faces sempre em múltiplos de 4
```

**2. `canPlace(cell, character)`** (mesma função no cliente e no servidor):
1. Dentro dos limites e do alcance (servidor soma uma folga por causa de latência).
2. Célula livre: só **blocos colocados e personagens** contam como ocupação (`GetPartBoundsInBox` com filtro Include, caixa 0.2 menor que a célula). Cenário não bloqueia.
3. Suporte: uma fatia fina em cada uma das **6 faces** precisa tocar algo (exceto personagens). Assim blocos que só encostam na quina são recusados e nada fica flutuando.

**3. Fantasma.** Clone do template com `Transparency = 0.5`, `CanCollide = false`, `CanQuery = false`, `CanTouch = false`, `Anchored = true`. `CanQuery = false` faz o raio e as consultas ignorarem o fantasma.

**4. Servidor.** Valida tipo e valor dos argumentos (Vector3 finito e inteiro, nome existente), cooldown por jogador, limite global de blocos, depois `canPlace`. Só então clona, ancora e define `Parent` por último.

**5. Clique na UI não constrói.** `MouseEnter` e `MouseLeave` do painel marcam `BuildState.pointerOverUI`. Com isso, o fantasma some e o clique é ignorado.

## Mobile (toque)
Fluxo diferente do mouse, escolhido por `PreferredInput`:
1. Tocar numa célula mostra o fantasma ali.
2. Tocar de novo na mesma célula (ou no próprio fantasma) coloca o bloco.
3. Arrastar a câmera ou usar 2 dedos não coloca nada e não move o fantasma.
4. Tocar em outro ponto move o fantasma. Tocar em lugar inválido cancela.
5. Trocar de bloco pela UI mantém a célula escolhida.

Módulo `Shared/BuildTapDetector` (lógica pura de tap x arrasto) e `BuildGrid.rayCellDistance` (toque acertou o fantasma). Detalhes e checklist em [[12 - Boas Práticas/Mobile - Input por Toque em Sistemas Interativos]]. Como PC e mobile ficam isolados no mesmo sistema: [[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]]. Confirmado pelo usuário em mobile e PC.

Desktop usa a ação `Pointer` (ViewportPosition) com `ViewportPointToRay`. Toque usa `InputObject.Position` com `ScreenPointToRay`.

## Input Action System (fluxo de mouse)
- `Place` (Bool): `KeyCode.MouseLeftButton`.
- `Pointer` (ViewportPosition): `KeyCode.MousePosition` e `KeyCode.Touch`.
- Use `Pressed` para o clique e `GetState()` para a posição.
- No celular o clique do mouse é ignorado; quem decide é o tap (ver abaixo).

## Como testei sem mexer no mouse
Com o Studio MCP:
- `execute_luau` no Client disparando `PlaceBlock:FireServer(nome, cell)` para casos válidos e inválidos (duplicado, flutuando, quina, não inteiro, longe).
- `user_mouse_input` movendo o mouse e clicando no viewport para ver o fantasma e a colocação reais.

## Pegadinhas
- `require` de um módulo dentro do `execute_luau` cria **outra instância** do módulo. O estado do cliente real (ex.: bloco selecionado) aparece como `nil` ali. Consulte o estado pela UI ou pelo comportamento.
- Scripts não conseguem ler nem ligar `Workspace.PlayerScriptsUseInputActionSystem`. Peça ao usuário para ligar nas Properties.
- A base do spawn tem 1 stud de altura: blocos a atravessam. Se não quiser isso, faça cenário também contar como ocupação.

## Próximos passos possíveis
- Remover bloco (clique direito).
- Atalhos de teclado para trocar de bloco.
- Fantasma vermelho quando inválido (hoje ele só some).
- Muitos blocos: trocar a linha de botões por ScrollingFrame.

Relacionados: [[06 - Código/Input Action System]], [[06 - Código/Rede (RemoteEvents)]], [[12 - Boas Práticas/Segurança e Anti-Exploit]]