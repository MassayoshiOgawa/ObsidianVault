---
tipo: regra
tags: [roblox, ui, mobile, responsividade]
status: ativo
verificacao: verificado (docs/best practices, 2026-12-10)
criado: 2026-12-10
atualizado: 2026-12-25
---
# Regra de Ouro: UI responsiva para mobile

> **Todo elemento de UI deve:**
> 1. Ter um **UIAspectRatioConstraint** como filho.
> 2. Ter **Size** definido **somente com Scale** (Offset = 0).
> 3. Usar **AnchorPoint = (0.5, 0.5)** quando for centralizado (ou outro ponto, se fizer sentido, ex.: canto).

> **D-273 (2026-12-25), pedido do usuário:** o Claude **não coloca** o UIAspectRatioConstraint; quem coloca é o usuário, à mão. Toda vez que o Claude criar uma UI, deve **lembrar o usuário** de colocar. O item 1 abaixo e o exemplo com `Instance.new("UIAspectRatioConstraint")` valem para o usuário, não para o Claude.

> **Regra do jogo Base Invaders (D-017, 2026-12-10):** pedido do usuário. Toda UI do jogo segue esta regra e o jogo é jogável em **celular e PC**; os sistemas também se adaptam ao dispositivo ([[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]]). Exemplo aplicado: [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]].

## Exemplo mínimo (Luau)
```lua
local frame = Instance.new("Frame")
frame.AnchorPoint = Vector2.new(0.5, 0.5)            -- ancora pelo centro
frame.Position = UDim2.fromScale(0.5, 0.5)           -- posiciona no centro da tela
frame.Size = UDim2.fromScale(0.4, 0.4)               -- 40% do pai, sem Offset
frame.Parent = screenGui

local ratio = Instance.new("UIAspectRatioConstraint")
ratio.AspectRatio = 2                                 -- largura é 2x a altura (2:1)
ratio.AspectType = Enum.AspectType.FitWithinMaxSize
ratio.DominantAxis = Enum.DominantAxis.Width
ratio.Parent = frame
```

No Studio, o mesmo se faz pelas Properties: Size com todos os valores de Offset em `0`, AnchorPoint em `0.5, 0.5` e um UIAspectRatioConstraint dentro do elemento.

## Por que isso existe
Celulares, tablets e monitores têm proporções diferentes (ex.: 19.5:9, 4:3, 16:9). Se a UI usa pixels fixos (Offset), ela fica minúscula em uma tela e enorme em outra, ou sai da área visível. Com Scale, o elemento é uma fração do tamanho da tela e acompanha o dispositivo. O UIAspectRatioConstraint impede que ele fique esticado ou achatado quando a tela muda de proporção.

---

## Conceitos

### 1. UDim2: Scale x Offset
Cada tamanho ou posição é um `UDim2`, com dois eixos e dois componentes cada:
`UDim2.new(XScale, XOffset, YScale, YOffset)`

- **Scale**: fração do pai. `0.5` = 50% da largura ou altura do pai. `1` = 100%. É o que responde à tela.
- **Offset**: pixels fixos. Não se adapta a nenhuma tela.
- O valor final é: `tamanho_do_pai × Scale + Offset`.
- Atenção: `UDim2.new(0.5, 0, ...)` é 50%. Um número solto, como `UDim2.new(20, ...)`, é Offset (20 pixels), não 2000%.
- Atalhos úteis: `UDim2.fromScale(x, y)` e `UDim2.fromOffset(x, y)`.

**Regra desta nota:** Size só com Scale. Offset zerado.

### 2. AnchorPoint
`Vector2` com valores de `0` a `1` que indica **qual ponto do próprio elemento** é alinhado à `Position`.
- `(0, 0)`: canto superior esquerdo (padrão).
- `(0.5, 0.5)`: centro. Com `Position = UDim2.fromScale(0.5, 0.5)`, o elemento fica exatamente no centro da tela.
- `(1, 1)`: canto inferior direito. Útil para pendurar um botão no canto da tela.
- A rotação do elemento também gira em torno do AnchorPoint.

Sem AnchorPoint centralizado, um elemento posicionado em 50% fica deslocado para a direita e para baixo, porque seu canto superior esquerdo é que cai no meio.

### 3. UIAspectRatioConstraint
Mantém a **proporção** entre largura e altura do elemento, independente da tela.
- **AspectRatio**: largura ÷ altura. `1` = quadrado. `2` = o dobro de largura. `0.5` = o dobro de altura.
- **AspectType**: como a proporção se encaixa no pai.
  - `FitWithinMaxSize`: o elemento cresce o máximo possível sem sair do tamanho máximo definido e mantendo a proporção.
  - `ScaleWithParentSize`: o tamanho máximo é o tamanho do pai, mantendo a proporção.
- **DominantAxis**: eixo que governa o redimensionamento quando o elemento passaria do limite (`Width` ou `Height`).
  - A documentação diz que decide o eixo. Relatos no DevForum apontam que nem sempre faz diferença. Confirme no seu Studio se o layout depender disso.
- Só um UIAspectRatioConstraint por elemento. Ele vale para o próprio elemento, não para os filhos.

### Por que os três juntos
| Sem o conjunto | Com o conjunto |
|----------------|----------------|
| Botão 40% da tela vira retângulo esticado no celular | Mantém a proporção do botão em qualquer tela |
| Elemento some ou sai da tela ao rotacionar | Fica centralizado e escalado |
| Ajustes de Offset quebram em outro aparelho | Um único conjunto funciona em PC, celular e tablet |

## Complementos obrigatórios em UI com texto
- **TextScaled = true** ou **UITextSizeConstraint**, para o texto caber no elemento.
- **UIPadding** em vez de Offset para margens.
- **UIListLayout / UIGridLayout** quando o elemento tiver filhos repetidos.

## Áreas de polegar (mobile)
- Os controles padrão do mobile ocupam parte dos cantos inferiores. Não coloque botões importantes ali.
- O alcance do polegar muda entre celular e tablet. Deixe ações frequentes na metade inferior da tela, mas fora dos cantos.
- No gameplay, mostre apenas o essencial.

## Checklist rápido
- [ ] Size é só Scale (Offset = 0 nos dois eixos)?
- [ ] AnchorPoint está em (0.5, 0.5) ou no ponto certo para o caso?
- [ ] Position usa Scale?
- [ ] Tem UIAspectRatioConstraint com AspectRatio correto?
- [ ] Texto usa TextScaled ou UITextSizeConstraint?
- [ ] Testado no Device Simulator em celular e tablet, retrato e paisagem?

## Exceções (não aplique a regra cegamente)
- **Filhos de UIListLayout / UIGridLayout:** o layout controla posição e tamanho.
- **Frames de tela cheia** (Size 1, 1 em Scale): normalmente não precisam de constraint de proporção.
- **Textos:** use TextScaled ou UITextSizeConstraint.
- **Elementos com AutomaticSize:** podem conflitar com a constraint. Decida caso a caso.
- **Ícones de tamanho fixo por design:** use UISizeConstraint.
Lista completa em [[_LEIA-PRIMEIRO - Regras do Cofre]].

## Relacionados
- [[03 - Interface (UI)/ScreenGui e Responsividade]]
- [[03 - Interface (UI)/Componentes]]
- [[03 - Interface (UI)/Controle, Gamepad e Mobile]]
- [[11 - Teste e Publicação/Teste em Dispositivos]]

Fontes: documentação oficial do Roblox sobre [UIAspectRatioConstraint](https://create.roblox.com/docs/reference/engine/classes/UIAspectRatioConstraint), [Position e Size](https://create.roblox.com/docs/ui/position-and-size) e [Size modifiers](https://create.roblox.com/docs/ui/size-modifiers).