---
tipo: técnica
status: rascunho
verificacao: não-verificado
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox]
---
# ScreenGui e Responsividade

- Use **ScreenGui** com `ResetOnSpawn = false` quando a UI não deve resetar ao morrer.
- **Size: só Scale**, com Offset em 0. Ver a regra completa em [[03 - Interface (UI)/Regra de Ouro - Responsividade Mobile]].
- **Position: só Scale** para posicionar. Combine com **AnchorPoint** `(0.5, 0.5)` para centralizar, ou o canto apropriado.
- **UIAspectRatioConstraint** em todo elemento, para não distorcer em telas de proporção diferente.
- **UIAspectRatioConstraint + Scale** é o padrão. Offset fica só para padding de detalhes (ou use UIPadding).
- Teste em tela de celular e em tela ultrawide com o Device Simulator.
- Guia detalhado: skill `roblox-ui`.