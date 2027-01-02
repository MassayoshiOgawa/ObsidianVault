---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-16
atualizado: 2027-01-01
resumo: Moedas dos jogadores: recompensa por partida, armazenamento e exibição (D-200)
tags: [roblox, sistema, base-invaders]
---
# Sistema - Economia (Moedas)

## O que existe (D-200)
- Recompensa no fim da partida: vitória = 120 moedas, derrota = 20 (`EconomyConfig.WinReward` / `LossReward`). Todos os que estavam na partida desde o início e ainda estão no servidor recebem pelo próprio resultado (atacante ganha se o ataque venceu, defensor se a defesa venceu). Quem saiu no meio não recebe.
- Pagamento em `MatchQueueServer` (função `finish`), chamando `EconomyService.add`.
- Armazenamento: DataStore `PlayerEconomy_v1` (no Studio vira `Studio_PlayerEconomy_v1`), chave `u<UserId>`, valor `{coins = n}`. Mesmo DataStore nos dois lugares. Toda mudança usa `UpdateAsync` na hora (`add` e `spend`), então Lobby e jogo principal não se sobrescrevem. O saldo aparece no atributo `Coins` do jogador.
- Exibição: Lobby, campo de moedas do canto superior direito (`LobbyGui/CoinsDisplay`); jogo principal, aba SHOP do menu (`ShopClient`: saldo e "THE SHOP IS COMING SOON"); tela VICTORY/DEFEAT mostra `+N COINS` (`MatchClient`).
- Scripts nos dois lugares (cópias idênticas): `EconomyConfig`, `EconomyService`, `EconomyServer`.

## Testado
Saldo carregado, `add`, `spend` (e recusa por saldo insuficiente) no Play dos dois lugares; saldo formatado no Lobby e na aba SHOP.

## Não testado
Pagamento real no fim de uma partida; teleporte entre lugares com saldo; DataStore real (fora do Studio); celular.

## Não dito / próximos passos
A loja (o que vende, preços), onde gastar, se há limite de saldo, recompensa extra por abates ou outras fontes.

## Loja e saldo na tela (D-201)

- Aba SHOP (`StarterPlayerScripts/ShopClient`): grade de 3 colunas; cada cartão tem a imagem 3D estática do item (ViewportFrame com câmera que enquadra as peças) e o preço com a moeda embaixo; clicar escolhe o item (borda amarela) e mostra à direita imagem, nome, quantidade, descrição, preço e BUY. BUY só avisa "BUYING IS COMING SOON".
- Itens: `ReplicatedStorage/ShopConfig` (11 blocos placeholder: formas, tamanhos, cores e materiais; preços de 30 a 400).
- Moeda e formatação: `ReplicatedStorage/UI/CoinIcon` (`new` desenha a moeda do `EconomyConfig.CoinImage`, hoje rbxassetid://106953866143799; `format` põe vírgula nos milhares). Se o ID ficar vazio, desenha uma moeda de quadradinhos.
- Saldo: `StarterPlayerScripts/CoinHud`, canto inferior direito, tamanho em Scale copiado do quadro de referência do usuário (D-203), escondido durante a partida (atributo `MatchPlaying`).
- Testado no Play do jogo principal (captura de tela): grade, painel, saldo com vírgulas e a imagem da moeda carregada. Não testado: celular, rolagem da grade com todos os 11 itens, o Lobby com a nova imagem (só o ID foi copiado para o `EconomyConfig` de lá; o campo de moedas do Lobby continua o antigo).

## Ajustes da loja e do menu (D-202)

- Menu (`ReplicatedStorage/UI/MenuShell`): janela de projeto 912 x 750 (`HudConfig.MenuWindowWidth/Height`), dentro da moldura `WindowFrame` em Scale (`HudConfig.MenuFramePC` 0,54 x 0,80; `MenuFrameTouch` 0,72 x 0,94) com `UIAspectRatioConstraint`. `rescale` põe o UIScale da janela em `moldura.AbsoluteSize.X / 912`. Abas: altura 73, texto 26, margens 25.
- Loja (`ShopClient`): colunas 4 (PC) ou 3 (toque), células em Scale de largura e 136 de altura; painel de detalhes `ShopDetail` fora da página que rola, visível só com a aba SHOP; imagem, nome, quantidade, descrição e preço em lista, BUY no fim.
- Testado no Play (PC): 4 por linha, detalhes parados, moldura 1037 x 853 px na tela real. Não testado: celular (3 por linha e moldura 72% x 94%), rolagem com muitos itens, as abas SETTINGS e SAVES na janela nova (só vistas na captura, sem uso).

## Altura da barra do saldo (D-203)

Pedido do usuário (2026-12-17): a barra escura do saldo tem a mesma altura da moeda (antes 66% do quadro; agora 100%). O número ficou em 76% da altura da barra.

## Loja real (D-231)

A aba SHOP vende itens reais (ver D-231): `ReplicatedStorage/ShopConfig` (SecurityDoor 2.000 x1, Trapdoor 400 x5, BreakableBlock 300 x20, Truss 200 x10), compra pelo RemoteFunction `ShopBuy` tratado em `ServerScriptService/ShopServer`, que chama `EconomyService.buy`. As compras ficam em `owned` no registro `u<UserId>` do DataStore da economia e viram atributos `Owned_<id>`. O item só aparece no catálogo de construção depois de comprado e a quantidade colocada nunca passa da comprada. Nota: o limite da base pequena para alçapão (2) continua menor que o de compra (5).

## Dispenser na loja e moedas do criador (D-232)

- Item novo na loja: Dispenser, 600 moedas, no máximo 2 (ver [[Sistema - Dispenser]]).
- O criador do lugar (game.CreatorId, só ele) sempre entra com pelo menos 999.999 moedas (o limite do jogo desde a D-294; antes 5.000.000): `EconomyService` sobe o saldo na carga (principal e lobby, cópia idêntica). No Studio isso vale só para o DataStore de teste (`Studio_PlayerEconomy_v1`); no jogo publicado vale para o DataStore real na próxima vez que ele entrar. Para tirar, apagar `OWNER_MIN_COINS` e o bloco que o usa em `load`.
- Teste de 2026-12-18: o saldo de teste ficou em 5.000.000 e sem compras (reposto por SetAsync no Studio_).

## Reset dos itens da loja (só o criador, D-245)

- Settings, bloco CREATOR TESTS, `RESET SHOP ITEMS` (segundo toque confirma). O `CreatorServer` confere no servidor se é o dono do jogo (`game.CreatorId`, 2730186661) e chama `Economy.returnAll`: compras a zero e moedas de volta na mesma gravação. Depois tira da base os itens comprados e esvazia o desfazer.
- Carregar um save antigo traz de volta os itens da loja que estavam nele. O Studio e o jogo publicado têm dados separados: resetar um não reseta o outro.
- Testado: conta das moedas com DataStore falso (com uma repetição) e a retirada da base com economia falsa (6 trusses não compradas ficaram; estação e câmera saíram), recusa durante teste. Não testado: o reset de verdade.
- **Pendente:** a cópia do `EconomyService` no lobby ainda não tem o `returnAll` (não faz falta lá; copiar quando o lobby estiver aberto, para as duas voltarem a ser iguais).

## Cópia do EconomyService no lobby (D-270)

O `EconomyService` do lobby é uma cópia mais antiga e curta: lá ele só mostra as moedas e preserva os outros campos do registro. As partes de Robux e do modo de teste (D-269, D-270) existem só no lugar das ilhas. Se o lobby ganhar loja, copie a versão das ilhas para lá.

## Developer Products (D-272)

- IDs em `ReplicatedStorage/RobuxConfig`: Extra Save Slot `3752322317` (49), More Recovery Storage `3752322666` (79). Passes continuam valendo 1 compra cada.
- Entrega: `RobuxServer` (`ProcessReceipt`) → `EconomyService.grantRobux` (recibo e +1 gravados juntos). Só o lugar das ilhas processa; compra pendente é entregue quando o jogador entra na base.
- `ShopClient`: depois de pago, o card espera o número novo (até 60 s) para não passar do limite.
- Correções da revisão: a espera zera quando uma janela nova abre (antes, comprar e depois cancelar prendia o botão por 60 s); o título do painel usa TextScaled com margem de 2 px (nome curto no tamanho de antes, nome longo cabe). A espera com o recibo ainda pendente não foi testada (no Studio a entrega é quase imediata).
- Teste no Studio: a janela diz "compra de teste"; o registro de teste (`Studio_...`) foi limpo depois.
- Os 2 passes antigos seguem à venda na página do jogo no Roblox (cada um vale +1); tirar da venda é escolha do usuário.
- Cópias antes: `OldTemplates_Backup/*_D272_before`.

## Compra sem espera (D-281)

`Economy.buy` não espera o DataStore: confere e aplica nos atributos na hora e põe a compra numa fila por jogador, gravada em seguida (cliques feitos durante a gravação vão juntos, no máximo uma gravação por segundo depois da primeira). Cada lote tem um identificador, então repetir não cobra duas vezes; falhou 30 vezes, devolve na tela. Toda gravação de um jogador passa por `locked()`, e todo número mostrado desconta o que está na fila. No cliente, o `ShopClient` conta o clique na hora e o `CoinHud` lê `CoinsExpected`.

Testado no Studio (com prefixo de banco de teste, depois restaurado): 10 cliques seguidos = 10 treliças e 2.000 moedas; rajada além do máximo recusada; sem moedas recusada; gravação falhando de propósito e depois voltando; prêmio de moedas no meio; compra feita logo antes de parar o Play ficou salva. **Não testado:** jogo publicado, celular, saída do jogador no meio de uma fila longa.

## Prêmio do tutorial (D-289, 2026-12-27)

200 moedas ao vencer o bot do tutorial, uma única vez por jogador (`TutorialConfig.Reward`; a confirmar pelo usuário, P-044).

## Limite de moedas (D-294, 2026-12-28)

- **Usuário disse:** ninguém passa de 999.999 moedas. `EconomyConfig.MaxCoins` (igual nos dois lugares).
- **Eu fiz:** o `EconomyService` corta no limite ao carregar, ao somar e ao gravar. Quem tem mais fica com 999.999 na próxima vez que entrar (hoje só o criador, com os 5.000.000 de teste).
- **Testado (só memória):** 5.000.000 virou 999.999; com o saldo no limite, a vitória de +120 deixou 999.999 na tela e no registro.
- **Atenção:** no limite, a tela de vitória ainda mostra `+120 COINS`, mesmo sem somar.

## Saldo só no menu e preços novos (D-311, D-312, 2026-12-30)

- A caixa de moedas do canto (`CoinHud`) saiu da tela; o saldo aparece só na barra do MENU.
- Preços: Surveillance Kit 800, Security Door 1000, Dispenser 400, Medkit 150, Trapdoor 120, Breakable Block 80, Truss 80.
- Bigger Party: Game Pass 2135427622, R$ 149. Developer Products conferidos: More Recovery Storage 3752322666 e Extra Save Slot 3752322317.

## Almofada na SHOP (D-329)

`Cushion`: 60 moedas, até 3 por jogador, começa em zero. Quem cai nela não se machuca (atacantes também).

## Destaque da Game Pass na SHOP (D-340)

Quando um botão leva à SHOP para mostrar uma Game Pass, o cartão e o botão de compra pulsam e piscam 3 vezes (0,5 s cada). Trocar de item ou de aba para na hora. `flashItem` no `ShopClient`. Testado no PC e no Galaxy A16 simulado.

## Armas à venda (D-348, 2026-12-31)

Cada arma é o item `Weapon_<Id>` (atributo `Owned_Weapon_<Id>`), comprado por `EconomyService.buy`. Preços em `LoadoutConfig`. O reset do criador devolve as moedas e tranca as armas.

## Imagem do item na loja do celular (D-364, 2027-01-01)

`ShopClient` (base e lobby), só em tela de toque: imagem com `DH` 130, quantidade `DText` 28, descrição 30. Testado no iPhone 17 Pro emulado: a imagem aparece nos dois lugares e as 14 descrições em português cabem (a maior usa 232 de 258 pixels).

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
