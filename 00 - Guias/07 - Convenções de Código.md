---
tipo: guia
status: ativo
verificacao: parcial (itens "observado" vêm do projeto; itens "recomendado" são decisões de padrão)
criado: 2026-12-10
atualizado: 2026-12-10
resumo: Convenções de código Luau do projeto: nomes, módulos, configurações
tags: [vault, guia, código, convenções]
---
# 07 · Convenções de código

Padrões para scripts do projeto. **Observado** = já é assim no projeto. **Recomendado** = padrão para sistemas novos.

## Onde cada coisa fica no Studio
| Tipo | Local | Status |
|---|---|---|
| Lógica de servidor | `ServerScriptService/<Sistema>/` (um Script de entrada + ModuleScripts) | observado (Combate) |
| Lógica de cliente persistente | `StarterPlayer/StarterPlayerScripts/` | observado (Grid) |
| Código compartilhado | `ReplicatedStorage/Shared/` (genérico) ou `ReplicatedStorage/<Sistema>/` (do sistema) | observado |
| **Configuração do sistema** | `ReplicatedStorage/<Sistema>/<Sistema>Config` (ModuleScript, só valores) | observado (Combate); recomendado para todos |
| Templates de objetos (blocos, armas) | `ReplicatedStorage/<Pasta>` quando o cliente precisa deles | observado |
| RemoteEvents | `ReplicatedStorage/Remotes/` | observado (Grid) |
| UI | `StarterGui/<Nome>Gui` com o LocalScript controlador dentro | observado |
| Objetos criados em runtime | Pasta em `Workspace` (`PlacedBlocks`, `Hitboxes`) | observado |

## Nomes
- **Observado:** o Grid usa `Build_Server`, `Build_Client`, `Build_GuiController`; o Combate usa `CombatServer`, `PunchService`.
- **Recomendado para novos sistemas:** PascalCase sem sublinhado: `<Sistema>Server`, `<Sistema>Client`, `<Sistema>Config`, `<Funcao>Service` (módulo de regra).
- Não renomeie scripts antigos sem o usuário pedir (quebra referências). Os nomes atuais ficam documentados na nota do sistema.

## Estilo Luau
- `game:GetService("X")` no topo. `task.wait/spawn/delay/defer` (nunca `wait`, `spawn`, `delay`).
- Definir `Parent` **por último** ao criar Instances.
- Guardar e desconectar conexões que pertencem a um objeto; `:Once` para uso único.
- Tipagem: `--!strict` nos módulos de lógica compartilhada (observado em `BuildGrid`); anotar tipos em funções públicas.
- Cada script começa com um comentário de bloco: nome, local, o que faz.
- Valores ajustáveis nunca ficam espalhados no código: vão para o `Config`. Constantes técnicas internas ficam no topo do script.
- `pcall` para APIs que podem falhar (carregamento, registro de animação).
- Detalhes gerais: [[06 - Código/Padrões Luau]], [[06 - Código/Arquitetura de Scripts]].

## Rede e segurança
- O servidor valida tudo que vem do cliente (tipo, faixa, cooldown, alcance).
- Quando possível, prefira eventos que já existem e rodam no servidor (ex.: `Tool.Activated`) a criar RemoteEvents.
- Regras: [[06 - Código/Rede (RemoteEvents)]], [[06 - Código/Server Authority]], [[12 - Boas Práticas/Segurança e Anti-Exploit]].

## Idioma
- Todo texto que o jogador vê é em **inglês**, sem exceção: [[12 - Boas Práticas/Idioma dos Jogos (Tudo em Inglês)]].

## Dispositivos
- Todo sistema interativo funciona em PC e celular. Chave única `PreferredInput`, guardas de modo nos handlers, estado separado por fluxo: [[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]].

## UI
- Regra obrigatória: [[03 - Interface (UI)/Regra de Ouro - Responsividade Mobile]]. Padrão visual atual: [[03 - Interface (UI)/Padrão - Painel Preto e Branco]].

## Personagens e animação
- Rig R6 para todos. Animações publicadas; ids no `Config`. Marcadores (`Hit`) disparam eventos de gameplay: [[05 - Animação/Animações de Combate (KeyframeSequence, IDs e Marcadores)]].

## Tags
- Marque objetos que um sistema controla com `CollectionService` (`CombatTool`, `CombatDummy`) e centralize os nomes das tags no `Config`.

## Testes
- Testar em Play (servidor + cliente) e ler o console. Quando possível, testar sem input manual com `execute_luau` (ver nota do sistema de combate).
- Lógica pura (como detecção de tap) em módulo separado e testável por chamadas diretas.
