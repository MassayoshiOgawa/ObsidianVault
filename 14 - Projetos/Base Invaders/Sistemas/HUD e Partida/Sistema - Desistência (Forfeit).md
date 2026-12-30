---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-27
atualizado: 2026-12-27
resumo: Botão FORFEIT do dono da base para encerrar a partida quando todos os defensores já morreram (D-291).
tags: [roblox, sistema, base-invaders]
---
# Sistema - Desistência (Forfeit)

## Regra (D-291)
O botão **FORFEIT** aparece só para o dono da base, só quando **todos os defensores daquela partida** estão mortos ou saíram. Dois toques confirmam. Os atacantes vencem na hora; recompensa, tela de resultado e rematch seguem o fim normal ([[Sistema - Partida (Papéis, Timer e Fim)]]). Matar todos os defensores continua **não** acabando a partida sozinho.

## Como funciona
- `MatchQueueServer`: a função `forfeiter` diz quem pode desistir; `checkEnd` marca o atributo `CanForfeit` no dono; `finish` e `cleanupMatch` limpam. Remoto `MatchRemotes/ForfeitMatch`: o servidor confere tudo de novo.
- `MatchClient`: o botão segue **só** o atributo `CanForfeit` (assim não aparece na luta do tutorial).
- Tela: `StarterGui/MatchHudGui/Forfeit`. Valores e textos em `MatchConfig` (`ForfeitConfirmSeconds`, `ForfeitMinTapGap`).
- Cópia dos scripts de antes: `ServerStorage/OldTemplates_Backup/Scripts_antes_D291`.

## Testado no Studio (2026-12-27)
Um jogador só, em modo memória, no PC e no celular simulado (Galaxy A16): não aparece vivo e o servidor recusa o pedido; aparece ao morrer; primeiro toque pede confirmação e volta em 3 s; dois toques a menos de 0,4 s não confirmam; confirmar dá DEFEAT com o motivo, moedas de derrota e REMATCH; a rodada seguinte (aceitando o rematch, só no PC) começa sem o botão. A regra de "todos os defensores mortos" com dois defensores foi conferida por simulação da função (8 casos certos).

## Não testado
Dois ou mais jogadores: botão escondido com um colega vivo, tela VICTORY do atacante, recusa de quem não é o dono, rematch com atacante. Jogo publicado e celular de verdade.

Relacionados: [[Sistema - Partida (Papéis, Timer e Fim)]] · [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
