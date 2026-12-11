---
tipo: técnica
status: rascunho
verificacao: não-verificado
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox]
---
# Dados (DataStore)

- Use `pcall` em toda leitura e escrita.
- Salve ao sair (`PlayerRemoving`) e em intervalos, e também em `game:BindToClose`.
- Use `UserId` nas chaves (importante para remoção de dados por LGPD/GDPR).
- Não salve tudo a cada frame: agrupe e limite as escritas.
- Ao alterar o formato de dados, mantenha versionamento.

Relacionados: [[06 - Código/_Índice]]
