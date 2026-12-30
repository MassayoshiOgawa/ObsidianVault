---
tipo: sistema
status: implementado
verificacao: parcial (testado por mim no Play, PC, com clique real; o visual e o celular só o usuário confere)
criado: 2026-12-11
atualizado: 2026-12-25
resumo: Interface das ferramentas de construção (D-068, visual novo D-069): cantos quadrados, grafite e amarelo, abas laterais, miniaturas 3D, barra tipo inventário
tags: [roblox, sistema, interface, construção, base-invaders]
---
# Construção · Interface (revamp de 2026-12-11) · Base Invaders

Parte do [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]]. Decisões: D-068 e D-069.

## O que o usuário pediu
Revamp completo da interface das ferramentas, **mantendo o mesmo propósito e o estilo simples**, mas mais organizada e bonita: os blocos do menu em **3D (ViewportFrame)**, **sem texto nos blocos**, tamanhos certos e tudo bem organizado. Sem perguntas.

## Como ficou (visual novo de 2026-12-11, D-069)
O usuário achou o primeiro visual (cantos redondos, cartões escuros meio transparentes, pílulas, emojis, laranja) com cara de "interface de IA" e pediu **cantos quadrados** e **outra estrutura visual**. Tudo continua criado pelo `BuildGuiController`.
- **Estilo (eu escolhi):** **nenhum canto arredondado** (0 `UICorner`), cores **sólidas** (sem transparência), tema de obra: **grafite** com **amarelo de alerta** como destaque, moldura preta de 4 px e vãos pretos de 4 px entre os blocos. Fontes: Oswald (títulos e textos) e Roboto Mono (números).
- **Painel encostado na borda esquerda:** **faixa amarela** no topo com o nome da ferramenta em preto ("BUILD", "SHAPES", "MOVE & ROTATE", "RESIZE", "REMOVE") e **listras de alerta** na ponta; embaixo, **abas na lateral** (coluna à esquerda: BLOCKS, UTILITIES, HOSTILE; a ativa fica clara com uma barrinha amarela) e a **grade de 3 colunas** de miniaturas 3D **sem texto**; no pé, uma **faixa com o nome do item** e a etiqueta "GRID 4x4". O item escolhido ganha **moldura amarela quadrada** e gira devagar; passar o mouse clareia o bloco e mostra o nome no pé. O contador **"2/5"** (D-063) é uma etiqueta preta quadrada no canto (vermelha quando cheio, com a miniatura apagada). Até 3 linhas; a barra de rolagem só aparece se tiver mais.
- **Ferramentas sem itens:** Delete, Stretch e Move mostram a faixa amarela e a dica em inglês num bloco grafite. No Move, as abas laterais são os dois modos (MOVE e ROTATE).
- **Barra de ferramentas (embaixo, no centro):** uma **tira preta com casas quadradas encostadas**, como um inventário. Cada casa tem o **número da tecla** num quadradinho no canto, um **ícone desenhado com peças da própria interface** (tijolos, cunha, setas em cruz, bloco com alças, X; **sem emojis**, então fica igual em PC e celular) e o nome em caixa alta numa faixa embaixo. A ferramenta na mão fica com a **faixa, o número e o ícone em amarelo**. Substitui a mochila padrão (`SetCoreGuiEnabled(Backpack, false)`); teclas **1 a 5** equipam e apertar de novo guarda.
- **Aviso (toast):** barra preta reta com uma **borda amarela** à esquerda, acima da barra de ferramentas.
- **Tamanhos:** desenhado em pixels a 1x e escalado com `UIScale` (PC 0,6 a 1,15; toque no mínimo 0,66). A largura do painel é calculada no código (com abas 324 px, sem abas 232 px), porque faixas que ocupam a largura toda não funcionam com `AutomaticSize` X. Em **retrato** o painel vai para o topo esquerdo; em **toque** a barra sobe para não cobrir o analógico e o pulo.
- Todos os textos têm `AutoLocalize = false` (D-054). As miniaturas são cópias **sem tags, prompts e luzes**.

## Testes (por mim, Play, PC, clique real, com fotos)
Primeiro visual (D-068): barra na ordem certa, painel, abas, selos e dicas funcionando; console sem erros.
Visual novo (D-069): 0 `UICorner`; Build abriu o painel encostado na esquerda (BUILD, abas BLOCKS/UTILITIES/HOSTILE, Wood Block selecionado, GRID 4x4); aba HOSTILE e clique na torreta: etiquetas 0/2, 0/5, 0/6 e Tripod Turret no pé; Shape: 9 miniaturas em 3x3 sem abas e sem barra de rolagem; Move: abas MOVE/ROTATE e dica; Delete: REMOVE com dica; a casa da ferramenta na mão fica amarela. Console sem erros. Corrigido no teste: o painel esticava para 1.200 px (largura agora calculada) e aparecia uma barra de rolagem à toa.

## Não testado / pendente
**Visual novo aprovado pelo usuário (2026-12-11).** Falta: celular de verdade (retrato e paisagem) e teclas 1 a 5 com o teclado real. **Não dito:** o Reticle (D-056) continua laranja; se o amarelo agradar, posso igualar.

## Arquivo
A interface antiga (o `Panel`, o `Toast` e os modelos de botão) e uma cópia desligada do script antigo estão em `ServerStorage/OldBuildGui_Backup`.

## Ferramenta 3 EDIT: Move, Rotate, Copy, Paste (D-227)

A ferramenta 3 aparece como **EDIT** (nome interno continua `Move`). Em vez da fileira de abas, o painel tem `Body/EditList` com 4 botões empilhados que dividem a altura (MOVE, ROTATE, COPY, PASTE; molde `Templates/EditButton`) e o texto do modo escolhido embaixo (`Hint`, 96 px). Move, Rotate e Copy são modos (categorias `MoveMode`, `RotateMode`, `CopyMode`); Paste é uma ação.
- **Copiar:** PC Ctrl+C copia o bloco sob o mouse; modo COPY (celular e PC) copia ao clicar. Só blocos da base do jogador (`OwnerUserId`). No modo COPY da ferramenta EDIT (ajuste de 2026-12-17, pedido do usuário) o clique só copia; depois o botão PASTE equipa a ferramenta Build com o bloco copiado como ghost. O Ctrl+C no PC continua copiando e colando na hora (ferramenta equipada e item selecionado).
- **Colar:** Ctrl+V ou botão PASTE: o próximo bloco a posicionar é o copiado (`BuildState.paste`). Só o **id do item** é copiado: orientação e tamanho esticado não (escolha minha, virou pergunta).
- Código: `BuildState` (clipboard, `copyFromItem`, `paste`, evento `ToolRequested`), `BuildGuiController` (botões, Ctrl+C/V, nome EDIT na barra), `MoveClient` (modo Copy). Testado no Play: Ctrl+C, botão COPY e botão PASTE.

## Colar mantém tamanho, rotação e tipo (D-230)

O que se copia é uma **entrada** `{ id, rot, size }` (módulo `Build/BuildPaste`): o tipo do item, a rotação da caixa (quartos de volta e os giros de 45 graus do Rotate) e o tamanho (bloco esticado: o tamanho dele; outros itens: o tamanho do molde). Ao colar, o ghost usa essa forma e o `BuildClient` envia `PasteItem(itemId, centro, gridY, rot, size)`; o `BuildServer` (`handlePlace`, as mesmas regras do `PlaceItem`) valida a rotação (só passos de 45 graus), o tamanho (0,5 a `StretchMax` e só para bloco), a posição e os limites, cria o item e grava `BoxRot`/`BoxLocal` quando inclinado. A tecla R gira o colado em quartos de volta.
**Segurança contra duplicar:** não se copia item com `PerPlayerLimit`/`MaxPerPlayer` nem o que só existe 1 por base (Diamante, Main Spawn, My Spawn), com aviso na tela; o ghost fica vermelho se o limite da base já foi atingido; o servidor recusa pelo limite (`ItemLimit`). Testado no Play (parede 22x14x1, Door, WoodStairs, Diamond).

## Itens da loja no catálogo (D-231)

Porta de segurança, alçapão, bloco quebrável e treliça ficam escondidos no catálogo até serem comprados na loja. `BuildGrid.baseLimit(base, id, player)` vale o menor entre o limite da base e o que o jogador comprou; o `BuildServer` recusa item da loja não comprado ou acima do comprado (mesma regra vale ao colar). O contador do botão mostra "colocados/limite".

## STRETCH com Ctrl e ROTATE no celular (D-277)

- **Ctrl no STRETCH (só PC):** estica os dois lados do eixo por igual, 1 stud em cada um, com o centro parado; para nos dois lados quando um deles chega ao limite. Apertar no meio do arrasto conta na hora; soltar só conta quando o mouse anda de novo (soltar o Ctrl um instante antes do mouse não desfaz nada). O painel RESIZE mostra "Hold Ctrl to resize both sides." no PC.
- **ROTATE no celular:** gira o bloco que está esperando no chão e ele continua lá. Trocar de item, de aba ou de ferramenta continua tirando o bloco.
