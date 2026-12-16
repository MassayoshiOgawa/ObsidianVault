---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-12
atualizado: 2026-12-16
resumo: Pareamento de atacantes com bases na fila: Start Match, fila por tempo, mínimo e máximo de atacantes, contagem e viagem; o que o usuário disse, o desenho, o que falta decidir
tags: [roblox, sistema, base-invaders]
---
# Sistema - Matchmaking (Pareamento)

> Sistema **sensível e volátil**: lido por IAs em chats novos. Este é o **ponto de entrada**. O que o usuário disse fica separado do que eu escolhi. Código (quando existir): `Mapa de Código - Matchmaking`.

## O que o usuário disse (2026-12-12)
- **Pôr a base na fila (D-110):** quando o jogador **não segura nenhuma ferramenta**, aparece um botão **Start Match** na **esquerda, no meio** da tela; em cima do texto vai uma imagem (a decidir depois).
- **Opções do host** (já ditas antes): mínimo e máximo de atacantes; se o ataque é de **dia ou de noite** (vale a escolha da partida, não o dia/noite de teste da construção).
- **Início da partida:** ao chegar o **mínimo** de atacantes começa uma **contagem curta** para entrar mais gente, até o **máximo**; então todos viajam (D-111).
- **Fila:** a base **fica na fila sem limite de tempo**; **quanto mais tempo na fila, mais prioridade**. Se duas bases querem atacantes e têm **requisitos mínimo e máximo parecidos**, a que espera há mais tempo é atendida primeiro (D-112).
- **ATTACK (D-113):** o atacante não escolhe base; entra na **base com vaga que espera há mais tempo**; a **party de atacantes entra junta**.
- A party vale para atacar, construir e defender (D-101). Limite da party: 4, ou 6 com game pass (D-104, D-086).
- O conceito de base **Small, Medium e Big será refeito** (I-066, I-067): a base cresce com moedas, de 4 em 4 studs por lado. O tempo da partida por tamanho (D-087) precisa ser redefinido.
- Servidor da partida: **novo para todos**, base carregada do save, o de construção fecha (D-086). Tempo máximo; quem sai conta como morto; defensores vencem se o tempo acaba; atacantes vencem levando o diamante ao spawn (D-086 a D-089).

## Fluxo completo do defensor (decidido em 2026-12-12, D-110, D-114 a D-117)
1. Sem ferramenta na mão, aparece **Start Match** (esquerda, meio).
2. **Configuração:** dia ou noite do ataque e atacantes mínimo e máximo, por controle de intervalo (arrastar bolinhas, de 1 a 6). Intervalo entre 4 e 6 mostra o aviso de que a busca pode demorar (exige game pass).
3. **Teste de validação** (Fase 5B, D-115): o dono nasce como atacante, entra, anda e segura 3 s o diamante, dentro de um tempo máximo (3 min, provisório); **sem dano de nenhuma fonte**; refeito sempre que a base mudar.
4. Base **válida entra na fila e fica travada**; o botão vira **CANCEL MATCH** (destrava; precisa de novo teste se mudou).
5. Pareamento (abaixo); ao começar, defensores (a party do dono inteira, até o limite) e atacantes viajam para o servidor novo da partida.

## Fluxo do atacante (D-113, D-116)
ATTACK abre a **tela de busca** com o status do rodapé e **botão de minimizar** (mexer em loadout, loja etc.); durante a busca **não pode construir** (e outras restrições). Party de atacantes entra junta; o aviso de game pass vale também para o atacante (intervalo 4 a 6).

## Ideias ligadas (não são regra)
I-064 botão "estou pronto" (só se precisar) · I-065 multiplicador de recompensa para o time menor · I-068 filtros do atacante · I-066/I-067 expansão por moedas.

## Desenho proposto (escolha minha, a confirmar)
- **Fila de bases (defensores):** cada base em fila tem `queuedAt`, `minAttackers`, `maxAttackers`, `time` (dia/noite), vagas já tomadas, id do servidor de construção. Guardada no `MemoryStoreService` (SortedMap por `queuedAt`), pois os lobbies são servidores diferentes.
- **Fila de atacantes:** só existe enquanto procuram; cada grupo (party ou solo) tem tamanho `n`.
- **Escolha da base:** para um grupo de tamanho `n`, entre as bases com vaga para `n` (`atuais + n <= max`), pega a de **menor `queuedAt`** (a mais antiga). Empate: a que já tem mais atacantes.
- **Prioridade entre bases parecidas:** "parecidos" = faixas [min, max] que se sobrepõem; vale o tempo de fila.
- **Começar:** a base com `atuais >= min` começa a contagem (15 s, provisório); ao zerar ou ao encher o máximo, cria o servidor reservado da partida e teleporta defensores e atacantes (a party junta).
- **Falhas a tratar:** atacante cancela na fila; defensor cancela ou sai; base cai; teleporte falha; lobbies concorrentes pegando a mesma vaga (usar atualização atômica do MemoryStore).

## Falta decidir (perguntar só ao implementar)
Tempo máximo do teste de validação (3 min provisório); aparência de Start Match e da tela de busca; o que o atacante filtra (I-068); tempo da partida depois que Small/Medium/Big acabar; recompensas de cada lado (Fase 9); como contar "defensores" quando a party de defesa é maior que o limite.

## Fila de pareamento: como ficou (implementado em 2026-12-12, D-131 a D-133)
Dono (Ilhas): START MATCH com a base validada grava a base na fila (MemoryStore) e mostra a faixa SEARCHING FOR ATTACKERS com CANCEL. Atacante (Lobby): ATTACK procura a base mais antiga com vagas para a party inteira, reserva as vagas e, com o mínimo atingido, todos são teleportados para o servidor reservado da base (a base já está carregada ali); contagem de 15 s e a partida começa (armadilhas ligadas, atacantes soltos no spawn). Construção travada na fila e na partida. Testado no Studio: reservas (cabe, não cabe, party inteira), contagem, cancelar antes e depois, base editada recusada, chegada de atacante congelada. **Não testado:** teleporte real entre lugares, vários servidores, celular. Falta: limite de jogadores do lugar das Ilhas (Game Settings: dono + party + até 6 atacantes), publicar os dois lugares, vitória e derrota (Fase 7B), dia/noite da partida (MatchNight ainda não é aplicado).


## Teste da base: como ficou (implementado em 2026-12-12, D-127 a D-129)
START TEST (só o dono, com Diamante colocado) leva a party ao spawn do Workspace com as armadilhas ligadas e todos como atacantes. Dano de qualquer tamanho devolve ao spawn; quem segura o diamante 3 s valida a base para todos (pop-up BASE VALIDATED!, 1,5 s depois todos ao spawn). 60 s sem ninguém pegar = pop-up de base inválida. Depois a base é restaurada. A validação fica salva (DataStore) como impressão digital do layout: sair e entrar não pede de novo; qualquer edição invalida. É exigida para hospedar: START MATCH confere a validação na hora e a busca cai se a base mudar (D-129, D-149, D-150).
Não dito (decidi eu, rever): texto dos pop-ups; o teste não impede o dono de ser o único participante; trocar de save invalida (o layout muda) e voltar ao save testado revalida; um teste de cada vez por servidor.

Sem Diamante ou sem Main Spawn, o START TEST não começa (D-154): o servidor manda `TestEvent` "Missing" com o item; o cliente fecha a janela, mostra o pop-up com os textos atuais e o `BuildState.setHighlight` faz a barra de construção abrir a aba Utilities, selecionar o item e piscar o quadro vermelho "Alert" até ele ser colocado. Diamante primeiro, depois o Main Spawn.

## Pop-up pós-validação (implementado e testado em 2026-12-12, D-130)
Depois de BASE VALIDATED!, só o dono vê um pop-up grande no centro (BASE VALIDATED: "YOUR BASE IS READY...") com **NOT NOW** e **START MATCH**. NOT NOW só fecha. Com a base validada, o botão da janela MATCH SETUP vira START MATCH (volta a START TEST se a base for editada); tocar nele ou no do pop-up mostra por enquanto "MATCHMAKING IS COMING SOON." (a fila é a Fase 7). Testado no Play com cliques reais (PC); a validação sobreviveu a um novo Play. Não testado: celular, 2 jogadores.

## Trava da construção na busca e base alterada (D-149, D-150, 2026-12-12; testado no Studio, sozinho, PC)
- **O que o usuário viu:** com a busca por atacantes ligada, um convidado da party ainda construía. **Causa (eu achei):** o `BuildServer` e o `BuildHistory` conferiam o atributo antigo `InBaseTest`, que nada liga desde D-131; a trava `BuildLocked` nunca foi lida pelo servidor, então colocar bloco não era travado nem na busca nem no START TEST.
- **Como ficou:** com `BuildLocked` (teste da base, busca, contagem, partida, atacante esperando) ou `MatchPlaying`, o servidor recusa colocar, apagar, esticar, mover, girar, desfazer/refazer, REMOVE ALL e os saves LOAD e NEW (aviso "Not while the base is locked"). O servidor tira a ferramenta de construção da mão (`MatchQueueServer.lockParty`, `onAttacker`, `BaseTestServer.begin`); o cliente esconde a hotbar e as teclas 1 a 4 não fazem nada.
- **Base alterada durante a busca:** a cada volta da fila (3 s), antes da contagem, o servidor confere se a base ainda é a validada; se não for, a busca acaba e a party vê **BASE CHANGED - TEST IT AGAIN.** A regra "mexeu na base, refaz o teste" já existia (impressão digital, D-128).
- **Testado:** hotbar e painel somem ao começar a busca, ferramenta guardada, tecla 1 não equipa, colocar e apagar recusados pelo servidor, busca cancelada em ~4 s com o aviso, hotbar de volta. **Não testado:** convidado real da party (2 jogadores), celular, LOAD bloqueado na busca.

## Filtro do atacante por defensores (D-187, 2026-12-15)

Usuário disse: o atacante também filtra, como o defensor filtra atacantes. De 1 a 6 defensores, com aviso a partir de 5. No Lobby, o botão ATTACK abre a janela de filtro (faixa MIN e MAX, padrão 1 a 4) e SEARCH envia a faixa ao AttackServer. A entrada da base na fila ganhou defenders (dono mais party), renovado pela base. Entrada sem o campo passa pelo filtro. Valores em QueueConfig. Falta testar com 2 servidores reais.

## Espera dos atacantes: janela de 30 s e carregamento de 15 s (D-197, 2026-12-16)

Objetivo: a partida nunca começa antes de os atacantes terem carregado. Roda no servidor da base (`ServerScriptService/MatchQueueServer`, Ilhas); o Lobby não mudou (`AttackServer` continua teleportando quem reservou vaga assim que a base ganha `goAt`).

**Fases (campo `phase` da sessão):**
1. Espera (`nil`): abaixo do mínimo. Quem já está no servidor fica esperando sem limite; outros podem reservar vaga e entrar (o `goAt` fica ligado depois de atingir o mínimo uma vez).
2. Janela (`"joining"`, `MatchConfig.JoinWindowSeconds` = 30): começa quando as vagas reservadas (`claimed`) chegam ao mínimo. Mais atacantes podem chegar. Termina antes se o máximo encher. Se o total cair abaixo do mínimo, volta à espera e os 30 s recomeçam depois.
3. Carregamento (`"loading"`, `LoadSeconds` = 15): fecha as vagas (`host.state = "playing"`) e grava a lista `expected` (quem reservou, vinda de `host.parties`). Mostra LOADING PLAYERS carregados/total para atacantes e defensores. Acaba na hora quando todos da lista carregaram; senão a partida começa quando o tempo acaba.
4. Partida: quem estava na lista mas não chegou fica de fora; se chegar depois, `onAttacker` o manda de volta ao Lobby (`sendAway`). Depois de começar ninguém novo entra e a vaga não é reposta.

**Carregou** = o cliente do atacante termina de carregar o jogo, o personagem existe, a base ao redor do spawn foi transmitida (`RequestStreamAroundAsync`) e a interface (`MatchSetupClient`) foi criada; então dispara o remoto `MatchRemotes/AttackerReady`. O servidor guarda isso em `readyFlag` (pode chegar antes de `onAttacker`).

**Saídas:** quem sai antes da partida tem a vaga devolvida (`releaseSlot`: tira o id da party em `host.parties`, `claimed` diminui, sai de `expected`) e `checkLoading` reavalia. A partida não é cancelada. Se todos da lista saírem durante o carregamento, as vagas reabrem e volta à espera.

**Mensagens para os clientes (`QueueState`):** `Searching`(claimed, min, max), `Joining`(claimed, max, fimEm), `Loading`(carregados, total, fimEm), `Playing`, `Idle`, `Waiting`. O cliente mostra `queuePrefix + segundos` na faixa do topo (`WAITING FOR ATTACKERS 2/4  25` ou `LOADING PLAYERS 3/5  9`).

**Cancelar a busca (dono):** recusado com TOO LATE se há fase ativa, partida, ou vagas reservadas depois do `goAt`; senão cancela e manda os atacantes que já estavam no servidor de volta ao Lobby.

**Chave de teste:** `TestStartNow` pula direto para o carregamento (`force`): espera os 15 s e começa, sem checar a lista.

**Ajustes futuros prováveis:** tempos em `MatchConfig` (JoinWindowSeconds, LoadSeconds); texto da faixa em `MatchConfig.Texts` (JoiningText, LoadingText); critério de "carregou" no fim de `MatchSetupClient`; a regra "quem chega depois volta ao Lobby" em `onAttacker`. O antigo `CountdownSeconds` (15 s) ficou sem uso.

**Testado no Play (1 jogador, atacante simulado, MemoryStore):** entrada em Joining com a reserva, máximo cheio indo direto para Loading, 1/2 carregados esperando o tempo acabar e começando, 1/1 começando na hora. **Não testado:** teleporte real entre lugares, 2 ou mais jogadores, saída durante a janela ou o carregamento, atacante atrasado voltando ao Lobby, celular.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/Lobby/Sistema - Lobby (Tela Inicial)]] · [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]]
