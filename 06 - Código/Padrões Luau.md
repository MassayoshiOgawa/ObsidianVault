---
tipo: técnica
status: rascunho
verificacao: não-verificado
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox]
---
# Padrões Luau

- Tipagem: use tipos (`--!strict`) em módulos importantes.
- Nomes: `PascalCase` para módulos e classes, `camelCase` para variáveis e funções.
- Constantes em `UPPER_SNAKE_CASE`.
- Evite variáveis globais. Use `local`.
- Trate erros de `pcall` e de chamadas de rede.
- Não faça `while true do` sem `task.wait()`.
- Lint: Selene; LSP: luau-lsp (ver [[06 - Código/Ferramentas (Selene e Luau-LSP)]]).