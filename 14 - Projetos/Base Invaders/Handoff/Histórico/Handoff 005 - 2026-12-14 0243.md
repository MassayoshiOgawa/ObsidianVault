---
tipo: handoff
status: ativo
verificacao: parcial (conferido no Studio e no Git em 2026-12-12; o Studio é a verdade se divergir)
projeto: Base Invaders
numero: 5
criado: 2026-12-12
atualizado: 2026-12-12
resumo: Handoff nº 5 do Base Invaders: partida completa, party, fila, saves, desfazer, spawns, grid 1x1, famílias de blocos, tecla R e sem pulo na partida (D-095 a D-148); falta publicar os dois lugares e testar com 2 jogadores reais
tags: [roblox, handoff, continuidade, base-invaders]
---
# Handoff atual · Base Invaders (nº 5)

> **Se você é uma IA abrindo um chat novo:** leia esta nota inteira, depois a **parte 2** ([[14 - Projetos/Base Invaders/Handoff/Handoff - Detalhes Técnicos]]). Siga o [[00 - Guias/09 - Protocolo de Handoff]]. **Use o Vault pelo comando `vault`** (skill `vault-roblox`): `vault inicio`, `vault proximo`, `vault buscar`, `vault id D-0xx`, `vault titulos`/`secao`. **Não leia o Vault inteiro** e um hook nega `Read` de nota inteira com mais de 8 KB sem `offset`/`limit`. Antes de implementar, skill `roblox-implementar-testar`; para telas, `roblox-ui-estilo-usuario`. **Este handoff é curto de propósito: o detalhe de tudo o que está abaixo está no Vault.**

## Em uma frase
O jogo já tem **lobby, party, fila de pareamento, partida completa (papéis, timer, diamante, fim, volta ao Lobby), saves por jogador, teste de validação da base, desfazer/refazer, blocos de spawn e construção por famílias**. Foi **publicado e testado online uma vez** (D-132, D-134). **Falta publicar de novo os dois lugares e testar com 2 jogadores reais.**

## O que foi feito desde o handoff nº 4 (mais recente primeiro)
- **Construção e interface (D-144 a D-148, hoje):** todos os itens com **grid 1x1** (D-144, D-146); botões da aba SAVES com 90% da altura da linha, 20% mais largos, letra 18 (D-146); **ferramenta Shapes e lajes removidas**; clicar num bloco com variantes (Wood, Stone, Glass) esconde os outros e mostra **bloco, rampa e escada**, com **RETURN** no lugar das abas; **X** no canto do painel desseleciona a ferramenta (D-147); abas e RETURN 50% mais altos; **tecla R** gira o bloco 90° no PC (continua até trocar de item); hotbar **Build, Delete, Move, Stretch** (D-148). **Sem pulo durante a partida** no PC e no celular (D-145).
- **Partida e spawns (D-141 a D-143):** **desfazer/refazer** (20 ações, histórico no slot do save) e **REMOVE ALL** no painel do Delete (D-141); a partida **só acaba pelo diamante** (ou tempo), botão **BACK TO THE LOBBY** para quem morreu, **celular travado na horizontal** (D-142); **Main Spawn** (amarelo 6x1x6, um por base, obrigatório para validar) e **My Spawn** (azul 2x1x2, um por jogador) (D-143).
- **Party, saves e prompts (D-131 a D-140):** fila de pareamento no jogo real, party inteira junta, saves por jogador na party, apagar blocos da party, 15 animações de hold do prompt e a escolhida (D-138). Feedback do teste online no celular em D-134.
- **Lobby, party e fila (D-095 a D-130):** lobby sem personagem, ONLINE, party única, BUILD BASE só pelo líder, Start Match, ATTACK pega a base que espera há mais tempo, teste da base (START TEST) e menu com abas. Ver `vault id D-101 D-110 D-113 D-127`.
- **Ideias novas:** I-081 botão de girar no celular, I-082 gaveta lateral direita no celular durante a partida, I-083 **limite de atacantes para quem monta a base sozinho** (a elaborar). Também I-080 (atacantes aleatórios se juntam num time).

## Estado do Studio e do Git
- **Dois Studios** (ids mudam: `list_roblox_studios`): "Invasores da Base" (placeId `78887852201083`, id desta sessão `02ea225d-88d2-407c-911e-f580c21458e4`) e o **Lobby** (placeId `104096778273519`, id `96f062c5-0c39-4019-81d1-07675851a716`). Mesma experiência `10784126123`.
- **Tudo de D-139 a D-148 está só no Studio, sem Ctrl+S nem publicação.** O Lobby também tem mudanças sem publicar (orientação horizontal no celular, `QueueStore`).
- **Vault (Git):** último commit `790643f` (D-139, D-140). **Há mudanças sem commit** (D-141 a D-148, ideias I-081 a I-083, mapas de código, este handoff). O usuário pede o commit; então `vault commit "msg" --coautor "<linha da sessão>"` (já faz o push).
- **Não testado:** 2 jogadores reais (tiros entre times, diamante largado, espectador, teleporte real de volta ao Lobby), o botão de voltar ao Lobby e a regra nova de fim de partida, grid 1 em todos os itens no Play, colocar rampa e escada no mundo e esticar bloco depois das mudanças, tecla R com porta, lâmpada e torreta, **celular** (nada desde D-134 foi visto num aparelho real), histórico quando o slot é grande demais.

## O que o usuário precisa fazer
- **Ctrl+S e publicar os dois lugares** (ilhas e Lobby). Antes de publicar: apagar `Workspace/TestDummies` e conferir que `TestOwnerIsAttacker` está vazio (ReplicatedStorage). O **Islands precisa de MaxPlayers de pelo menos 12**.
- Testar a partida com 2 jogadores reais e, se puder, no celular.
- **O save 1 do usuário foi apagado por erro meu** (o autosave sobrescreveu com um teste e depois apaguei); ele **recusou** restaurar. As versões antigas ficam no DataStore `BaseSaves_v1`, chave `u2730186661_s1`, por cerca de 30 dias; **só restaurar se ele pedir**. Contexto em [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]].
- Dizer se quer o **commit do Vault**.

## Perguntas abertas e itens soltos
P-004, P-005, P-015, P-022, P-024 e outras (`vault perguntas`). Itens soltos: BUILD BASE ainda pode ser apertado enquanto procura partida no Lobby; DAY/NIGHT (`MatchNight`) não é aplicado na partida; I-043 (dano de arma do defensor) deixado de lado; atacante pode destruir blocos de spawn? (não dito).

## Próximo passo imediato
**Publicar os dois lugares e testar a partida com 2 jogadores reais** (tiros entre times, diamante largado, espectador, volta ao Lobby); depois recompensas e vitória do Lobby (Fase 7B). Igual a `vault proximo`.

## Cuidados deste momento
- **Responder em português.** O usuário **dita por microfone**: palavras podem sair trocadas; interprete pelo contexto. Chama a IA de Claude, Cláudia ou Cláudio. Texto do jogador em **inglês**; Vault em **português**.
- **Registrar só o que o usuário disse** (decisão, ideia, estado) **pelo comando `vault`**, no mesmo dia, e rodar `vault auditar` (esperado: 0 achados novos, 2 conhecidos do README, 1 aviso de tamanho em "Handoff - Detalhes Técnicos"). O resto é "não dito" e vira pergunta **só na hora de implementar**. **Toda arquitetura e mecânica nova entra no Vault** e no Mapa de Código.
- **Nunca salvar nem publicar o lugar** (`save_place` é negado); lembrar Ctrl+S. **Nunca parar um Play que o usuário iniciou**; se aparecer "Edit datamodel is not available in Play mode", pedir que ele pare.
- **Nunca escrever, sobrescrever nem apagar saves do usuário no DataStore ao testar** (`SaveRequest "New"` é ignorado se o slot existe e o autosave sobrescreve).
- O servidor decide, o cliente pede; valores em `XConfig`; PC e celular; estilo da interface D-069 (cantos retos, cores sólidas, grafite e amarelo). Criações novas vão em cima da Vitrine de Modelos. Câmera: primeira pessoa no ataque, terceira só na construção.
- **Handoff só quando o usuário pedir.** Commit do Vault só quando pedir, sempre com push.
- Armadilhas de ferramenta (mouse com y−58, `require` separado no Cliente, `multi_edit` só em Edit, `;(` após `else`): ver parte 2 e a skill `roblox-implementar-testar`.

## Onde achar cada coisa (não releia, busque)
Decisões D-001 a D-148 em [[14 - Projetos/Base Invaders/03 - Decisões]] (`vault id D-0xx`) · Ideias I-001 a I-083 (`vault id I-0xx`) · roteiro e próximo passo em [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]] · código em [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]] · partida em `Sistema - Partida (Papéis, Timer e Fim)` · construção em `Mapa de Código - Construção`.
