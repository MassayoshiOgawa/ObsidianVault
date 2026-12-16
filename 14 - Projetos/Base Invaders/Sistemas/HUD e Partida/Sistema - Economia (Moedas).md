---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-16
atualizado: 2026-12-16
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

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
