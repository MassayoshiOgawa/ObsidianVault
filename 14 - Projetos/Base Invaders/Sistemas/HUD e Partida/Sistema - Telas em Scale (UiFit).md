---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-25
atualizado: 2026-12-25
resumo: Como as telas do lugar principal ficam proporcionais em qualquer aparelho: Scale, constraint em cada peça e o módulo UiFit (D-275)
tags: [roblox, sistema, base-invaders]
---
# Sistema - Telas em Scale (UiFit)

> [!warning] Aguardando o teste do usuário no celular
> Feito e testado só no Studio em 2026-12-25 (D-275). Vira regra quando ele confirmar num aparelho de verdade.

## O que era o problema
Os botões eram desenhados em pixels e encolhidos por um `UIScale` com piso de 0,66 no toque. Em celular de tela pequena o certo seria menos que isso, então tudo ficava grande demais e saía da tela.

## Como ficou
- Cada peça tem `Size` e `Position` só em Scale, o seu `UIAspectRatioConstraint` e, se tiver texto, `TextScaled` com `UITextSizeConstraint` (nunca maior que no PC de hoje).
- As medidas vêm do PC em 1920x1080, a aparência que já existia. No PC 16:9 nada mudou de tamanho.
- No toque há um aumento de 1,15 (`HudConfig.TouchGrow`). Exceções: caixa de moedas 0,8 (`TouchCoins`, divide o canto com o pulo) as janelas BASE VALIDATED e BASE LOG até 1,7 (`TouchWindowGrow`) e a tela de carregamento sem aumento (o logo tem de ter o tamanho do lobby, uma aparece logo depois da outra).
- Letra mínima no toque: 8 px (`TouchMinText`), se couber na caixa e sem passar do tamanho do PC.
- Botões de arma do celular (WEAPON, RELOAD, AIM, UNEQUIP, FIRE): frações da largura do botão MENU (`STACK` em `Combat/Lib/Hud`).
- Avisos de interação (`PromptReticle`): tudo em Scale dentro do `BillboardGui`; só o tamanho do próprio painel é em pixels, calculado pela tela (`PromptConfig.TouchGrow` = 1,8 no toque, nunca maior que no PC).
- `UiFit` refaz a conta quando algo muda em jogo (texto novo, linha nova, bloco que aparece) sem voltar para pixels. As peças guardam a medida de projeto em atributos (`DW`, `DH`, `DText`, `Flow`, `Tall`, `Hug`, `Cover`...), explicados no topo do módulo.

## Regras ao criar ou mudar uma tela
1. Nada de Offset em `Size` ou `Position`, nem no elemento salvo nem no script. No script use `UiFit.box` (medida de projeto dentro do pai) ou `UiFit.place` (pixels da tela).
2. Toda peça nasce com a constraint; a proporção é a do jogo rodando, não a do modo de edição.
3. Peça que muda de proporção em jogo (barra que enche, fundo de tela cheia) precisa que o script mude também o `AspectRatio` (`UiFit.bar`, atributo `Cover`).
4. **Nada importante embaixo dos botões do Roblox** (menu, chat e microfone, canto superior esquerdo): eles ficam na frente e roubam o toque (D-276). Janela do meio: `UiFit.fit(..., UiFit.margin(gui))` e depois `UiFit.lower(janela, gui, 0.5)`. No celular as abas do menu ficam no meio da barra.
5. Testar no Play com o simulador em `samsung_galaxy_a16`, `iphone_7`, `ipad_10th_generation` e `hd_1080` (`StudioDeviceSimulatorService:SetDeviceAsync`, em edição) e devolver o aparelho que estava.

## Armadilhas já pagas
- `AutomaticCanvasSize` não enxerga filhos em Scale: o `CanvasSize` é calculado, e a Scale dele conta a partir do **pai** da lista que rola, não da lista.
- `ScreenGui` que nunca foi ligada informa 800x600: refazer a conta quando `AbsoluteSize` mudar.
- Bloco escondido não foi calculado ainda: usar o `DH` guardado nele.
- O modo de edição não tem a barra do topo (58 px): um botão quadrado medido ali sai 0,946.
- O limite do `UITextSizeConstraint` **não** é multiplicado pelo `UIScale` (a caixa cresce, a letra não): `UiFit` calcula o limite já com o zoom.
- `TextWrapped = false` desliga o `TextScaled`. Letra pequena não é cópia exata da grande: caixa que abraça o texto é medida com a letra no tamanho em pixels daquela tela, senão quebra a linha.
- A área livre do topo vem de `GuiService.TopbarInset` (muda quando o microfone aparece); `AbsolutePosition.Y` negativo é a faixa desses botões.
- `screen_capture` não desenha `BillboardGui` nem os botões do Roblox: para vê-los, fotografar a janela do Studio.
- No simulador do Galaxy A16 o toque enviado cai 47 px à esquerda.
- `UIAspectRatioConstraint` só encolhe a peça dentro do tamanho dado (`FitWithinMaxSize`); com `ScaleWithParentSize` ela nunca passa do pai.

## O que é estranho com constraint (pedido "em todas, sem exceção")
Fundos de tela cheia (resultado, editor de botões, carregamento), barras que enchem e as linhas da grade do carregamento: ali a constraint não segura nada, e o script precisa trocar a proporção a cada mudança. Funciona, mas é peso a mais; decisão do usuário se ficam.

## Cópias de segurança
`ServerStorage/OldTemplates_Backup/UI_antes_D273` (telas e `LoadingScreenUI`) e `Scripts_antes_D275` (17 scripts).

## Não testado
Celular de verdade; partida e fila com outro jogador; viagem real entre lobby e partida; câmera em uso pela estação no celular; celular com a tela girada durante o jogo.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
