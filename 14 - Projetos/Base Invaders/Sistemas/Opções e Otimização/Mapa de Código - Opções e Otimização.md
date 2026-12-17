---
tipo: referência
status: ativo
verificacao: n/a
criado: 2026-12-17
atualizado: 2026-12-17
resumo: Scripts da otimização automática (OptimizerClient e módulos) e das opções do jogador (PlayerSettings, PlayerSettingsServer), desde 2026-12-17.
tags: [roblox, referencia, base-invaders]
---
# Mapa de Código - Opções e Otimização

Área criada em 2026-12-17 (D-210 e D-212). Notas do sistema: [[Sistema - Otimização Automática]] e [[Sistema - Opções do Jogador]].

| Caminho | Tipo | Onde roda | O que faz |
|---|---|---|---|
| `ReplicatedStorage/Settings/PlayerSettings` | ModuleScript |  | Definição das opções do jogador (Optimization, MobileBuild): padrões, valores permitidos, get, step e valid. |
| `StarterPlayer/StarterPlayerScripts/OptimizerClient` | LocalScript |  | Controlador da otimização automática: carrega os módulos, nível adaptativo por fps, liga e desliga pela opção, atributo OptimizerStats (D-210). |
| `ReplicatedStorage/Optimization/OptimizerConfig` | ModuleScript |  | Todos os números da otimização: módulos ligados, nível adaptativo, pastas e distâncias do cenário, efeitos distantes. |
| `ReplicatedStorage/Optimization/Modules/DecorationCulling` | ModuleScript |  | Módulo: cenário (árvores, arbustos, Vitrine) fora da vista ou longe não é desenhado (LocalTransparencyModifier), com orçamento por quadro. |
| `ReplicatedStorage/Optimization/Modules/FarEffects` | ModuleScript |  | Módulo: partículas, feixes, rastros, fogo e luzes longe da câmera ficam desligados nesta tela (nunca em PlacedItems nem personagens). |
| `ServerScriptService/PlayerSettingsServer` | Script |  | Opções do jogador: valida SetSetting, grava os atributos Setting<Nome> e salva no DataStore PlayerSettings_v1 só fora do Studio (D-212). Separado do SettingsServer (BACK TO LOBBY). |

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
