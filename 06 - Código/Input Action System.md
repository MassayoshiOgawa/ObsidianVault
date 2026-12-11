---
tipo: técnica
status: ativo
verificacao: verificado (docs/best practices, 2026-12-10)
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox]
---
# Input Action System

Substitui `ContextActionService:BindAction` e `UserInputService.InputBegan` em ações de gameplay.

- Crie **InputContext** em ReplicatedStorage.
- Cada **InputAction** tem um **InputBinding** por dispositivo (teclado, gamepad, toque).
- Trate `Pressed` ou `StateChanged` em um LocalScript; use `GetState()` para analógicos.
- Para sobrescrever controles padrão ou bloquear teclas em menus, use um InputContext de Priority maior com Sink.
- Peça ao usuário para ativar `Workspace.PlayerScriptsUseInputActionSystem`.
- Evite `InputAction:Fire()` (deprecated).

## Bindings usados e verificados (2026-12-10)
- Clique do mouse: ação `Bool` com `KeyCode.MouseLeftButton`.
- Posição do ponteiro: ação `ViewportPosition` com `KeyCode.MousePosition` (e `KeyCode.Touch` para toque). `GetState()` devolve um `Vector2` em coordenadas de viewport, compatível com `Camera:ViewportPointToRay`.
- `Pressed` dispara no clique. Antes de qualquer movimento, a posição vem como `(-1, -1)`.
- Exemplo completo: [[02 - Construção/Sistema de Construção em Grid]].