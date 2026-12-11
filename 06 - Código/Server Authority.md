---
tipo: técnica
status: ativo
verificacao: verificado (docs/best practices, 2026-12-10)
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox]
---
# Server Authority

Modo em que o servidor roda a simulação e o cliente prevê o movimento e reconcilia.

- Protege contra speed hack, fly e teleporte em personagens padrão.
- Substitui `SetNetworkOwner` para anti-cheat e checagens de velocidade no servidor.
- Lógica de jogo em um ModuleScript em ReplicatedStorage, usado por Script e LocalScript via `RunService:BindToSimulation`.
- Estado em atributos; inputs via InputAction.
- Peça ao usuário para ativar `Workspace.AuthorityMode = Server` nas Properties (não é possível via script).

Ver `get_best_practices` (Server Authority).

Relacionados: [[06 - Código/_Índice]]
