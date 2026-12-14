---
tipo: sistema-parte
status: implementado
verificacao: parcial (testado por mim no Play, PC, com mouse real; celular não testado; o usuário ainda não testou)
criado: 2026-12-11
atualizado: 2026-12-13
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
- **Módulo novo:** `ReplicatedStorage/Build/BuildMove` (regras compartilhadas: `placement`, `isWholeCells`, `turn`, `turnedBox` (antes `quarterTurn`/`rotatedBox`, trocados na D-158), `rotatedPivot`). `BuildGrid.validate` ganhou o parâmetro opcional `ignore`.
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

## Giro de 45 graus, bloco inclinado e modo lembrado (D-156 a D-158, 2026-12-13)

**O que o usuário disse:** girar no eixo Y deslocava a parede (D-156); blocos no ar devem poder ser girados e esticados (D-156); nos eixos X e Z o bloco "só tentava acompanhar"; o giro passa de 90 para 45 graus nos três eixos, para **todos os itens**; tudo bem o item ficar fora da grade; o Esticar num bloco inclinado estica no eixo do **próprio bloco** (D-158); a tool 3 lembra o último modo, Move ou Rotate (D-157).

**Como ficou:**
- Cada passo do anel = 45 graus (`BuildMove.STEP`). O centro fica parado na horizontal e a parte de baixo da caixa fica parada na vertical: girar de volta devolve exatamente centro, tamanho e giro.
- `BoxCenter`/`BoxSize` continuam sendo a caixa alinhada ao mundo (AABB) em volta do item. Enquanto o item está **inclinado** (fora dos 24 giros de 90 graus) ele ganha os atributos `BoxRot` (giro da caixa) e `BoxLocal` (tamanho no próprio eixo); um bloco simples inclinado é uma peça girada (`Size = BoxLocal`). Ao voltar a ficar reto, os dois atributos somem e tudo fica como antes.
- Mover e girar não verificam mais alinhamento à grade (`placement.free`); a sobreposição é testada com a caixa girada real (`placement.boxSize`), não com a AABB.
- O Esticar usa o eixo do próprio bloco: alças nas faces inclinadas, a face oposta fica parada; base, altura e alcance usam a AABB. Esticar não exige mais apoio.
- Salvar: campos novos `r` (9 números) e `l` (tamanho local) só em item inclinado; `m` passou a ser arredondado (0,0001). Desfazer e refazer usam o mesmo registro.
- `BuildState` guarda o último modo da ferramenta Move (`lastModeOf`).

**Testes (por mim, Play, PC, sozinho, sem salvar):** parede 4x8x8 no ar: X +45 +45 = 90 graus e volta exata; Z e Y a 45; mover 1 célula inclinada; esticar no eixo local 8→10→8; desfazer/refazer mantêm a inclinação; ida e volta de salvar (bloco e porta) sem erro e com texto estável; porta a 45 graus abriu/fechou e voltou reta; aba Rotate lembrada depois de Build e Delete; console sem erros.

**Correção do anel:** o ângulo do arrasto era medido em volta do centro da caixa, que sobe e desce a cada passo em X e Z; isso fazia o anel pular passos (o "tenta acompanhar"). Agora o ponto de giro (`pivot`) e os anéis ficam parados durante o arrasto. **Teste com o mouse de verdade (Play, PC):** anel X de 20 a 110 graus = exatamente 2 passos no mesmo sentido; anel Z idem (o bloco deitou com a base no lugar); Esticar com o mouse num bloco reto (4→8) e num inclinado (8→11 no eixo inclinado); salvar → carregar → salvar com inclinação nos três eixos deu o mesmo texto. **Não testado:** celular; armadilhas, spawns e diamante inclinados (o jogo não foi feito para eles: avisar se algo quebrar).

**Limite conhecido:** colocar um bloco novo encostado num bloco inclinado usa a face da AABB, então pode sobrar vão.

## Regras livres e giro no centro (D-159, 2026-12-13)

**O que o usuário disse:** girar deve manter o bloco **exatamente na mesma posição**, só rotacionado, como a ferramenta de rotação do Studio (o bloco de pedra esticado e voando descentralizava e descia ao soltar); Mover, Girar e Esticar podem **sobrepor** blocos de construção e outros shapes e podem ficar **enterrados no chão**; podem passar **no máximo 3 studs** para fora do tamanho da base.

**Como ficou:** `BuildMove.turnedBox` não corrige mais nada (centro fixo nos 3 eixos). `BuildGrid.checkFree` (borda + 3 studs em X e Z, altura máxima da base, sem limite para baixo) vale para as três ferramentas; não há mais checagem de bloco no caminho nem de apoio nelas; continua valendo o alcance e a recusa se um jogador estiver dentro da caixa. A folga é `Config.OverhangTolerance`. O salvamento aceita item para fora da borda (`baseOf` com folga).

**Testes (Play, PC, remotos, sem salvar):** centro idêntico depois de vários giros em X, Z e Y; mover para dentro de outro bloco e enterrar: aceitos; esticar com a ponta a 3 studs fora: aceito, 4: "Build on a base platform"; item para fora da borda salva. **Não testado:** arrastar com mouse depois desta mudança e celular.
