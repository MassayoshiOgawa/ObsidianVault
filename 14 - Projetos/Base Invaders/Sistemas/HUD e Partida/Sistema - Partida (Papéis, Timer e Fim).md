---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-12
atualizado: 2027-01-01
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
- Defensores = a party do dono; atacantes = quem chegou por teleporte. Defensor vence por **tempo** ou com **todos os atacantes mortos**; atacante vence **só levando o diamante a até 16 studs do spawn** (D-142: matar todos os defensores **não** acaba a partida sozinho; o dono pode encerrar pelo FORFEIT, D-291, [[Sistema - Desistência (Forfeit)]]).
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

## Depois do primeiro teste online (D-142 e D-143, 2026-12-12)
- **Fim:** matar todos os defensores não encerra mais a partida (muda o D-073); só o diamante no spawn, o tempo ou a morte de todos os atacantes.
- **Botão BACK TO THE LOBBY** para quem morreu: na posição da hotbar, metade da largura; manda só aquele jogador ao Lobby (`MatchRemotes/LeaveMatch`); no Studio não faz nada. O espectador (NEXT) fica logo acima.
- **Blocos de spawn (I-072, D-143):** `MainSpawn` (amarelo 6x1x6, 1 por base, obrigatório no START TEST) e `MySpawn` (azul 2x1x2, 1 por jogador, `PerPlayerLimit`); na partida cada defensor nasce no seu `MySpawn` ou no principal (`defenderSpawnCFrame` no `MatchQueueServer`); no teste da base nada muda. O bloco guarda `BuilderUserId`.
- Testado no Studio sozinho: colocar, limites, cor e decal, defensor teleportado ao spawn pessoal. Não testado: dois jogadores, spawn destruído, celular.

## Atacantes ao Lobby, defensores ficam (D-151, 2026-12-12; testado no Studio, sozinho, PC)
- **Usuário disse:** ao fim da partida, ganhe quem ganhar, só os atacantes vão ao Lobby; os defensores ficam no mapa para mexer na base e no MATCH SETUP; a hotbar só volta quando a partida acaba. Muda o D-140 ("todos voltam ao Lobby").
- **Não existe servidor de batalha separado (eu achei):** os atacantes são teleportados para o servidor reservado da base do dono; a partida acontece ali. Por isso basta não teleportar os defensores: o mesmo servidor volta a ser o de construção.
- **Como ficou:** depois da tela de resultado (10 s), `sendToLobby` manda só os atacantes (e tenta de novo a cada 10 s, 6 vezes, se o teleporte falhar; enquanto isso continuam travados e sem ferramentas). A base volta ao layout do início (continua validada). **Todos os defensores**, vivos e mortos, renascem no próprio My Spawn ou no Main Spawn (sem bloco de spawn, no spawn normal), recebem as ferramentas e a construção destrava. A tela dos defensores diz **BACK TO YOUR BASE IN n** (atacantes: BACK TO THE LOBBY IN n). Ao começar uma busca, o código de acesso do servidor é renovado (12 h), para buscar de novo depois da partida.
- No Studio (sem Lobby) o atacante de teste é solto como antes.
- **Testado:** partida curta só com o dono (defensor): hotbar escondida na partida, VICTORY com BACK TO YOUR BASE, renascimento no spawn normal, 4 ferramentas de volta, hotbar visível, base com os mesmos 18 itens, console limpo. **Não testado:** atacante real indo ao Lobby (precisa publicar), renascimento no My Spawn/Main Spawn depois da partida (a base de teste não tinha bloco de spawn), 2 jogadores, celular.
- **Causas dos erros (eu achei, 2026-12-12):** o convidado construía na busca porque o servidor lia `InBaseTest` em vez de `BuildLocked` (D-149).

## Ajuste 2026-12-17 (D-217)

- Se todos os defensores saírem, a partida acaba na hora com vitória dos atacantes (`MatchQueueServer.checkEnd`, texto `ReasonDefendersLeft`). Feito, não testado no Play.

## Loading dos atacantes ao voltar ao lobby (D-224)

Ao receber `Ended`, o `MatchClient` de quem tem `Role = Attacker` cria a `LoadingScreenUI` (ReplicatedFirst) escondida, com o texto `Texts.LeavingToLobby` ("GOING BACK TO THE LOBBY"). Quando a contagem mostra 1 começa o fade (`MatchConfig.LeaveFadeSeconds = 0,7`), de modo que a tela está 100% antes do 0. Some no reset da partida. O teleporte continua saindo com `LobbyLeadSeconds = 2` restantes. Não testado no Play (precisa de partida completa).

## Rematch (D-234, D-235, I-105)

Votam o dono da base e todos os atacantes que estão no servidor ao fim da partida; 15 s (`MatchConfig.RematchSeconds`). Resolução em `resolveRematch` (MatchQueueServer): dono recusou ou saiu = fluxo antigo; dono aceitou = base restaurada, quem não aceitou vai ao lobby e a vaga volta para a fila; sem recusas a rodada recomeça em 3 s; com recusas a fila reabre (fases joining e loading) esperando substitutos. Recompensa: `rewardFor`, metade por rematch, arredondando para baixo, valor 1 vira 0 (120/20, 60/10, 30/5, 15/2, 7/1, 3/0). Cliente: botão `RematchButton`, `Votes` e `Next` dentro de `MatchResultGui/Result/Box`; eventos `RematchVotes` e `RematchLeave` no `MatchEvent`; remoto `RematchVote`. Testado só sozinho no Play (aceitar reinicia; +20 depois +10). Falta: recusa de atacante com substituto, vários jogadores, celular.

## Teste de validação: ajustes de D-236

Usuário disse (checklist de D-236): trancar/destrancar porta conta como mudança e exige revalidar; CANCEL TEST não teleporta; no teste ninguém sobe treliça; os testadores ficam 1,3x maiores; só o dono vê START MATCH durante o teste; Day/Night travado durante o teste.
Como funciona: a impressão digital da base usa `snapshotJson(ownerId, "lock")` (a porta trancada entra, aberta não) e `watchDoor` chama `onBaseEdit` quando `IsLocked` de uma porta muda; `release(cancelled)` só manda ao spawn se o teste NÃO foi cancelado; `lockJump` desliga `Climbing` e faz `ScaleTo(escala * MatchConfig.TestScale)` (1,3) com `PivotTo` +1,5 em Y, `unlockJumps` devolve; `MatchSetupClient.refreshVisible` esconde START MATCH se `BaseTestActive` e não for o dono; `SettingsClient.lightLocked()` deixa Day/Night sem efeito e apagados durante o teste.
Testado no Play sozinho: escala 1,3, Climbing desligado e restaurado, cancelar mantém a posição, trancar porta zera `BaseValidated`. NÃO testado: START MATCH visto por outro jogador.

## Porta trancada e destrancada volta a valer (D-236)

Usuário disse: se o jogador valida a base, tranca uma porta e depois destranca, a base voltou ao que era e ele não precisa testar de novo.
Como funciona: já era assim, sem mudar código. `onBaseEdit` desliga `BaseValidated` na hora e, 0,4 s depois da última mudança, compara a impressão digital atual (`snapshotJson(ownerId, "lock")`) com a validada; se for igual, liga de novo. Trancar derruba, destrancar de volta restaura.
Testado no Play: teste completo até validar (`BaseValidated` true), trancar (false), destrancar (true após 1 s).

## Brechas anti-jogo e pegadas (D-237)

Movido para [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Partida (Anti-jogo e Pegadas)]] em 2026-12-27.

## Dia e noite, espectador e portas (D-253)

- A partida usa o DAY/NIGHT do anfitrião: atributo `MatchNightOn` (MatchQueueServer), lido por `LightConfig.isNight()`; os botões DAY/NIGHT das opções ficam travados na partida. Testado no Play (noite e volta ao dia).
- Espectador vê clarão, fumaça e cápsula na arma desenhada na tela dele. **Não testado** (precisa de 2 jogadores).
- Porta comum: abrir ou fechar também exige visão livre (parede no meio bloqueia). Testado no Play.

## Teste da base: tempo, mouse e pulo (D-255)

- `MatchConfig.TestSeconds = 90`.
- No PC, durante o teste, o canto mostra "PRESS Z TO UNLOCK THE MOUSE" (`MouseGui/MouseHint`); Z solta e prende o mouse (`MouseGui/MouseFree`, botão `Modal`). Desde a D-265 vale também na partida e na tela final (`MouseUnlockClient`).
- **Pulo baixo depois do teste (relato do usuário):** `unlockJumps` devolvia o pulo e só depois voltava o tamanho do personagem; `Model:ScaleTo` também encolhe `JumpHeight` e `JumpPower`, e o pulo ficava em 5,5 studs em vez de 7,2. Agora o tamanho volta primeiro. Medido com um boneco no Edit.

## Testes de D-255 (2026-12-24)

Relógio de 1:30; Z solta o mouse, clique em START MATCH e em CANCEL TEST reais; pulo de 7,3 studs antes, depois de cancelar e depois de o tempo acabar. Armadilha: se a tela do Studio emula 1920 x 1080, as coordenadas do mouse simulado são as dela, não as da captura.

## Dois spawns (D-257, 2026-12-24)

- Nomes em `MatchConfig`: `NormalSpawnName`, `AttackerSpawnName`, `AttackerSpawnGap`. `MatchQueueServer.placeAttacker` põe o atacante no lugar dele ao chegar, na revanche e no começo da partida; `BaseTestServer.spawnPoint` usa o normal.
- Tempo: Small 200 s, Medium 260 s, Big 320 s.
- **Testado no Play (sozinho):** nascer no normal; validação começa no normal, não aceita entrega no spawn dos atacantes e aceita no normal; partida com 200 s; atacante no meio do spawn fundo, virado para a rampa; **entrega na partida: spawn normal (D-259; testado: no fundo não vale, no normal dá VICTORY)**; revanche (vivo e morto) renasce no fundo; diamante de quem morre na área funda fica lá; de quem cai no vazio volta para a base; agachar na partida 11,2 para 5,6. **Não testado:** dois jogadores, celular.
- **Dica de teste sem tocar nos dados reais:** no Edit, trocar `ValidationStore` por `""` (vira memória) e as recompensas do `EconomyConfig` por 0, iniciar o Play, e devolver os valores 12 s depois; o Play fica com a cópia. O prompt do diamante só aparece com o diamante na tela.

## Z solta o mouse na partida e no fim (D-265, 2026-12-24)

Movido para [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Organização da Tela (HUD)]] em 2026-12-24.

## Portas e skin no teste da base (D-345, 2026-12-31)

- **Portas** (`DoorServer`): abrem e fecham no teste; a trancada continua fechada. A folha fica sem colisão enquanto gira e só volta a ser sólida sem corpo dentro (`setGhost`, `solidWhenFree`). `BaseTestServer.finish` chama `ServerStorage/RestoreTestDoors`, e as portas voltam sem recarregar a base.
- **Cabeça pequena e cabelo alto:** o teste aumenta o corpo 1,3x; cabelo que chegava depois vinha no tamanho normal e encolhia para 77% no fim. Agora o corpo só cresce depois do `CharacterAppearanceLoaded` daquele corpo (ou 10 s). `HasAppearanceLoaded` não serve: fica verdadeiro depois do primeiro corpo.
- **Efeito na partida:** a rota validada pode ter portas fechadas, e um defensor pode trancá-las; cada uma cai com 3 tiros (D-346) de um atacante que chega a 11 studs dela (D-359).
- **Barra da volta ao lobby:** `LoadingScreenUI/LoadingScreen/Root/Track/Fill` tinha proporção 34,56; o certo é 9,14.
- **Loja:** `RobuxCard/Inner/Strip/Price` com `Grow` e `Inset 6,6` (dois lugares); `ShopDetail/Buy` com margem.
- Cópias de antes: `OldTemplates_Backup/Tutorial_Loja_Portas_antes_D345`.
- **Testado (Play, 1 jogador):** abrir, passar e validar pela porta; porta trancada; ficar no caminho da folha; renascer no teste com cabelo; cancelar. **Não testado:** avatar do amigo, 2 testadores, celular de verdade.

## START MATCH e menu na partida (D-367, 2027-01-01)

- `MenuShell.onlySettings()`: verdadeiro para quem tem `MatchAttacker` ou com `MatchPlaying`. Esconde START MATCH, SHOP e SAVES; se a loja estava aberta, passa para SETTINGS. O servidor marca `MatchAttacker` assim que o atacante chega.
- **Testado sozinho:** construindo (tudo aparece), atacante antes e durante a partida, defensor durante e depois. **Não testado:** chegada de atacante de verdade pelo lobby.

## Cancelar o rematch (D-376, 2027-01-01)

- Depois de aceitar, o botão vira **CANCEL REMATCH** (`MatchClient`, com 0,5 s contra toque duplo). O cliente manda `RematchVote:FireServer("cancel")` e o `MatchQueueServer` apaga o voto.
- Teste sozinho: atributo `TestRematchExtraVoter` no `ReplicatedStorage` (só no Studio, em runtime) soma um votante que nunca responde.
- **Testado no Studio:** aceitar (1 de 2), cancelar (0 de 2), tempo acabar sem rodada nova. **Não testado:** dois jogadores de verdade, celular.
- **Caminho normal depois da mudança:** aceitar, cancelar e aceitar de novo inicia a rodada nova (0 erros no cliente e no servidor).
