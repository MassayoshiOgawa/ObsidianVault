---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-16
atualizado: 2026-12-18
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
- O criador do lugar (game.CreatorId, só ele) sempre entra com pelo menos 5.000.000 moedas: `EconomyService` sobe o saldo na carga (principal e lobby, cópia idêntica). No Studio isso vale só para o DataStore de teste (`Studio_PlayerEconomy_v1`); no jogo publicado vale para o DataStore real na próxima vez que ele entrar. Para tirar, apagar `OWNER_MIN_COINS` e o bloco que o usa em `load`.
- Teste de 2026-12-18: o saldo de teste ficou em 5.000.000 e sem compras (reposto por SetAsync no Studio_).

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
