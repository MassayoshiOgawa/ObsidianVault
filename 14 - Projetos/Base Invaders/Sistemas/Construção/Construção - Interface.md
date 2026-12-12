---
tipo: sistema
status: implementado
verificacao: parcial (testado por mim no Play, PC, com clique real; o visual e o celular só o usuário confere)
criado: 2026-12-11
atualizado: 2026-12-11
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
