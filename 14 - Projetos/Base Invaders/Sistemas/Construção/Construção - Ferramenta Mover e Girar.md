---
tipo: sistema-parte
status: implementado
verificacao: parcial (testado por mim no Play, PC, com mouse real; celular não testado; o usuário ainda não testou)
criado: 2026-12-11
atualizado: 2026-12-11
resumo: Construção: ferramenta Move com modos Move e Rotate (setas e alças), regras, remotos e testes (D-049, D-050)
tags: [roblox, sistema, construção, mover, girar, base-invaders]
---
# Construção · ferramenta Mover e Girar · Base Invaders

Parte da nota [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] (passo 1.3 do mapa; ideia I-025). Decisões: D-049 (respostas do usuário) e D-050 (minhas escolhas de implementação).

## O que o usuário pediu
Uma ferramenta que **move e gira** os itens já colocados. Referência dele (imagens): o item escolhido ganha **contorno azul** e **setas** nas faces para arrastar; o **painel à esquerda** deixa trocar o **modo** da mesma ferramenta (mover ou girar). Giro **horizontal e de cabeça para baixo**; vale para **todos os itens do jogador**, **inclusive os esticados**; mover em **passos da grade do próprio item**; item arrastado para lugar inválido **para no último lugar válido**; nome da ferramenta **Move**, modos **Move** e **Rotate**.

## Como funciona (implementado em 2026-12-11)
- **Ferramenta:** `StarterPack/Move` (atributo `BuildTool = "Move"`). Ao equipar, o painel da esquerda mostra só os dois botões de modo, que são as categorias `MoveMode` e `RotateMode` de `BuildConfig.Categories` (campo `Tool = "Move"`, sem itens).
- **Selecionar:** clique (PC) ou toque (celular) em um item **seu**: contorno azul. Item de outro jogador: aviso `That isn't yours`. Clicar no vazio solta a seleção.
- **Modo Move:** 6 **setas** azuis, uma por face. Arrastar uma seta move o item de **célula em célula da grade dele** (bloco 4, treliça 2, arame 1; vale também na vertical). Cada passo é checado no cliente com a **mesma validação da colocação, menos o apoio** (`BuildGrid.validate`, ignorando o próprio item e com `floating`): se o próximo passo for inválido, o item **fica no último válido** e aparece o aviso `Can't move it there` (ou o motivo de sempre: altura, fora da base, algo no caminho). Alcance máximo do arrasto: 64 células.
- **Modo Rotate:** 3 **alças em anel**, uma por eixo do mundo (vermelho X, verde Y = giro horizontal, azul Z). Arrastar em volta do anel gira **90° por passo**; **duas voltas num eixo horizontal viram o item de cabeça para baixo**. Depois do giro a caixa **mantém o fundo** e se **reencaixa na grade** (a treliça em pé 2x4x2 deitada vira 2x2x4).
- **Servidor** (`BuildServer`): dois remotos novos em `Build/Remotes`: **`MoveItem(item, novoCentro)`** e **`RotateItem(item, eixo 1..3, sinal ±1)`**. Só do dono; confere tipo, balde de pedidos (`MoveRate` 30 por segundo, rajada 15), mudança em **células inteiras** da grade (`Misaligned` se não for), e valida a caixa nova com `BuildGrid.validate` (alcance, base, altura, espaço), ignorando o item e **sem exigir apoio** (D-051: o item pode flutuar). Só então move (`PivotTo`) e atualiza `BoxCenter`, `BoxSize` e `GridY`.
- **Regra dos blocos comuns (categoria Blocks):** ao girar, **só o tamanho troca** (o bloco continua sem rotação), porque a ferramenta Stretch depende disso. Os demais itens giram de verdade em torno do centro da caixa (`BuildMove.rotatedPivot`).
- **Módulo novo:** `ReplicatedStorage/Build/BuildMove` (regras compartilhadas: `placement`, `isWholeCells`, `quarterTurn`, `rotatedBox`, `rotatedPivot`). `BuildGrid.validate` ganhou o parâmetro opcional `ignore`.
- **Cliente:** `StarterPlayerScripts/MoveClient`, no mesmo molde do `StretchClient` (ContextActionService para o mouse e para segurar o toque que começa numa alça; eventos de toque para seguir o dedo). Setas e anéis são adornos (`CylinderHandleAdornment` e `ConeHandleAdornment`) presos a uma peça invisível `MoveProxy` em `Workspace/MoveTool`.

## Testes (por mim, Play, PC, 2026-12-11)
- **Servidor:** bloco movido +8 em X passou; +4 em Y (flutuando) recusado (`Needs a surface to attach to`); treliça +1 stud recusada (`Can't build here`, desalinhado); +2 passou; treliça girada em X deitou (centro y 3, tamanho 2x2x4, fundo mantido); rampa girada duas vezes em Z ficou de cabeça para baixo (`UpVector` = -Y).
- **Com mouse real:** clique no bloco selecionou (contorno azul); arrastar a seta +X moveu **1 célula e parou** porque a treliça estava logo ao lado (para no último válido); arrastar a seta -X moveu **2 células** (centro -94 para -102); no modo Rotate, arrastar o anel girou a treliça (lado do servidor: tamanho 2x2x4).
- **Não testado:** celular (toque nas setas e nos anéis); o **visual** das setas e anéis (a captura de tela do Studio **não desenha** esses adornos, nem as bolinhas do Stretch; só dá para conferir olhando o jogo); girar itens esticados; girar portas, torretas, minas e arame; mover item que sustenta outros (os de cima ficam onde estão).

## Flutuar (D-051, 2026-12-11)
O usuário percebeu que um bloco em cima de outro só andava ao redor do bloco de baixo (a regra de apoio da D-050 barrava). Corrigido: a Move **não pede apoio**; o item pode ficar no ar **dentro da área da base** e abaixo do limite de altura. Teste no Play: bloco de cima movido -4, -8, -16 e -32 studs para o lado (ficou no ar), subiu 4 studs flutuando e foi **recusado** ao tentar sair da base. A validação de **colocar** continua pedindo apoio (conferido: `NoSupport` normal, `floating` aceita).

## Pendências e não dito
- O usuário **testar e ver o visual** das setas (azuis) e dos anéis (vermelho, verde, azul); ajustar tamanho e cores.
- **Item que sustenta outros** ao ser movido: os de cima ficam parados (agora flutuar é permitido); não dito se devem ir junto.
- **Salvar:** o formato de dados da base guarda só `yaw` (0 a 3); com giro completo, passa a precisar da **orientação inteira** (24 possibilidades). Ver [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Regras e Dados]].
- Em dois anéis que se cruzam no mesmo ponto, o clique escolhe o mais próximo (pode escolher o outro); dá para melhorar.
