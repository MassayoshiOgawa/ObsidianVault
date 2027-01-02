---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-31
atualizado: 2026-12-31
resumo: Botões EXIT, END MATCH, PLAY AGAIN e RETURN, último segundo e saída suave do carregamento (D-347)
tags: [roblox, sistema, base-invaders]
---
# Sistema - Fim de Partida (EXIT e END MATCH)

## Como funciona (D-347, 2026-12-31)
- Mouse solto na tela de resultado (D-346).
- **EXIT:** atacante sozinho ou líder da party; o líder leva todos. Membro da party só vê REMATCH.
- **END MATCH:** só o dono da base; encerra na hora, mesmo que outros não tenham votado.
- **Sem atacantes:** REMATCH vira PLAY AGAIN (abre a busca) e END MATCH vira RETURN (fecha e volta a construir), com troca suave do texto.
- **Último segundo:** votos travados (`MatchConfig.RematchLockSeconds`) e carregamento para o atacante que vai embora.
- **Party:** `sendToLobby` manda o grupo junto, com `leaderId` e `members`, e o lobby remonta a party.
- **Carregamento:** `LoadingScreenUI.leave` e `fade` (nos dois lugares): título e barra deslizam, depois o fundo some. Causa do corte antigo: a transparência do CanvasGroup só valia para o fundo.
- Scripts: `MatchQueueServer` (remotos `ExitMatch`, `EndMatch`), `MatchClient`, `MatchConfig`, `LoadingScreen`, `ArrivalScreen`.
## Testado (Studio, sozinho)
EXIT, RETURN, PLAY AGAIN, END MATCH com atacante presente, último segundo, telas de membro da party e de convidado, Galaxy A16 simulado na tela final, saída do carregamento.
## Não testado
Segundo jogador e party reais, teleporte real.
Relacionados: [[Sistema - Partida (Papéis, Timer e Fim)]]
