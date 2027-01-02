---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-27
atualizado: 2027-01-01
resumo: Tutorial da primeira vez, com 24 passos (2 no lobby e 22 na base): quem faz, como a tela funciona, o que o servidor trava, save automático do iniciante, mínimo de 15 blocos, como testar como jogador novo
tags: [roblox, sistema, base-invaders]
---
# Sistema - Tutorial Obrigatório

Pedido em I-122 e D-288; escolhas minhas em D-289. O inimigo da luta está em [[Sistema - Bot Atacante (Noob)]]; os scripts, em [[Mapa de Código - Tutorial]].

## O que o usuário pediu (I-122 e D-288)
- O jogo não é intuitivo: na primeira vez, um tutorial **obrigatório**. Sem terminar, não joga normalmente.
- A tela escurece e um círculo claro mostra onde clicar, com animações suaves. Tem que funcionar no **PC e no celular**.
- A base começa com as paredes do modelo `Paredes Iniciais` erguidas, em madeira, até o limite de altura.
- Ensinar a salvar logo no começo; dali em diante a base **salva sozinha**, também ao sair.
- Ensinar o STRETCH, o que é o diamante e o spawn principal, a validação da base, e no fim vencer um bot.
- No fim o jogador escolhe: ficar na base ou atacar alguém.
- Regra nova do jogo inteiro: para iniciar uma partida, a base precisa de pelo menos **15 blocos de construção**.

## Os passos
| Parte | Passos | O que acontece |
|---|---|---|
| Lobby | 1 e 2 | Frase de apresentação; depois a luz no BUILD BASE e o resto da tela travado |
| Base, fase 1 | Welcome, Save, SaveInfo | A câmera mostra a base e a entrada; MENU, SAVES, NEW SAVE; aviso de que agora salva sozinha |
| Base, fase 2 | WalkIn, Wood, StretchUp, StretchSide, Delete, Diamond, MainSpawn, Mine | Entra na base, coloca um bloco de madeira, estica para cima e para os lados até encher a caixa amarela, apaga o bloco solto, coloca diamante, spawn principal e mina |
| Base, fase 3 | Test, Testing, TestDone | START MATCH, START TEST: cena de 5 s do corpo crescendo, invade a própria base, segura o diamante e leva para fora |
| Base, fase 4 | Find, Searching, Pistol, Rifle, Ready, Fight, Result | Procura (3 s), um alvo para a pistola e um para o rifle, explicação das pegadas verdes, luta contra o bot |
| Base, fase 5 | Choice | STAY AND BUILD ou ATTACK SOMEONE (volta ao lobby) |

## Como funciona
- **O servidor é dono do passo** (atributo `Tutorial` do jogador; `nil` = livre). O cliente só mostra e responde.
- **A tela** (`TutorialView`) recebe a cada quadro um pedido do tipo "acenda isto, diga aquilo" e desenha. Se o jogador fecha uma janela ou troca de ferramenta sem querer, a luz volta sozinha para o que falta.
- **O que fica travado:** cada sistema (construir, apagar, esticar, mover, desfazer, salvar, loja, testar, viajar, iniciar partida) pergunta ao `TutorialRules` antes de agir. Quem não está no tutorial nunca é barrado.
- **Encaixe:** nas aulas de construir, mirar perto do lugar iluminado já coloca a peça no lugar certo.
- **Saiu no meio:** volta no começo da fase em que estava, com as peças das fases já feitas. Se a base deixou de ser válida, volta para a fase do teste.
- **Perder a luta** (morrer, ou o diamante chegar lá fora) recomeça só a luta; tempo esgotado com o diamante a salvo é vitória. Depois de duas derrotas o bot piora.
- **Prêmio:** 200 moedas, uma vez só.
- **Erro no meio:** o jogador é solto e joga normal. Depois de dois erros o jogo não pede mais o tutorial a ele.

## Quem faz
| Situação | Resultado |
|---|---|
| Jogador novo, sem nenhum save | Faz o tutorial |
| Já tinha base (D-290, por enquanto) | Faz em **modo treino**: nada é gravado e a base volta no fim |
| Dono apertou RESET TUTORIAL | Faz de novo desde o início, ao voltar ao lobby ou à base |
| Começou e saiu | Continua da fase em que parou |
| Terminou | Nunca mais vê |
| Não deu para ler os dados | Não trava ninguém |

## Lobby
- `TutorialGate` só **lê** o registro (menos no `SKIP TUTORIAL` do criador, D-293). Travado: ATTACK, convite de party (mandar, receber e aceitar) e a volta da party. **BUILD BASE nunca trava.**
- Os outros botões ficam cobertos pela tela escura. LOADOUT e RANKED ainda não têm função nenhuma.
- Quem parou no meio não vê a apresentação: vai direto para `FINISH THE TUTORIAL: CLICK BUILD BASE.`
- Quem volta de uma base sem terminar continua travado (D-292); só entra livre quando o tutorial falhou duas vezes, assim ninguém fica preso para sempre.
- **Publicar os dois lugares** (base primeiro) e reiniciar os servidores antigos. O lobby só trava conforme as chaves que a base publicada grava: `live` (há tutorial, com o bot) e `everyone` (vale para todos).

## Save automático do iniciante
Quem fez a aula de salvar ganha a marca `auto` no save: a base é gravada a cada 60 s e ao sair. Uma base vazia nunca é gravada por cima de um save com blocos, e os saves automáticos seguidos ocupam **uma** linha só do histórico. Quem já jogava antes continua com o automático desligado (D-184).

## Mínimo de 15 blocos
`MatchConfig.MinBlocks`. Conta as categorias de bloco de construção. As 5 paredes iniciais contam. O aviso aparece antes de o jogador fazer o teste: `A MATCH NEEDS 15 BUILDING BLOCKS. YOUR BASE HAS 6.` A luta do tutorial não exige os 15.

## Como testar como jogador novo, sem tocar em nenhum save
Saves da base, validação, moedas e registro do tutorial ficam só na memória e somem ao parar. O layout dos botões e o som de abate continuam indo para as cópias de teste do Studio.
- **Mais simples:** pedir ao Claude para abrir o teste; ele inicia pela ferramenta do Studio, com os comandos abaixo.
- **Sozinho, na Command Bar:** colar o comando e clicar em Correr (ou Ctrl+Enter). O Studio mostra um aviso contra código de estranhos e pede uma frase de confiança, que só o usuário deve escrever. Este caminho não foi testado até o fim.
- No lugar das ilhas: `game:GetService("StudioTestService"):ExecutePlayModeAsync({SaveInMemory=true})`
- No lobby, o caminho inteiro: `game:GetService("StudioTestService"):ExecutePlayModeAsync({SaveInMemory=true, Gate='{"live":true}'})`
- Direto para o bot, só no lugar das ilhas: acrescente `Step="Searching"` (dois alvos de treino e a luta; testado em 2026-12-27). `Step="Choice"` abre a escolha do fim. `Find` não serve de começo, porque espera a base validada; `Fight` não foi testado como começo.

Descoberto em 2026-12-27: o Studio agora **viaja de verdade** entre os dois lugares durante o teste, e o modo memória vai junto. O lugar de destino é o que está salvo na nuvem, que pode ser alguns minutos mais velho que o que está aberto.

## Testado no Studio (2026-12-27)
- Os passos do lobby e os 22 da base, no PC e no celular simulado (Galaxy A16). Cliques e toques nos botões pela ferramenta do Studio; o andar e a mira foram feitos por script, não com o controle na mão.
- Lobby: jogador novo, quem parou no meio, quem terminou, erro de leitura; ATTACK recusado também quando pedido direto ao servidor; ida para a base e volta pelo ATTACK SOMEONE.
- Saiu e voltou; derrota (duas seguidas), vitória, tempo esgotado no teste; quem já terminou volta sem tutorial; 200 moedas uma vez.
- Saves reais conferidos depois dos testes: iguais.

## Não testado
Os dois lugares publicados; celular de verdade; dois jogadores (convite de party com alguém no tutorial, convidado na base de quem está no tutorial); jogadores reais novos.

## Não dito, a decidir
Ver a pergunta P-044.

## Modo treino e reset (D-290)

- **Modo treino** (quem já tinha base): o `SaveServer` não grava nada dele (save, histórico, perdidos, automático), o teste da base não grava a validação e o save ativo não é recarregado no START TEST. No fim (ou se o tutorial quebrar) a base de treino sai e a base dele é carregada de volta. NEW SAVE responde `PRACTICE ONLY: NOTHING WAS SAVED`. Quem saiu no meio continua no máximo da fase 3.
- **RESET TUTORIAL** (só o dono): aba SETTINGS, bloco CREATOR TESTS, pede confirmação (`SURE?`) e responde `DONE: GO TO LOBBY`. Falta o usuário colocar a `UIAspectRatioConstraint` nesse botão (D-273).
- **Modelos:** `Noob` e `Paredes Iniciais` ficam em `ServerStorage` (o `TutorialBase` procura no Workspace e depois lá). Sem o bot não há tutorial.
- **Lista cheia:** com muitos saves a primeira linha vazia fica fora da tela; a lista rola sozinha até ela. Sem nenhuma linha vazia a aula de salvar é pulada.
- **Testado depois da revisão:** 9 saves ocupados e o NEW SAVE apertado na 10ª linha, no PC e no celular simulado (ali o toque simulado chega 47 pontos à esquerda, por causa do recorte da tela); MENU e SAVES abrem por toque; rodada contínua de veterano da procura do bot até STAY AND BUILD (o bot foi eliminado por script), com registro `done`, saves e validação iguais e as peças originais de volta.
- **Testado (2026-12-27), tudo em memória:** veterano com save e validação: NEW SAVE, sair no meio, passar no teste da base, escolha do fim e tutorial quebrando: saves e validação **idênticos** antes e depois, e as 3 peças originais de volta; jogador novo cria o save e liga o automático; botão de reset (PC; no celular simulado só o desenho); lobby com registro resetado trava; 18 casos da regra da trava; bot original atacando.
- **Não testado:** lugares publicados, DataStore real, dois jogadores, toque no botão em celular de verdade, a luta inteira até o fim com o bot recuperado.

## Cenário do usuário e ajustes (D-292)

- **Cenário:** `ReplicatedStorage/TutorialLayout` (peças que o usuário montou no `Workspace`: `Chao`, `Parede`, `Construir`, `Madeira`, 2 `WoodStairs`, `Diamante`, `Spawn Amarelo`, `mina`, 2 `bloco invisivel`). O `TutorialBase` monta as peças em madeira; `Construir`, `Diamante`, `Spawn Amarelo` e `mina` só marcam o lugar (`TutorialConfig.at` e `wallBox`). Parede do jogador: espessura 4, altura 12, comprimento 31.
- **Diamante:** escolhido o diamante, contagem `READ FIRST... 5` com texto 1,5 vez maior (`DiamondReadSeconds`, `ReadTextScale`); o servidor recusa a colocação antes dos 5 s. No celular a caixa maior não cobre o `CONFIRM`.
- **Piso alto:** passo do spawn manda subir a escada (`GO UP THE STAIRS.`); alvos vistos de cima; esconderijo atrás da parede alta.
- **Blocos invisíveis:** viram `TutorialBarrier` no `Workspace` do começo ao fim da luta. Peça sólida não desliga `CanQuery`, por isso levam o atributo `BlocksShots = false` (tiro e visão atravessam).
- **Trava do ATTACK:** erro ao ler o registro agora espera e relê (3 s, depois 30 s), recusando ATTACK e party; `fromBase` não libera mais. Treino que não consegue começar soma em `broken` (2 liberam).
- **Testado no Studio (2026-12-27, modo memória):** contagem e recusa no servidor (PC e Galaxy A16), subida da escada, teste da base, luta vencida com tiros reais (3 emboscadas), derrota e recomeço, tiro atravessando os blocos, jogador parado por eles, trava do lobby (incompleto, feito, erro de leitura).
- **Não testado:** celular real, jogo publicado, sequência inteira do Welcome ao fim de uma vez, o ramo do treino que não consegue começar.
- **Cópia dos scripts de antes:** `ServerStorage/OldTemplates_Backup/Scripts_antes_D292` nos dois lugares (o `BuildConfig` ficou de fora: só ganhou a mensagem `Reading`).

## Pular o tutorial (D-293)

- **Tela:** `StarterGui/CreatorSkipGui` (botão e `LocalScript` `CreatorSkip`) nos dois lugares; só aparece para o criador e durante o tutorial (`Tutorial` na base, `TutorialLocked` no lobby). Com o mouse preso, `Z` solta.
- **Servidor confere quem pede:** `ReplicatedStorage/CreatorSkipTutorial` (na base: `CreatorServer` chama `ServerStorage/TutorialSkip`; no lobby: `TutorialGate`, única exceção ao "só lê"). `ServerStorage/CancelBaseTest` encerra um teste de base em andamento.
- **Testado no Studio (2026-12-28, modo memória):** pular no passo do diamante, no meio do teste da base e no meio da luta (nos dois, também com base salva na memória: a base salva volta e o save não muda); no lobby o ATTACK libera; posição no computador e no Galaxy A16.
- **Não testado:** gravação real do registro pelo lobby (usei registro falso), jogo publicado, conta que não é a do criador.
- **Cópia dos scripts de antes:** `ServerStorage/OldTemplates_Backup/Scripts_antes_D293` nos dois lugares.

## Bot com a skin do top 1 (D-327)

`TutorialBase.template()` devolve `ServerStorage/TopDonorR6` quando há um maior doador, senão o molde de antes. Sempre R6. Os alvos de madeira continuam com o molde antigo.

## Tecla do jogador nos textos (D-335)

Os textos "PRESS KEY FOR THE RIFLE" e "HOLD KEY TO TAKE THE DIAMOND" usam a tecla de CUSTOMIZE KEYBINDS. **Testado (2026-12-31):** com o rifle em G e depois em K, o texto mudou na hora ("PRESS K", "APERTE G"); com OPEN / USE em H, "HOLD H".

## Passo 18 travado (D-345, 2026-12-31)

Com a M4A1, o aviso ficava em TROCAR e o alvo não perdia vida: desde a D-343 o passo procura `def.Slot == "Rifle"`, e `Weapons/Rifle` e `Weapons/Pistol` não tinham `Slot`. Toda arma precisa do campo `Slot`. Testado no Galaxy A16 simulado: troca, tiros e passo 19.

## Passo 18 refeito e nome do bot (D-373, D-374, 2027-01-01)

- **Por que travava no jogo publicado:** a versão publicada ainda tem o erro da D-345 (armas sem `Slot`), então o piso de vida do segundo alvo nunca saía. A correção só chega aos jogadores depois de publicar.
- **Agora (`TutorialFight:rifleTarget`):** o alvo tem vida enorme e um `HitBy`; o `CombatServer` avisa cada bala e o alvo conta. Valores no `TutorialConfig`: `RifleTargetHits = 3`, `RifleTargetAnyHits = 30`, `RifleStuckSeconds = 60`. Nos alvos de madeira, acerto na perna também conta.
- O aviso e o som de abate do último tiro saem do próprio `TutorialFight` (os sinais do lugar são atrasados).
- **Nome do bot:** `DonationServer` grava o apelido + `DonationConfig.BotNameSuffix` no molde `TopDonorR6` (atributo `DisplayName`); sem doador, `BotConfig.DisplayName = "Noob [Bot]"`.
- **Testado no Studio:** rifle, só pistola (9,9 s), sem acertar (60,1 s), bot em campo "builderman [Bot]" com doador de teste no ranking em memória. **Não testado:** celular, jogo publicado.

Relacionados: [[Sistema - Bot Atacante (Noob)]] · [[Mapa de Código - Tutorial]] · [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
