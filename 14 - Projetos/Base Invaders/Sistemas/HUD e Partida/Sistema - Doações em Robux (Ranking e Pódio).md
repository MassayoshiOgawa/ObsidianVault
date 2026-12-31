---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-31
atualizado: 2026-12-31
resumo: Quadros DONATE, TOP DONORS e LATEST PURCHASES, pódio do top 3 e bot com a skin do top 1
tags: [roblox, sistema, base-invaders]
---
# Sistema - Doações em Robux (Ranking e Pódio)

## O que o usuário pediu
Ver D-324 e D-325: pódio (avatar do jogador, R6 ou R15), quadro de doações com 6 botões, ranking com rolagem até 100 e linha fixa do jogador, quadro global com destaques por prioridade. Todo Robux gasto no jogo conta, só daqui para frente.

## Peças
- `ReplicatedStorage/DonationConfig`: produtos, cores e tempos dos destaques (100.000 amarelo 24 h, 25.000 vermelho 12 h, 1.000 roxo 1 h, 250 azul 20 min).
- `ServerScriptService/DonationService` (igual nos dois lugares): soma por jogador, soma do ranking e lista das compras; recibo repetido conta uma vez.
- `ServerScriptService/DonationServer` (base): publica os dados em `ReplicatedStorage/DonationData`, monta `Workspace/PodiumStatues` e `ServerStorage/TopDonorR6`.
- `StarterGui/DonationGive`, `DonationRanking`, `DonationGlobal` (SurfaceGui) e o `DonationClient`.
- `Workspace/rankingprincipal`: pódios `Podium1` a `Podium3` e molduras, só peças retas.

## Regras
- O destaque vencido volta ao seu lugar pela hora, em verde. Mais caro em cima. No máximo 100 linhas.
- Posição exata até 5.000; depois disso mostra `#5,000+`.
- Os bonecos do pódio têm o atributo `Statue`: a arma ignora.
- O bot do tutorial usa `TopDonorR6` (sempre R6); sem doador, usa o boneco de antes.
- Passe comprado no site do Roblox, fora do jogo, não conta.
- `ServerStorage/TestReceipt` só existe no Play em memória, para testar recibos sem comprar.

## Testado e não testado
- Testado: recibos falsos de todos os valores, repetição, ordem e vencimento dos destaques, 130 compras, rolagem com roda e toque, botões com mouse, toque e arma na mão, pódio, bot levando dano, arma ignorando o pódio.
- Não testado: compra de verdade, quadros entre dois servidores publicados, compra de passe no lobby.

## Outdoors claros, pódio 1 e botão do dono (D-330, D-334)

- **Madeira clara e acinzentada** na moldura, nos postes e na tela (as telas não têm fundo próprio: aparece a madeira da peça). Faixas de título em marrom-acinzentado; linhas da lista quase transparentes.
- **Símbolo:** `DonationConfig.Sign` (o mesmo da SHOP) colado à esquerda do número, no mesmo texto. As cores de prioridade só existem no GLOBAL; os 6 botões do DONATE são verdes.
- **GLOBAL:** dois postes atrás, seis braços com chapas de ferro presos nas costas do quadro, mãos-francesas, travessas em X e escoras.
- **Pódio 1:** trono com estofado em losangos, colunas, frontão, coroa e escudo com o número. `Stand1`, `Number` e `NamePlate` continuam com os mesmos nomes (o servidor usa).
- **CLEAR MY ROBUX** (SETTINGS, só o criador): `CreatorClearDonations` chama `DonationService.clear`.
- **Som de compra nova no GLOBAL:** 5 opções em `Workspace/VitrineSonsGlobal` (1 CASH REGISTER, 2 COINS ON WOOD, 3 SPARKLE BELL, 4 QUARTERS IN SLOT, 5 GIANT COIN). Falta o usuário escolher; não está ligado ao jogo.
- **Testado (2026-12-31, só na memória do teste):** as quatro cores, compra repetida, limpar, compra depois de limpar, estátuas, PC e Galaxy A16 simulado; o botão 10 do DONATE abriu a janela de compra certa e cancelar não comprou. **Não testado:** compra real e servidor publicado.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas - Planejado]]
