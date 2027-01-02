---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2027-01-01
atualizado: 2027-01-01
resumo: Tela defensores x atacantes antes da partida
tags: [roblox, sistema, base-invaders]
---
# Sistema - Tela de Versus

## O que o usuário pediu (2026-12-31, D-349)
- Quando todos carregam: a tela escurece, clareia e mostra a tela de versus, no estilo do Brawl Stars. **Atacantes sempre à direita, defensores sempre à esquerda.**
- Nome de exibição e foto do rosto de cada jogador; bonecos em `ViewportFrame` com a própria skin, mãos livres, respirando de leve; bordas sem serrilhado; 4 conjuntos de poses (1, 2, 3 e 4 jogadores), espelhados.
- Tempos: 0,5 s depois de clarear, um atacante a cada 0,3 s, todo branco virando a cor normal em 0,15 s; 4 s com todos; atacantes saem para a direita, defensores para a esquerda, os nomes dos times descem; escuro final de até 0,5 s; aí já estão com a arma na mão.
- Fundo: o jogo atrás, 50% escuro, com desfoque e câmera dando uma volta na base em 10 s, a 100 studs do centro. Nenhuma outra tela aparece. Não dá para pular.
- Revanche: sempre (D-368; antes, só quando entrava gente nova). Tutorial: também mostra (jogador contra o Noob).

## O que eu escolhi
- Altura da câmera: 60 studs (80 na horizontal, 100 no total). Revanche com as mesmas pessoas também mostra (D-368): `VersusConfig.RematchSamePlayers = true`.
- No tutorial, só antes da primeira luta (não nas novas tentativas).
- Divisória em raio, V e S em blocos, faíscas quadradas e tremida curta a cada chegada.

## Como funciona
- `VersusServer.show` manda a lista e a hora de início e espera um tempo fixo (nunca a resposta de um cliente). O servidor chama as regras da partida quando a tela está escura: o relógio não conta a abertura. Enquanto isso todos ficam ancorados e `s.phase = "versus"`.
- Dono sai no meio: sem partida, atacantes voltam ao lobby. Todos os atacantes saem: a tela fecha e a partida acaba como antes.
- `VersusScreen` segue a hora do servidor; esconde as outras telas e devolve o estado que os scripts pediram.
- **Borda macia** (`VersusScene`): o `ViewportFrame` não suaviza bordas. O boneco é desenhado 1 vez, 2 pixels mais fino, e mais 4 vezes por cima com 60% de transparência, cada uma deslocada menos de 1 pixel (no celular, 2 vezes com 38%; visto só no PC, celular de verdade não testado).
- `CreateHumanoidModelFromUserIdAsync` devolve R15 para alguns jogadores mesmo pedindo R6: usar `GetHumanoidDescriptionFromUserIdAsync` + `CreateHumanoidModelFromDescriptionAsync`.
- `Highlight` não aparece em `ViewportFrame`: o branco é uma cópia toda branca do boneco por cima.

## Mudar as poses
- Modelos em `Workspace/VersusPoses/<n>_Players` na Vitrine. **Só o lado `Attacker_` vale**; o defensor é o espelho.
- Câmera de cada conjunto (campo de visão 70, rotação 0, -90, 0): 1 = (231, 15, 72); 2 = (231, 15, 30); 3 = (231, 15, -12); 4 = (231, 15, -54).
- Depois de o usuário mexer, na Command Bar: `game.ReplicatedStorage.Versus.VersusPoses.Source = require(game.ServerStorage.VersusPoseExport:Clone()).read()`.
- Botão vermelho na Vitrine (236, 5, 51): mostra a tela inteira, 1 contra 4, só para quem apertou.

## Sons
- Feitos com a skill `earshot`, na pasta `C:/Users/psnna/BaseInvadersSons`: 5 alertas de diamante e 3 opções para entrada, batida do V e S e saída. Conjuntos no `SoundConfig` (`VersusIn`, `VersusSlam`, `VersusOut`, `DiamondAlert_1` a `_5`) com `clips = {}`: **mudos até o envio** (falta o usuário liberar a pasta no Studio). Suportes de som em `Workspace/VitrineSons`. O alarme atual do diamante continua até ele escolher.

## Testado (2027-01-01)
- No Play: partida com 1 jogador e um defensor de mentira (`TestVersusGuest`, só em teste), revanche igual (sem tela), revanche com gente nova (com tela), tutorial e nova tentativa, botão da Vitrine, tela de celular simulada, 60 quadros por segundo no PC com o Studio, 0 erros.
- Não testado: 2 ou mais jogadores de verdade, alguém sair no meio, celular de verdade, sons.

## Sons enviados (2027-01-01)

Os 14 sons feitos com o earshot foram enviados para a conta do usuário e ligados no `SoundConfig` (todos carregam no Studio; o envio exige a pasta liberada em MCP Permissions > Local file access). Em análise pelo Roblox no envio: 12 de 14.

| Conjunto | Asset |
|---|---|
| DiamondAlert_1 a 5 | 99763105951896, 79911314002607, 80837127918518, 98188938851521, 114825190699008 |
| VersusIn, _2, _3 | 100988303815797, 119037492177025, 101471857362911 |
| VersusSlam, _2, _3 | 95937883276739, 115338308070245, 113419368855398 |
| VersusOut, _2, _3 | 134693507410128, 79337934660272, 129149558744465 |

## Pose solo: braços destorcidos (2027-01-01)

Usuário pediu garantir que os braços que ele moveu não ficassem de ponta-cabeça nem virados para fora. Nenhum estava de ponta-cabeça; os dois braços do Defender_1 solo estavam torcidos cerca de 80 graus no próprio eixo. Foram destorcidos (mesma posição e direção) no jogo e nos dois bonecos de VersusPoses/1_Players. Boneco dele antes disso: ServerStorage/OldTemplates_Backup/VersusSolo_Defender_usuario_D353. A pose é parada em pé, braços um pouco afastados do corpo.

## Áudios do usuário (2027-01-01, D-355)

- Ao escurecer: 77673631599471 (`VersusDark`). Quando os defensores acabam de sair: 102584512060934 (`VersusLeft`). Os dois são planos, sem posição.
- Medido no Play pelo botão vermelho (1 contra 4): o primeiro começa a 0,38 s e para a 9,00 s; o segundo começa a 9,58 s e vai até 17,60 s, 7 s depois de a tela fechar.

## Player Showcase na revanche e segundo áudio (D-368, D-369, 2027-01-01)

- **Nome dado pelo usuário:** Player Showcase, ou showcase de pessoas na partida. É esta tela.
- Aparece em toda revanche. Para voltar à regra antiga: `VersusConfig.RematchSamePlayers = false`.
- Segundo áudio: `VersusConfig.LeftEarly = 0.9`, segundos antes de `times.BarsDown`.
- **Testado (sozinho, defensor de mentira):** partida e duas revanches seguidas com a tela em todas; os dois áudios na partida e na revanche. Com 0,9 s, o segundo áudio começa aos 7,82 s com 1 atacante e aos 8,75 s com 4. 0 erros.
- **Não testado:** revanche com dois jogadores de verdade; celular.

## Vitrine limpa (D-372, 2027-01-01)

- Em `Workspace/VersusPoses` ficaram só `PlayButton` (1 contra 4) e `PlayButtonSolo` (1 contra 1). Testados com a tecla E: os dois abrem a tela.
- Os bonecos das poses foram para `ServerStorage/Vitrine_Arquivada/VersusPoses`. A tela não precisa deles (usa o módulo `VersusPoses`). Para ajustar poses: mover as pastas `1_Players` a `4_Players` de volta para `Workspace/VersusPoses` e rodar o `VersusPoseExport`.

## Vitrine vazia (D-388)

- Os botões de play da Vitrine foram apagados (e a pasta `Workspace/VersusPoses`). A prévia agora é em Ajustes, só para o criador. Para ajustar poses: trazer as pastas de `ServerStorage/Vitrine_Arquivada/VersusPoses` para uma pasta nova `Workspace/VersusPoses`.

Relacionados: [[Sistema - Partida (Papéis, Timer e Fim)]], [[Sistema - Matchmaking (Pareamento)]], [[Sistema - Tradução para Português]]
