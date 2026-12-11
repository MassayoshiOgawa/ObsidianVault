---
tipo: técnica
status: ativo
verificacao: verificado (docs/best practices, 2026-12-10)
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox]
---
# Procedural Models

Use para construções repetíveis (escadas, cercas, prateleiras) que o usuário pode redimensionar depois.

## Como criar
1. Insira um **ProceduralModel** (não use um template com `Instance.new`).
2. Defina **Size**.
3. Aponte **Generator** para um ModuleScript que retorna:
   - `Attributes`: valores padrão.
   - `OnGenerate(params, targetContainer)`: cria as peças dentro de `targetContainer`.
4. Construa ao redor da origem usando `params.Size` e `params.Attributes`.
5. Em loops longos, chame `params:Pause()`.

## Cuidados
- Edições manuais nas peças geradas são perdidas ao regenerar.
- Verifique `GenerationError` se algo não aparecer.
- Não funciona dentro de Actors ou pacotes.

Documentação: https://create.roblox.com/docs/parts/procedural-models

Relacionados: [[02 - Construção/_Índice]]
