---
tipo: sistema
status: arquivado
verificacao: verificado-pelo-usuário (PC e celular, 2026-12-10)
criado: 2026-12-10
atualizado: 2026-12-10
dependências: [Input Action System, Interface de Blocos (opcional)]
tags: [roblox, sistema, construção, grid, place2]
---
> 📦 **ARQUIVADO (2026-12-10).** Este é o projeto de **testes** `Place2` (fase de estudo). **Não é o jogo Base Invaders**, que é um projeto novo e separado ([[14 - Projetos/Base Invaders/00 - Visão Geral]]). Mantido só como referência de técnicas e sistemas já testados; nada daqui vale para o Base Invaders sem o usuário pedir.

# Sistema - Construção em Grid

## Resumo
**implementado**, verificado pelo usuário em PC e celular (2026-12-10). Coloca blocos 4x4x4 numa grade estilo Minecraft, com fantasma.

> Esta nota é o **registro do sistema neste projeto** (onde estão os scripts, como se ligam). A explicação técnica detalhada (matemática da célula, `canPlace`, testes) está em [[02 - Construção/Sistema de Construção em Grid]] e não é repetida aqui.

## Objetivo e finalidade
Permitir ao jogador construir com blocos alinhados a uma grade de 4 studs: em cima, ao lado ou no chão, nunca no meio de outro bloco.

## Descrição do funcionamento
- **PC:** o fantasma (cópia do bloco a 50% de transparência, sem colisão) segue o mouse; clique coloca.
- **Celular:** tocar mostra o fantasma; tocar de novo no mesmo lugar coloca; arrastar a câmera não coloca nada.
- O servidor valida e cria o bloco.

## Arquitetura e organização interna
Núcleo sem dispositivo (`BuildGrid`, `BuildState`, `Build_Server`) + dois fluxos de entrada no cliente (PC e toque), escolhidos por `PreferredInput`. Ver [[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]].

## Scripts, módulos e objetos
| Caminho exato no Studio | Tipo | Executa em | O que faz |
|---|---|---|---|
| `ReplicatedStorage/Shared/BuildGrid` | ModuleScript (`--!strict`) | Ambos | Matemática da grade, `canPlace`, `rayCellDistance` |
| `ReplicatedStorage/Shared/BuildState` | ModuleScript | Cliente | Bloco selecionado; ponteiro sobre UI; evento `Changed` |
| `ReplicatedStorage/Shared/BuildTapDetector` | ModuleScript | Cliente | Distingue tap de arrasto (lógica pura) |
| `ReplicatedStorage/Remotes/PlaceBlock` | RemoteEvent | Ambos | `(blockName, cell)` do cliente para o servidor |
| `ReplicatedStorage/BuildInput/BuildContext` | InputContext | Cliente | Ações `Place` (Bool, botão esquerdo) e `Pointer` (ViewportPosition: mouse e toque) |
| `ReplicatedStorage/Blocks/studs`, `wield` | Part 4x4x4 | Ambos | Templates dos blocos |
| `ServerScriptService/Build_Server` | Script | Servidor | Valida e coloca o bloco |
| `StarterPlayer/StarterPlayerScripts/Build_Client` | LocalScript | Cliente | Fantasma, raio, envio do pedido, fluxo de toque |
| `Workspace/PlacedBlocks` | Folder | Servidor | Blocos colocados |

## Dependências
| Depende de | Tipo | Como usa |
|---|---|---|
| Input Action System | dura | Ações `Place` e `Pointer` ([[06 - Código/Input Action System]]) |
| [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Interface de Blocos]] | opcional | Escolhe o bloco via `BuildState.setSelected` |

## Usado por
- [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Interface de Blocos]]

## Variáveis, eventos e funções relevantes
| Nome | Onde | Descrição |
|---|---|---|
| `CELL_SIZE=4`, `REACH=60`, `MAX_CELL=300` | `BuildGrid` | Tamanho da célula, alcance, limite do mundo |
| `canPlace(cell, character, reachSlack?)` | `BuildGrid` | Retorna `(ok, motivo)`: `fora-dos-limites`, `sem-personagem`, `longe-demais`, `ocupada`, `sem-suporte`, `ok` |
| `cellFromHit`, `cellFromPosition`, `cellCFrame` | `BuildGrid` | Conversões posição ↔ célula |
| `rayCellDistance` | `BuildGrid` | Distância do raio até a caixa da célula (toque no fantasma) |
| `BuildState.Changed` | `BuildState` | Evento ao trocar de bloco |
| `GHOST_TRANSPARENCY=0.5`, `RAY_DISTANCE=500`, `TAP_DRAG_THRESHOLD=12`, `TAP_MAX_DURATION=0.6` | `Build_Client` | Parâmetros do cliente |
| Atributos `BlockType`, `Cell` | Blocos colocados | Tipo e célula do bloco |
| `targetCell` | `Build_Client` | Estado do fluxo PC |
| `pendingCell`, `tapDetector` | `Build_Client` | Estado do fluxo de toque |

## Fluxo de execução
```
PC:     Pointer → raio → célula → canPlace → fantasma ─ clique ─┐
Toque:  tap (TapDetector) → raio → célula → pendingCell → 2º tap ┤
                                                                  ▼
                                   PlaceBlock:FireServer(nome, célula)
                                                                  ▼
Servidor: valida tipos → cooldown → limite → canPlace(slack 12) → clona, ancora, Parent por último
```

## Comunicação cliente x servidor
`ReplicatedStorage/Remotes/PlaceBlock` (RemoteEvent): `(blockName: string, cell: Vector3)`. O servidor exige Vector3 finito e inteiro e nome de bloco existente.

## Configurações e parâmetros
**Não há módulo de Config.** Os valores acima estão fixos nos scripts. Servidor: cooldown 0.08 s por jogador, limite global de 5000 blocos, folga de alcance de 12 studs.

## PC e celular
Isolados por `isTouchMode()` (`PreferredInput == Touch`) com guardas em cada handler. Detalhes e armadilhas: [[12 - Boas Práticas/Mobile - Input por Toque em Sistemas Interativos]].

## Limitações conhecidas
- Só remove blocos por Studio; não há ação de remover para o jogador.
- Fantasma só some quando a célula é inválida (não fica vermelho).
- Blocos podem atravessar a base do spawn (só blocos e personagens contam como ocupação).
- Gamepad não implementado.
- Valores fixos nos scripts.

## Problemas e soluções
| Problema | Causa | Solução |
|---|---|---|
| Fantasma aparecia longe do toque no celular | `ViewportPointToRay` usado com posição de toque | `ScreenPointToRay` com `InputObject.Position` |
| Tocar no fantasma movia o fantasma em vez de confirmar | Fantasma tem `CanQuery=false`, raio passa por ele | `rayCellDistance` verifica se o raio acerta a caixa do fantasma antes do mundo |
| `require` no `execute_luau` não via o estado real | Cria outra instância do módulo | Testar por comportamento (UI, resultado) |

## Melhorias futuras
Ver [[99 - Arquivo/Place2 (fase de testes)/Ideias/Ideias]] (I-003 a I-006).

## Testes realizados
- Servidor via `FireServer`: aceitou chão, em cima, ao lado; recusou duplicado, flutuando, quina, não inteiro, nome inválido, longe demais.
- PC com mouse real (`user_mouse_input`): fantasma alinhado, clique colocou no lugar; clique na UI não coloca.
- `BuildTapDetector` e `rayCellDistance`: testes unitários por chamada direta.
- Celular: testado pelo **usuário**; eu não consegui ativar o simulador por script.
- Não reconferido no Studio depois de 2026-12-10 (Studio fechado ao escrever esta nota).

Relacionados: [[02 - Construção/Sistema de Construção em Grid]], [[99 - Arquivo/Place2 (fase de testes)/02 - Arquitetura]]
