---
tipo: sistema
status: implementado
verificacao: parcial (PC testado por mim no Studio com mouse real e RemoteEvent; celular NÃO testado em dispositivo; o usuário ainda não validou)
criado: 2026-12-11
atualizado: 2026-12-11
resumo: Construção: tabela de scripts, módulos, remotos e objetos do sistema de construção
tags: [roblox, sistema, construção, grade, base-invaders]
---
# Construção - Scripts e Objetos

Parte de [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] (separada em 2026-12-11 para a nota principal não passar de 16 KB).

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
| `StarterGui/BuildGui` | ScreenGui (`ResetOnSpawn=false`) | Cliente | **Refeita em 2026-12-11 (D-068):** tudo criado pelo script; ver [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Interface]] |
| `StarterGui/BuildGui/BuildGuiController` | LocalScript | Cliente | Painel com miniaturas 3D, barra de ferramentas própria, aviso (D-068) |
| `Workspace/PlacedItems` | Folder | Servidor | Itens colocados (cada um com os atributos abaixo) |
| `Workspace/BuildGhost` | Folder | Cliente (local) | Fantasma; não replica |
