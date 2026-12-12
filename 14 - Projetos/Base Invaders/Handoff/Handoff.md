---
tipo: handoff
status: ativo
verificacao: não-verificado
projeto: Base Invaders
numero: 4
criado: 2026-12-12
atualizado: 2026-12-12
resumo: Handoff nº 4 do Base Invaders: Fases 2, 3 e 5 fechadas; place do lobby criado e tela do lobby pronta e elogiada (só interface); próximo passo é dar função ao lobby (party, ATTACK, BUILD BASE) e decidir a limpeza do place
tags: [roblox, handoff, continuidade, base-invaders]
---
# Handoff atual · Base Invaders (nº 4)

> **Se você é uma IA abrindo um chat novo:** leia esta nota inteira, depois a **parte 2** ([[14 - Projetos/Base Invaders/Handoff/Handoff - Detalhes Técnicos]]). Siga o [[00 - Guias/09 - Protocolo de Handoff]]. Use o comando `vault` (skill `vault-roblox`) para navegar e registrar. Antes de implementar, leia a skill `roblox-implementar-testar`; para telas, `roblox-ui-estilo-usuario`.

## Em uma frase
**Fase 5 (salvar e carregar) validada** e o **place do lobby existe** (placeId `104096778273519`, mesma experiência `10784126123`). A **tela do lobby está pronta só como interface** (D-093) e o usuário a **validou e elogiou** (D-094). **Amanhã: continuar o lobby**, dando função aos botões.

## O que foi feito desde o handoff nº 3 (mais recente primeiro)
- **Tela do lobby** (D-093, D-094): copiada pixel a pixel da imagem do ChatGPT (ATTACK, BUILD BASE, LOADOUT, RANKED, party, ONLINE, status, diamante, hover, entrada, abas no celular). Nota: [[14 - Projetos/Base Invaders/Sistemas/Lobby/Sistema - Lobby (Tela Inicial)]]; código: [[14 - Projetos/Base Invaders/Sistemas/Lobby/Mapa de Código - Lobby]]; técnica reutilizável: [[03 - Interface (UI)/Técnica - Formas Inclinadas e Tela Única]]. O usuário **já deu Ctrl+S** no lobby.
- **Desenho do jogo em dois places** (D-084 a D-092): lobby leve (até 20 jogadores, só interface) e partidas em **servidor novo** para todos, com a base carregada do save. Party de até 4 (6 com game pass, I-049); servidor de até 12; líder escolhe o save no servidor privado; amigos constroem juntos no save do líder, no limite da base.
- **Partida** (D-086 a D-091): tempo por tamanho (Small 3, Medium 4, Big 5 min); no tempo esgotado, defensores vencem; quem sai conta como morto; os atacantes vencem ao **levar o diamante ao spawn**; matar todos os defensores **não** acaba a partida. **Diamante** (malha `Diamond` 8x8x8, ciana, já no Workspace dos dois places): um por base, limite 1, 3 s de ProximityPrompt, dropado vira 2x2x2 flutuando e girando, pega-se passando por cima, não some por tempo, **volta à posição original se cair no vazio** (atenção ao limite de -500 studs), sem aviso aos defensores ao ser roubado.
- **Fase 5 salvar e carregar** (D-080 a D-083): 5 saves com nome e cor, janela SAVES, autosave a cada 60 s, salva ao sair e ao fechar, carrega o último save ao entrar (I-048 aberta); portas fechadas e armas recarregadas ao carregar. Testado em **memória**; o usuário testou o fluxo real e disse que funciona. Nota: [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]].
- Antes disso (já fechadas): Fase 2 (porta, mina, arame, torreta, lâmpada), Fase 3 (armas pistola e rifle, mira, câmera em primeira pessoa no ataque) e a ferramenta `vault`, 4 skills e RTK (D-079).
- **Ideias novas** (I-046 a I-056): arsenal customizável, animações de saque, carregar o último save, party de 6 por game pass, ranqueado (I-050), apostar moedas (I-051), passiva do defensor para o diamante dropado (I-052), habilidades por lado (I-053), carregador lento (I-054), baús de riqueza estilo Clash of Clans (I-055, só conceito), ferramenta de trocar cor (I-056).

## Estado do Studio e do Git
- **Dois Studios**, um por place (ids mudam: `list_roblox_studios`): "Invasores da Base" (placeId `78887852201083`, as ilhas) e o **lobby** (placeId `104096778273519`). Toda chamada leva o `studio_id` certo. O usuário já salvou os dois (ele disse que salvou).
- **O place do lobby é uma cópia inteira do das ilhas** (mapa, scripts de construção, armas, saves, `BuildGui`, `SaveGui`); só `LobbyGui` e `LobbyBackground` são novos. **Pergunta aberta ao usuário: limpar?** (eu ofereci; ele não respondeu).
- **Vault (Git):** último commit enviado `e86756a` (diamante, D-088 e D-089); **há mudanças sem commit** (D-090 a D-094, lobby, técnica de UI, handoff). Conferir `git status`. Regra: o usuário pede o commit; então `vault commit "msg" --coautor "<linha que o app der>"`.

## O que o usuário precisa fazer
- Responder se **limpo o place do lobby** (tirar mapa e scripts copiados) ou deixo como está.
- Depois de olhar de perto: dizer se quer **layout próprio de celular** (KICK e INVITE ficam com ~17 pontos de altura num celular pequeno; o recomendado é 44).
- Antes de jogar de verdade: desligar o atributo `TestOwnerIsAttacker` (ReplicatedStorage, place das ilhas) e apagar `Workspace/TestDummies` antes de publicar. Definir o **Start Place** da experiência como o lobby quando for publicar.

## Próximo passo imediato (Fase 6, lobby)
**Dar função aos botões**, só na hora de implementar e perguntando o que não foi dito: party (convidar pela lista ONLINE, KICK, LEAVE PARTY, `SocialService`/`PartyId`), ATTACK (fila, Fase 7), BUILD BASE (teleportar a party ao servidor privado, líder dono do save), LOADOUT (habilidades e passivas, Fase 8), RANKED (travado). Perguntas que ainda não tenho resposta: quem aparece na lista ONLINE (só amigos?), o que BUILD BASE faz sozinho (teleporte reservado), como se volta ao lobby, limite do ONLINE (14/20 é exemplo). Pular a **Fase 5B** (adiada pelo usuário).

## Cuidados deste momento
- Responder **em português**; o usuário **dita por microfone** (chama a IA de Claude, Cláudia ou Cláudio).
- Texto que o jogador vê: **inglês**; Vault: **português**. Registrar **só o que o usuário disse**; o resto é "não dito" e vira pergunta **só na hora de implementar**.
- **Nunca salvar nem publicar o lugar.** Não parar um Play que o usuário iniciou; parar só o meu. Script só se edita fora do Play.
- **Handoff só quando o usuário pedir.** Commit do Vault só quando pedir (e sempre com push).
- A UI do lobby usa **as cores da imagem** (amarelo 246,202,0), não a paleta D-069; o `SaveGui` continua com a D-069. Para telas novas copiadas de imagem: medir com Python e seguir a técnica do Vault.
- `list_roblox_studios` pode mostrar Studios "Unavailable": use `open_place` com o `place_id` e `universe_id` para abrir o lobby.

## Perguntas abertas
P-004, P-005 (matchmaking), P-015 (teste da base), P-022 (carregar ao entrar). Tudo em [[14 - Projetos/Base Invaders/Perguntas e Pendências]]. Decisões: [[14 - Projetos/Base Invaders/03 - Decisões]] (D-001 a D-094).
