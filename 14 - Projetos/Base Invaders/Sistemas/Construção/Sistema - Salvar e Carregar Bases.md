---
tipo: sistema
status: implementado
verificacao: parcial
criado: 2026-12-12
atualizado: 2026-12-31
resumo: Salvar e carregar bases (Fase 5): 5 saves por jogador com nome e cor, autosave, DataStore, janela SAVES, portas fechadas e armas recarregadas ao carregar
tags: [roblox, sistema, base-invaders]
---
# Sistema - Salvar e Carregar Bases

## O que o usuário pediu (D-080, D-081)
- Cada jogador tem **até 5 bases salvas** (por enquanto). Há uma **aba de Saves** onde ele escolhe o **nome e a cor** de cada save, para achar o que quer carregar.
- A base é salva **sozinha** (de tempos em tempos), **ao sair** e **ao fechar o servidor**. Ao entrar, a base volta **na plataforma do próprio jogador**.
- O arquivo guarda blocos e formatos, portas, torretas, minas, arames e lâmpadas, a plataforma liberada, e armas e inventário.
- Ao carregar uma base, **todas as portas ficam fechadas e as armas recarregadas**.
- Sobre o que conta como inventário hoje ele não soube dizer e pediu para eu seguir com o que achasse melhor.

## Como funciona (o que eu escolhi)
- **Dados no DataStore `BaseSaves_v1`:** a chave `u<UserId>` guarda o resumo (qual save está em uso, plataforma liberada, nome, cor, quantidade de itens e hora de cada save); a chave `u<UserId>_s<n>` guarda o texto JSON de um save. Cada save é lido e escrito sozinho (limite de 3,9 milhões de caracteres; cerca de 73 caracteres por item, então mais de 50 mil itens por save).
- **Formato (versão 1):** por item, o `ItemId`, o centro e o tamanho da caixa relativos ao centro da plataforma (a 0,001 stud), o `GridY` relativo e, para o que não é bloco simples (porta, torreta, rampa), o pivô e uma de **24 orientações** de 90 graus. O dono é o dono do save. Estado (porta aberta, munição, vida) **não** é guardado: tudo volta ao começo.
- **Carregar não roda as regras de colocação** (elas podem mudar), só confere o formato dos dados. Item desconhecido ou com números ruins é pulado, e o servidor avisa quantos não voltaram.
- **Autosave DESLIGADO (D-184, 2026-12-14):** `SaveConfig.AutosaveEnabled = false`; nada grava sozinho (nem a cada 60 s, nem ao sair, nem ao fechar o servidor, nem antes de carregar outro save); o save só muda no botão SAVE. `true` traz de volta o que está descrito abaixo.
- **Autosave (quando ligado):** a cada 60 segundos, só se a base mudou. **Nunca cria um save sozinho (D-139):** o autosave só escreve no save em uso, que existe porque o jogador o criou (NEW SAVE, SAVE) ou carregou; sem save criado não há autosave nenhum. Fica pausado durante uma partida (`MatchDirty`, D-140). Se o jogador **apaga o save em uso**, a base continua no mundo e **não** é salva de novo até mudar.
- **Antes de carregar outro save**, a base atual é escrita no save em uso. Recarregar o próprio save em uso **descarta** as mudanças (volta ao último salvo).
- **Proteções:** 3 tentativas por chamada, esperando mais a cada falha; se o resumo não puder ser lido, **nada é escrito** para esse jogador (nunca sobrescreve o que não viu); o carregamento lê e confere o save **antes** de apagar os itens antigos; o nome passa pelo filtro de texto do Roblox; pedidos da janela têm intervalo de 1,2 s e conferência de tipos.
- **Janela SAVES** (`StarterGui/SaveGui`, estilo D-069, tudo em inglês): botão SAVES no topo ao centro; 5 linhas com faixa da cor do save, nome, itens e hora, e a marca IN USE; botões LOAD, SAVE, EDIT e DEL (**dois toques**: o primeiro vira "SURE?" em vermelho por 3 s); NEW SAVE em espaço vazio; EDIT abre o nome (16 letras) e 8 cores.
- **Armas:** `SaveServer` dispara `ServerStorage/RefillWeapons`; o `WeaponServer` enche os carregadores e cancela recarga em andamento. Hoje todos têm as duas armas (não existe posse de arma), então a lista `weapons` do save é a lista completa.

## Testes (2026-12-11 e 12, Studio, sem DataStore real)
- Ida e volta no modo de edição: 12 itens (bloco esticado, porta, torreta, mina, lâmpada, arame, laje, rampa com giro estranho, treliça, escada) voltaram **idênticos** (posição, giro e atributos); a porta aberta voltou fechada; dados ruins foram pulados; o texto salvo é igual nas duas vezes (ordem estável).
- No Play, pelo cliente: criar, renomear (nome e cor), criar um segundo save, trocar de save (a base mudada foi guardada sozinha no save anterior e o carregado ficou idêntico, porta fechada), salvar por cima, apagar o save em uso, recusa de espaço vazio, de nome ruim e de cor ruim, pedidos inválidos ignorados, autosave criando o save depois de uma mudança e **não** recriando o apagado. Janela conferida por foto (lista, editor, "SURE?").

## O que **não** foi testado
- **DataStore de verdade:** o acesso às APIs no Studio estava desligado nos primeiros testes e usaram um modo de **memória** (desde 2026-12-19 está LIGADO: o Studio grava nos mesmos saves reais, veja D-240) (que o `SaveServer` ativa sozinho só no Studio). Para testar de verdade: Game Settings > Security > "Enable Studio Access to API Services".
- Sair e voltar de verdade (a carga ao entrar usa o mesmo caminho do botão LOAD), salvar ao sair e ao fechar o servidor, celular, e vários jogadores ao mesmo tempo.

## Não dito e pendências
- Qual save carrega ao entrar: **eu escolhi o último em uso**.
- Ainda **não há** trava de sessão entre servidores (dois servidores do mesmo jogador); decidir com o matchmaking (Fase 7), quando o servidor de ataque ler a base do defensor (a função `Serializer.replace` já aceita carregar na plataforma que for passada).
- Itens da base de outros jogadores na mesma plataforma não são salvos (só os do dono); hoje existe uma única plataforma `Small` compartilhada. A plataforma própria por jogador vem com o lobby.
- Cor e material (`look`, I-021) e estado de item não são salvos.
- A mensagem "todos os espaços em uso" se repete a cada minuto se o jogador tem 5 saves, nenhum em uso e uma base nova.

## Estado da porta e recarga do save (D-189, 2026-12-15)

Usuário disse: o save guarda a porta trancada (lado) ou aberta (campo q do registro, só com withState). Start Test e Start Match recarregam o save ATIVO antes de começar (ServerStorage/ReloadActiveSave): o que foi mudado depois do último SAVE se perde; sem save ativo a base fica como está. A impressão digital da validação não usa o estado das portas; o restauro do fim do teste e da partida usa. Testado no Play: porta trancada e aberta voltam certo. Não testado o Start Test inteiro.

## Histórico e lixeira (D-192)

Abaixo dos 5 slots da aba SAVES há o título HISTORY AND TRASH e dois botões que abrem listas (fechadas ao entrar).
- SAVE HISTORY: cada SAVE ou NEW SAVE guarda também uma cópia na chave `u<id>_h<n>`; 30 no máximo (SaveConfig.HistoryMax), o mais novo primeiro. REWIND (segundo clique confirma) carrega a base antiga no mundo sem mexer nos slots; bloqueado durante teste, fila e partida, e para membro de party.
- TRASH: DEL copia o save para `u<id>_t<n>` antes de apagar (se a cópia falhar, nada é apagado); 30 no máximo (TrashMax). RESTORE devolve ao primeiro slot vazio (sem virar o save ativo) ou avisa que está cheio.
- O meta guarda só as listas (`hist`, `trash`, `nextId`); a cópia de quem sai da lista é removida depois que o meta é gravado.
- A mesma base salva duas vezes seguidas conta uma vez (HistorySkipSame). Ações novas no remoto SaveRequest: `HLoad` e `TRestore` (o segundo argumento é o id da entrada).

## Bases não salvas (D-198)

Terceira lista da aba SAVES, sob HISTORY AND TRASH: UNSAVED BASES (até 30, `SaveConfig.LostMax`). Ao sair do jogo, `SaveServer.recordLost` guarda a base da tela se ela difere da última salva ou carregada (`s.baseline`) e não está vazia; chave `u<id>_u<n>`, lista `meta.lost`. REWIND (ação `ULoad`) a põe no mundo sem mexer nos slots; SAVE a guarda. Não vale para membro de party nem durante partida (`MatchDirty`).

## Spawn azul de convidado: regra antiga (D-228, substituída pela D-267)

**Não vale mais desde a D-267** (seção mais abaixo). Antes: só o My Spawn (azul) colocado pelo **dono** da base entrava no save. `SaveServer.snapshot` ignora `MySpawn` cujo `BuilderUserId` difere do dono, e `loadRaw` descarta `MySpawn` com campo `w` ao carregar um slot (saves antigos que já tinham spawn de convidado). Os snapshots internos (teste da base, recarga depois da partida) continuam guardando o spawn do convidado. Não testado com dois jogadores.

## Save com blocos sobrepostos não carrega (D-236)

Usuário disse: se algum bloco do save sobrepuser outro, a base não carrega; a conferência usa as caixas reais dos blocos, não só a posição.
Como funciona: `SaveServer.loadRaw` chama `Serializer.findOverlaps(data)` antes de apagar a base atual. A função monta a caixa de cada registro (centro `c`, tamanho `s`; se tem `r`+`l` usa a caixa girada) e compara pares que dividem uma célula de grade de 8 studs, primeiro por caixas alinhadas e depois pelo teste dos eixos separadores (15 eixos). Só conta sobreposição quando a penetração passa de 0,2 stud em todos os eixos (encostar vale). Exceção (D-239): com a base vazia, sem nenhum item posicionado (por exemplo depois de REMOVE ALL), qualquer save carrega, sobreposto ou não. Se achar, devolve a mensagem `LoadOverlap` ("This save has overlapping blocks, so it cannot be loaded") com o número de pares e o primeiro par; a base continua como está. Só vale para carregar (slot, histórico de versões, recarga do teste/partida); não mexe em quem já está construindo.
Testado com casos sintéticos (cruz de blocos compridos com centros diferentes, só encostar, mesma posição, separados, inclinado); NÃO testado com um save real com sobreposição dentro do jogo.

## Trava de sessão e painel de recuperação (D-240)

Resumo (texto completo e testes na decisão D-240): chave `u<id>_lock` por jogador (renovada a cada 30 s, vale 120 s); servidor sem a trava fica só leitura (New, Save, Edit, Delete, lixeira e lista de não salvos recusados); tenta tomar de volta a cada batida e recarrega o save mais novo se a base não mudou. Painel RECOVERY do criador (`RecoveryServer`, `StarterGui/RecoveryGui`): cópias de 1 por hora por 30 dias de cada chave, com backup `_rb` antes de restaurar. Mensagens novas em `SaveConfig.Messages`: ReadOnly, ReadOnlyLost, ReadOnlyFree, ReadOnlyRejoin. Autosave segue desligado (D-184).

## Correções da revisão da trava (D-240)

- **Comparação da base:** "a base não foi tocada" compara com `s.cleanSnap` (o que `snapshot` devolveu logo depois de carregar, salvar ou entrar), não com `s.baseline` (o texto guardado), porque reconstruir uma base carregada pode dar um texto diferente do guardado e a sessão ficaria presa em só leitura.
- **Base mudada enquanto estava só leitura:** quando a trava volta, o servidor pega a lista nova, mantém a base do jogador e avisa "Press SAVE to keep your changes" (`ReadOnlyKeep`). Antes pedia para entrar de novo e perdia o trabalho; isso foi trocado.
- **Sem conseguir renovar a trava** por cerca de 60 s (erro de DataStore), o servidor passa a só leitura (`ReadOnlyOffline`) antes que outro servidor possa tomá-la.
- **Trava de teste do Studio** (`s = true` na chave): vale 70 s em vez de 120 s, porque parar o Play no Studio nem sempre solta a trava a tempo (aconteceu uma vez). Atenção: toda Play no Studio grava `u<id>_lock` no store real `BaseSaves_v1` (chave de trava, não é save), pois o usuário escolheu manter o Studio nos saves reais.
- **Painel:** mensagem amigável quando o DataStore limita as consultas; 9 consultas de cópias em sequência no Studio não foram limitadas.
- Sobras de teste: chaves da conta falsa 999000111 no store `Studio_PlayerEconomy_v1` e chaves de teste em `BaseSaves_TEST_D240` e `BaseSaves_TEST_D240b` (stores só de teste, inofensivos).

## Spawn azul de cada jogador no save (D-267, 2026-12-25)

**Usuário disse:** o spawn azul do amigo é salvo com a base; ao carregar, é gerado se ele estiver presente e não é gerado se não estiver.

- **Presente** = está neste servidor construindo nesta base (`BaseOwnerId` igual ao dono).
- `BaseSerializer.encode` grava `w` (quem colocou). `GuestSpawns.take` separa esses registros antes da conferência de sobreposição; depois de carregar, `GuestSpawns.release` constrói os de quem está presente e os outros esperam em memória (`waiting`). `SaveServer.snapshot` junta os que esperam (`records`), com o mesmo texto de quando estão de pé.
- Laço de 1 s no `SaveServer`: quem chega depois recebe o spawn quando a base está livre (sem `BuildLocked`, `BaseLoading`, `MatchPlaying`, `MatchDirty`).
- Fica fora do save se o lugar foi ocupado ou se o convidado já tem outro. REMOVE ALL limpa os que esperam.
- Convidado salvando a base do líder nos saves dele: o spawn dele vira o próprio, o do líder vira o de convidado (`viewer`).
- A impressão digital da validação (`"lock"`) ignora os spawns azuis de convidados.
- **Bases não salvas:** `recordLost` compara também com `cleanSnap` (texto tirado logo depois de carregar ou salvar).
- **Testes (Studio, 3 jogadores, saves em memória):** carregar com e sem o convidado, salvar sem ele, ele chegar depois, lugar ocupado, REMOVE ALL, convidado salvando para si, nascer no próprio spawn na partida e na revanche. Save real do usuário carregado só para leitura: 131 itens, idêntico ao gravado. **Não testado:** jogo publicado.
- **Saves feitos antes da D-267 não têm spawn de convidado** (a D-228 os retirava): o convidado coloca o dele uma vez e o dono salva de novo.
- **Limite conhecido:** REMOVE ALL, desfazer e salvar traz a base de volta sem o spawn do convidado ausente.

## Save automático de quem fez o tutorial (D-288, 2026-12-27)

Quem aprendeu a salvar no tutorial tem `meta.auto`: a base é gravada a cada 60 s e ao sair, e os automáticos seguidos ocupam uma linha só do histórico. Para os outros o automático continua desligado (D-184). Detalhes: [[Sistema - Tutorial Obrigatório]].

## Salvar e apagar na hora (D-294, 2026-12-28)

- **Usuário disse:** SAVE vira CONFIRM; ao confirmar aparece SAVED na hora, mesmo que ainda esteja gravando. Igual para o DEL.
- **Eu fiz (`SaveGuiController`):** a janela mostra o resultado antes da resposta do servidor; pedidos rápidos entram em fila (o servidor recusa dois seguidos sem intervalo). Se o servidor recusar, a tela volta ao que era e o botão mostra FAILED por 3 s. Sem resposta, avisa para conferir a lista antes de sair.
- **Testado (só memória):** SAVED no mesmo instante, apagar, dois NEW SAVE seguidos, recusa simulada com FAILED e volta para SAVE.

## Ordem dos saves (D-313)

Ver [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Ordem dos Saves]]: a posição na lista não é mais o número do arquivo da base.

## Histórico e lixeira numa caixa só (D-340, 2026-12-31)

- `SavesBody/LowerBox` (título HISTORY AND TRASH) abraça as 3 listas e cresce quando uma abre.
- Lista bloqueada: molde `SaveGui/Templates/LockedToggle`, com `N STORED` em amarelo e o botão UNLOCK (LIBERAR em português). Só o botão leva à SHOP; tocar na linha não faz nada.
- **Testado** no PC e no Galaxy A16 simulado: bloqueada, liberada, listas abertas, save novo aparecendo no histórico.
- A linha LOCKED SAVES fica acima da caixa, com o mesmo botão (conferida com um estado simulado).
- **D-341:** LOAD (CARREGAR) 30% mais largo que os outros três botões. Testado no PC e no Galaxy A16 simulado.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Regras e Dados]], [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]]
