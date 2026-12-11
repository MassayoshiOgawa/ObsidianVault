---
tipo: técnica
status: rascunho
verificacao: não-verificado
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox]
---
# Arquitetura de Scripts

| Tipo | Onde roda | Onde colocar |
|------|-----------|--------------|
| Script | Servidor | ServerScriptService |
| LocalScript | Cliente | StarterPlayerScripts, StarterGui, personagem |
| ModuleScript | Quem fizer `require` | ReplicatedStorage (compartilhado) ou ServerScriptService |

- Código reutilizável vai em ModuleScript.
- Um sistema = uma pasta com ModuleScript principal + scripts finos de entrada.
- Evite espalhar lógica em dezenas de scripts soltos.

Relacionados: [[06 - Código/_Índice]]
