---
tipo: técnica
seção: ui
tags: [roblox, ui, responsivo, paralelogramo, animação]
status: ativo
verificacao: verificado-no-studio
criado: 2026-12-12
atualizado: 2026-12-12
resumo: Como copiar uma imagem de referência de UI no Roblox - tela única com proporção fixa, formas inclinadas sem imagem, diamante com faces, fontes itálicas reais, hover com sombra parada, layout de celular com abas
---
# Técnica: formas inclinadas e tela única

Aprendido ao montar o lobby do Base Invaders (2026-12-12, [[14 - Projetos/Base Invaders/Sistemas/Lobby/Sistema - Lobby (Tela Inicial)]]). Tudo verificado no Studio.

## 1. Copiar uma imagem de referência
- **Medir a imagem com Python (PIL):** varrer linhas e colunas e anotar onde a cor muda dá a borda de cada bloco e a cor exata. Muito melhor do que estimar olhando.
- **Uma tela de projeto do tamanho da imagem** (ex.: `Canvas` 1672x941 com `UIAspectRatioConstraint`): cada peça usa as mesmas coordenadas da imagem, divididas pelo tamanho da tela (`x/1672`, `y/941`) em Scale. Os filhos de uma tela de proporção fixa não precisam de constraint própria (exceção à Regra de Ouro, já que a tela inteira é que mantém a proporção).
- Fundo e grade num `ScreenGui` separado de tela cheia, para as sobras laterais (celular mais largo) ficarem com a mesma cor.
- `ScreenInsets = CoreUISafeInsets` na tela: nada fica embaixo dos botões do Roblox no topo.

## 2. Paralelogramo sem imagem
- Um `Frame` transparente com **`ClipsDescendants = true`** do tamanho da caixa, e dentro um `Frame` **girado** (ângulo `atan(inclinação / altura)`), centralizado, com largura `w * cos(ângulo)` e altura 3x a da caixa. **O recorte de filhos girados funciona** (testado). Um `CanvasGroup` **não** recortou na edição.
- **Borda inclinada**: dois paralelogramos, o de fora na cor da borda e o de dentro recuado (`t / cos(ângulo)` na horizontal). `UIStroke` segue o retângulo, não a forma.
- **Sombra**: o mesmo paralelogramo em preto, deslocado (6, 6), **fora** do grupo que se move no hover.

## 3. Triângulos e formas convexas (ex.: diamante)
- Pinte o retângulo da forma e **cubra** o que sobra com quadrados grandes girados na cor do fundo, um por lado (meio-plano). Funciona quando nada importante fica atrás.
- Linhas das facetas: `Frame` girado com `atan2` entre os dois pontos. Uma grade semitransparente por cima esconde as emendas.

## 4. Fontes
- Itálico de verdade no Roblox: **Kanit, Montserrat, Roboto, RobotoCondensed, TitilliumWeb** (`Font.new(família, peso, Enum.FontStyle.Italic)`). Oswald e outras não têm itálico. `Enum.FontWeight.Black` não existe: use `Heavy`.
- Use alturas de caixa iguais para textos do mesmo tipo: `TextScaled` escolhe tamanhos diferentes conforme a caixa.

## 5. Movimento
- **Hover**: mover só o `Content` (corpo e textos) e clarear a cor; a sombra parada dá a sensação de subir. Usar `InputBegan`/`InputEnded` com `MouseMovement` para hover e `MouseButton1`/`Touch` para apertar (no toque não existe hover, então o apertar precisa de efeito).
- Entrada com deslize em sequência (`TweenService`, `Quart Out`, atraso de 0,07 s entre peças).

## 6. Celular
- Numa tela curta, tudo encolhe junto. Os botões grandes continuam bons; listas e botões pequenos não. Solução usada: dois painéis no mesmo lugar, **maiores** (`UIScale` com `AnchorPoint` no canto) e trocados por **abas**. Ainda abaixo de 44 pontos nos botões pequenos: para isso, só um layout próprio de celular.
- Para testar no PC: um atributo (`ForcePhone`) que liga o layout de celular numa janela pequena do Studio.

## 7. Armadilhas
- `CanvasSize` de um `ScrollingFrame` em Scale saiu relativo ao **pai** do ScrollingFrame, não a ele mesmo: confira `AbsoluteCanvasSize`.
- Um `TextLabel` chamado `Name` não é acessível com `.Name` (é a propriedade). Use outro nome.
