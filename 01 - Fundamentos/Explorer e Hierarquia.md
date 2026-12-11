---
tipo: técnica
status: rascunho
verificacao: não-verificado
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox]
---
# Explorer e Hierarquia

Serviços principais e para que servem:

| Serviço | Uso |
|---------|-----|
| Workspace | Mundo 3D visível e físico |
| ReplicatedStorage | Assets e módulos compartilhados entre servidor e cliente |
| ServerScriptService | Scripts do servidor |
| ServerStorage | Assets que o cliente não deve ver |
| StarterGui | UI copiada para o PlayerGui |
| StarterPlayer | Scripts e configurações do personagem |
| ReplicatedFirst | Carregamento inicial de telas |

Regra geral: o que o cliente não pode ver fica em ServerStorage ou ServerScriptService.

Relacionados: [[01 - Fundamentos/_Índice]]
