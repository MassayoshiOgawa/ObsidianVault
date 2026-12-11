---
tipo: técnica
status: rascunho
verificacao: não-verificado
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox]
---
# Controle, Gamepad e Mobile

- Detecte o dispositivo com `UserInputService.PreferredInput`, não com `TouchEnabled`.
- Use ícones e textos de tecla via `GetStringForKeyCode` / `GetImageForKeyCode`.
- Para gamepad, garanta **seleção de foco** (GuiObjectSelection) nos botões.
- Botões precisam de área de toque grande (mínimo confortável em celular).
- Ver [[06 - Código/Input Action System]].
- Sistemas que apontam para o mundo (construir, mirar): ver [[12 - Boas Práticas/Mobile - Input por Toque em Sistemas Interativos]].