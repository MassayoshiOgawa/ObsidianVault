---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-12
atualizado: 2026-12-12
resumo: A partida de ataque: papéis, timer, diamante (pegar, carregar, soltar), mortes, espectador, vitória e derrota e volta ao Lobby (Fase 7B)
tags: [roblox, sistema, base-invaders]
---
# Sistema - Partida (Papéis, Timer e Fim)

## O que o usuário disse (D-140, 2026-12-12)
- Depois de testar o matchmaking: o atacante não via o prompt do diamante; ninguém se dava tiro; após o teleporte seguiam o botão Start Match e a hotbar; a câmera tinha de ser em primeira pessoa; faltavam o dano menor do defensor nas próprias armadilhas e a torreta focar só o atacante; faltava o **timer no topo** e o **fim da partida** que já estava no Vault.
- Duração **3, 4 e 5 min por tamanho** da base (D-087); depois da tela de resultado todos **voltam ao Lobby em 10 s**; **sem recompensas** por enquanto (P-004 aberta); todos **começam com a pistola** na mão.
- Regras já decididas antes (D-041, D-071 a D-074, D-086 a D-089): primeira pessoa travada, 1 e 2 trocam de arma, morreu = espectador, quem sai conta como morto, diamante de 3 s no prompt, cai 2x2x2 ao morrer, nada avisa os defensores.

## Causas dos erros do teste (eu achei)
- A chave de teste `TestOwnerIsAttacker` estava ligada e **salva no lugar**: o dono contava como atacante (a torreta mirava nele e não tinha o menos 75% das armadilhas). Agora está desligada; só se liga em runtime.
- Nada atribuía o atributo `Role`: sem Role todos eram atacantes. Agora o servidor da fila atribui `Role` = `Attacker` ou `Defender`.
- O prompt do diamante só era ligado durante o teste da base.

## Como funciona
- `MatchQueueServer` (servidor) comanda a partida: ao fim da contagem, atribui papéis, liga `MatchPlaying`, tira as ferramentas de construção, põe a pistola na mão (`EquipWeapon`), liga as armadilhas, guarda o layout da base e roda o laço (tempo, diamante).
- Defensores = a party do dono; atacantes = quem chegou por teleporte. Defensor vence por **tempo** ou com **todos os atacantes mortos**; atacante vence **só levando o diamante a até 16 studs do spawn** (D-142: matar todos os defensores **não** acaba a partida).
- Diamante: o atacante vivo segura o prompt (3 s); a peça some da base e ele passa a carregá-la (aviso só para ele). Se morrer ou sair, cai uma cópia 2x2x2 que flutua e gira; qualquer atacante vivo a pega passando a 5 studs; se o ponto de queda estiver mais de 60 studs abaixo do lugar original (vazio), ela volta ao lugar original.
- Morte: `MatchDead`; sem renascer na partida (`CharacterAutoLoads` desligado). Cliente (`MatchClient`): espectador de um colega vivo (botão NEXT) ou câmera livre se o time todo morreu.
- Fim: tela VICTORY/DEFEAT com o motivo e a contagem; depois TeleportAsync ao Lobby (`mode = lobby`); no Studio só limpa. A base volta ao layout do início e o autosave fica bloqueado durante a partida (`MatchDirty`).
- Cliente: timer e papel no topo; Start Match e hotbar escondidos; primeira pessoa travada; tecla 1 pistola, 2 rifle; o diamante só aparece para atacante vivo.
- Chaves de teste (ReplicatedStorage, deixar desligadas): `TestMatchSeconds`, `TestKeepMatchOpen`, `TestStartNow`.
- Valores em `ReplicatedStorage/MatchConfig` (`MatchSeconds`, `EndScreenSeconds`, `SpawnRadius`, `Drop*`).

## Testes (Studio, sozinho, PC)
Passou: papéis, pistola e sem hotbar/Start; timer; pegar o diamante e vencer ao chegar no spawn (VICTORY); morrer carregando (cai 2x2x2, câmera livre); fim por tempo (DEFEAT, 10 s); limpeza (base, ferramentas, respawn); defensor sem prompt do diamante; defensor conta como defensor das armadilhas.
Não testado: dois jogadores de verdade (tiros entre os times, pegar o diamante largado, espectador de colega, torreta mirando só o atacante em campo), celular, teleporte real ao Lobby, o diamante largado no vazio.

## Não dito e pendências
Recompensas (P-004); dano menor das armas do defensor (I-043, só ideia); dia/noite da partida (`MatchNight`); tamanho de base refeito (I-066).

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]

## Depois do primeiro teste online (D-142 e D-143, 2026-12-12)
- **Fim:** matar todos os defensores não encerra mais a partida (muda o D-073); só o diamante no spawn, o tempo ou a morte de todos os atacantes.
- **Botão BACK TO THE LOBBY** para quem morreu: na posição da hotbar, metade da largura; manda só aquele jogador ao Lobby (`MatchRemotes/LeaveMatch`); no Studio não faz nada. O espectador (NEXT) fica logo acima.
- **Blocos de spawn (I-072, D-143):** `MainSpawn` (amarelo 6x1x6, 1 por base, obrigatório no START TEST) e `MySpawn` (azul 2x1x2, 1 por jogador, `PerPlayerLimit`); na partida cada defensor nasce no seu `MySpawn` ou no principal (`defenderSpawnCFrame` no `MatchQueueServer`); no teste da base nada muda. O bloco guarda `BuilderUserId`.
- Testado no Studio sozinho: colocar, limites, cor e decal, defensor teleportado ao spawn pessoal. Não testado: dois jogadores, spawn destruído, celular.
