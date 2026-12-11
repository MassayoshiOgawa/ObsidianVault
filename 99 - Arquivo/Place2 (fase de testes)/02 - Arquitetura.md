---
tipo: sistema
status: arquivado
verificacao: verificado-no-Studio (2026-12-10); Studio fechado depois, não reconferido
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox, arquitetura, place2]
---
> 📦 **ARQUIVADO (2026-12-10).** Este é o projeto de **testes** `Place2` (fase de estudo). **Não é o jogo Base Invaders**, que é um projeto novo e separado ([[14 - Projetos/Base Invaders/00 - Visão Geral]]). Mantido só como referência de técnicas e sistemas já testados; nada daqui vale para o Base Invaders sem o usuário pedir.

# Arquitetura · Place2 (testes)

Mapa de como o lugar está organizado no Studio e quem fala com quem. Detalhe de cada sistema: [[99 - Arquivo/Place2 (fase de testes)/Sistemas/_Índice dos Sistemas]].

## Mapa do Studio
```
Workspace
├─ Baseplate (topo em y=0), SpawnLocation (12x1x12)
├─ Dummy ×2 (R6, tag CombatDummy)        ← alvos do combate
├─ PlacedBlocks (Folder)                  ← blocos colocados (Grid)
└─ Hitboxes (Folder, criada em runtime)   ← caixas visíveis (Combate)

ReplicatedStorage
├─ Blocks/  studs, wield                  ← templates dos blocos (Grid)
├─ Shared/  BuildGrid, BuildState, BuildTapDetector
├─ Remotes/ PlaceBlock (RemoteEvent)
├─ BuildInput/ BuildContext (InputContext: Place, Pointer)
└─ Combat/
   ├─ CombatConfig (ModuleScript)         ← todas as configs do combate
   └─ Animations/ Punch1, Punch2 (KeyframeSequence)

ServerScriptService
├─ Build_Server (Script)
└─ Combat/ CombatServer, PunchService, Hitbox, Ragdoll

StarterPlayer
├─ StarterPlayerScripts/ Build_Client (LocalScript)
└─ StarterCharacter (Model R6)

StarterGui
└─ BuildGui (ScreenGui) + Build_GuiController

StarterPack
└─ Punch (Tool, tag CombatTool)
```
Lista de scripts por sistema com função: nas notas de cada sistema.

## Divisão cliente x servidor
| Camada | Responsabilidade | Exemplos |
|---|---|---|
| Servidor | Valida e decide (colocação, dano, combo, ragdoll) | `Build_Server`, `Combat/*` |
| Cliente | Mostra (fantasma, UI) e envia intenção | `Build_Client`, `Build_GuiController` |
| Compartilhado | Regras puras usadas pelos dois lados | `Shared/BuildGrid` |

O combate não tem script de cliente: `Tool.Activated` dispara no servidor.

## Infraestrutura global
- **Personagens R6 para todos:** `StarterPlayer/StarterCharacter` (R6) substitui o personagem padrão. Além disso, o ideal é marcar R6 em Game Settings > Avatar ao publicar (não é alterável por script).
- **Tags (CollectionService):** `CombatTool`, `CombatDummy`. Nomes definidos em `CombatConfig.Tags`.
- **Input:** Grid usa o Input Action System ([[06 - Código/Input Action System]]); Combate usa `Tool.Activated`.
- **Autoridade:** `Workspace.AuthorityMode = Automatic`; o jogo não usa Server Authority.
- **Dispositivos:** chave única `PreferredInput` no Grid ([[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]]).

## Dependências entre sistemas
Ver tabela em [[99 - Arquivo/Place2 (fase de testes)/Sistemas/_Índice dos Sistemas]]. Resumo: Interface de Blocos depende do Grid (`BuildState`, `ReplicatedStorage/Blocks`); Combate é independente.

## Convenções
[[00 - Guias/07 - Convenções de Código]]

## Pontos de atenção
- Não há pasta de projeto Rojo/Git: o código só existe no lugar do Studio.
- Nomes de scripts do Grid (`Build_*`) e do Combate (`CombatServer`...) seguem convenções diferentes (ver o guia 07).
