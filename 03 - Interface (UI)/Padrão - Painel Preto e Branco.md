---
tipo: técnica
seção: ui
tags: [roblox, ui, responsivo, minimalista]
status: ativo
verificado-em: 2026-12-10
verificacao: verificado-no-studio
criado: 2026-12-10
atualizado: 2026-12-10
---
# Padrão: painel preto e branco simples

UI mínima (fundo preto, borda e texto brancos), responsiva, seguindo a [[03 - Interface (UI)/Regra de Ouro - Responsividade Mobile]]. Usada na seleção de blocos do [[02 - Construção/Sistema de Construção em Grid]].

## Hierarquia
```
BuildGui (ScreenGui, ResetOnSpawn = false)
├── Panel (Frame)            AnchorPoint (0.5, 1), Position (0.5, 0.96), Size (0.3, 0.18), ratio 4
│   ├── Title (TextLabel)    Size (0.92, 0.28)
│   └── ButtonRow (Frame)    Size (0.92, 0.58) + UIListLayout horizontal centralizado
├── BlockButtonTemplate      invisível, clonado uma vez por bloco
└── Build_GuiController      LocalScript
```
Painel no centro inferior: fica longe dos controles de toque dos cantos.

## Como calcular o AspectRatio dos filhos
Todo elemento tem UIAspectRatioConstraint e Size só em Scale. Para um filho, a proporção em pixels depende da proporção do pai:

`ratio_do_filho = (sizeScaleX / sizeScaleY) × ratio_do_pai`

Exemplo: Painel com ratio 4. Title com Size (0.92, 0.28) tem ratio (0.92 / 0.28) × 4 = 13,14. Calcule no script de criação, em vez de chutar.

## Visual
- Normal: fundo preto, texto branco, `UIStroke` branco de 2 px.
- Selecionado: fundo branco, texto preto.
- `TextScaled = true` com `UITextSizeConstraint` (máximo 22 a 24).
- Sem cores, sem animação extra: estado fica claro só pelo contraste.

## Padrão do controlador
- Um botão por Part em `ReplicatedStorage/Blocks`, gerado em código a partir do template e ordenado por nome.
- Escuta `ChildAdded` e `ChildRemoved` para atualizar sozinho.
- Seleção em um módulo de estado (`BuildState`), não em variáveis soltas, para a UI e o sistema de construção compartilharem.
- Use `Activated` nos botões e `MouseEnter`/`MouseLeave` no painel para saber se o ponteiro está sobre a UI.

## Tamanho resultante (1920x1080)
Painel de cerca de 575x144 px. Em tela de celular horizontal fica pequeno, mas ainda tocável. Valide no Device Simulator quando houver mobile.

Relacionados: [[03 - Interface (UI)/Componentes]], [[03 - Interface (UI)/ScreenGui e Responsividade]]