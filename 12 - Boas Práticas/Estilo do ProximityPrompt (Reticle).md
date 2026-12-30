---
tipo: boas-práticas
status: ativo
verificacao: parcial (testado por mim no Play, PC, na porta; o visual e o celular só o usuário vê)
criado: 2026-12-11
atualizado: 2026-12-28
resumo: Estilo principal do ProximityPrompt do jogo ("Reticle", D-056): como ele é feito, onde está guardado e como criar um prompt novo
tags: [roblox, boas-práticas, ui, proximity-prompt, base-invaders]
---
# Estilo do ProximityPrompt · "Reticle" · Base Invaders

O usuário escolheu, entre 13 candidatos, o **nº 13 (Reticle)** como o **estilo principal** de todos os prompts do jogo (2026-12-11, D-056). Ele gostou da animação da mira girando. Pediu **tirar o brilho branco** do fim da animação (feito).

## Como é
- Uma **mira vermelho-alaranjada** (quatro cantos em L) em volta da peça do prompt, que **respira** (120 para 104 px, 0,7 s). Embaixo, uma **caixa com a tecla** e o **texto da ação em maiúsculas** (branco com contorno preto).
- **Aparece** com fade e crescendo (0,85 para 1). **Apertar** afunda (0,94). **Segurar** gira a mira até 90° ao longo do `HoldDuration`; soltar volta a 0°. **Concluir** dá um pop (1,15) e volta; **sem piscada branca**.
- Mouse e toque também apertam o prompt (a tecla mostra `TAP` no toque; no controle, o botão).

## Onde está guardado (para não recriar)
| Peça | Onde | Para que |
|---|---|---|
| `PromptConfig` | `ReplicatedStorage/Prompt` (ModuleScript) | **Todos os valores**: cor, tamanhos, tempos, escalas |
| `PromptTemplate` | `ReplicatedStorage/Prompt` (Part) | Peça pequena, invisível, sem colisão, com o `ProximityPrompt` já em `Style = Custom`. **Clone-a** para um novo ponto de interação |
| `PromptClient` | `StarterPlayer/StarterPlayerScripts` (LocalScript) | Desenha o estilo para **todo prompt com `Style = Custom`** |
| `PromptStyles_13Candidates` | `ServerStorage/PromptStyleCandidates` (desligado) | Código dos 13 candidatos, arquivado |

## Receita: criar um prompt novo
1. Clone `ReplicatedStorage/Prompt/PromptTemplate` para dentro do modelo (ex.: dentro da folha da porta, para acompanhá-la).
2. Posicione a peça, ajuste `ActionText` (inglês), `ObjectText`, `KeyboardKeyCode`, `GamepadKeyCode` e `HoldDuration`.
3. **Mantenha `Style = Custom`**; sem isso o Roblox mostra o prompt padrão.
4. Dois prompts na mesma peça ou juntos precisam de **teclas diferentes** (E e F na porta).
5. O prompt só aparece se a peça estiver **na tela**; ao testar com câmera fixa, aponte a câmera para ele.

## Se quiser refazer o estilo do zero
`BillboardGui` (Adornee = a peça, `AlwaysOnTop`, 520x280 px) com um `CanvasGroup` de 260x190: moldura `Frame` 120x120 com 8 barras (cada canto: uma de 26x4 e outra de 4x26, `AnchorPoint` no próprio canto); `Tween` do tamanho em loop (Sine, reverso) para respirar; rótulo embaixo com `UIListLayout` horizontal (caixa da tecla 28x28 com `UICorner` 4 e o texto). Ouça `ProximityPromptService.PromptShown` e `PromptHidden`; use `prompt.PromptButtonHoldBegan`/`HoldEnded` para o giro e `prompt.Triggered` para o pop. Para clique e toque, um `TextButton` **irmão** do `CanvasGroup` (dentro do layout ele distorceria o tamanho) que chama `prompt:InputHoldBegin()` e `InputHoldEnd()`.

## Tamanho de um prompt específico
Atributo **`PromptScale`** (número, padrão 1) no `ProximityPrompt`: o `PromptClient` aplica um `UIScale` (`SizeScale`) no `BillboardGui` inteiro. Ex.: o prompt de trancar da porta usa 0,7.

## Cor de um prompt específico
Atributo **`AccentColor`** (`Color3`) no `ProximityPrompt`: o `PromptClient` pinta a mira e a caixa da tecla com ele (padrão: `PromptConfig.Accent`) e **faz transição** de `AccentFade` (0,25 s) quando o atributo muda; cor clara deixa a letra da tecla escura. Pode ser mudado só no cliente (como a porta faz, por jogador).

## Aplicado em
A **porta** ([[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Porta]]): `DoorServer` põe `Style = Custom` nos dois prompts. As duas miras ficam uma sobre a outra (2,5 studs); **se atrapalhar, afastar as peças ou usar uma versão compacta** (a decidir com o usuário).

## Não dito
Cores por tipo de item (ex.: laranja para itens hostis), versão compacta, som ao apertar. Teste de visual e de celular: do usuário.

## Cores e letra desde a D-294 (2026-12-28)

O desenho e a animação são os mesmos; agora em azul, com letra pixelada (tecla 24, texto 26) e largura calculada por letra. Ver [[Sistema - UI em Elementos (Estrutura e Como Mexer)]], seção 8.
