---
tipo: índice
status: ativo
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox]
---
# 06 · Código (Luau)

Arquitetura, rede, dados e padrões de código.

## Notas
- [[06 - Código/Arquitetura de Scripts]]
- [[06 - Código/Padrões Luau]]
- [[06 - Código/Rede (RemoteEvents)]]
- [[06 - Código/Dados (DataStore)]]
- [[06 - Código/Server Authority]]
- [[06 - Código/Input Action System]]
- [[06 - Código/Sistema de Combate - Arquitetura Base]]
- [[06 - Código/Ferramentas (Selene e Luau-LSP)]]

## Pastas
- [[06 - Código/Snippets/_Índice|Snippets]]: trechos reutilizáveis já testados.

## Regras de ouro
1. Lógica crítica sempre no servidor.
2. O cliente só mostra e envia intenções.
3. Valide tudo o que chega por RemoteEvent.
4. Use `task.wait`, `task.spawn`, `task.delay` no lugar de `wait`, `spawn`, `delay`.