---
tipo: sistema
status: implementado
verificacao: parcial
criado: 2026-12-12
atualizado: 2027-01-01
resumo: Tela do lobby (só interface, sem funções): ATTACK, BUILD BASE, LOADOUT, RANKED, painel da party, lista de jogadores, barra de status; copiada da imagem de referência; hover, intro e layout de celular com abas
tags: [roblox, sistema, base-invaders]
---
# Sistema - Lobby (Tela Inicial)

![Imagem de referência do lobby](<../Imagens/Lobby - Referência (ChatGPT).webp>)

## O que o usuário pediu (2026-12-12, D-093)
- O lobby é **só uma tela** (D-039, D-084). Ele pediu um prompt para o ChatGPT desenhar a tela; depois pediu ao ChatGPT **formas de paralelogramo** e um botão **LOADOUT** (haverá habilidades e passivas, I-053), e gostou do resultado (imagem acima).
- Pediu para **replicar a imagem o mais fiel possível, sem mudar as cores**, responsiva em todos os aparelhos, **só a interface** (no máximo hover e outras animações), **sem funções** (nada de matchmaking, party ou loadout por enquanto).
- Pediu que eu treine e registre técnicas de UI no Vault (ver [[03 - Interface (UI)/Técnica - Formas Inclinadas e Tela Única]]).

## Resultado (2026-12-12)
**Sucesso:** o usuário viu a tela no Studio e disse que ficou **idêntica à imagem, muito boa e responsiva**, e que a IA ficou muito boa em montar UI (D-094). Ele já salvou o lugar. O método está em [[03 - Interface (UI)/Técnica - Formas Inclinadas e Tela Única]]: repetir em telas novas.

## Onde está
- Place do lobby: placeId `78887852201083` (lugar inicial do jogo desde a D-269) (mesma experiência). Tudo em `StarterGui`: `LobbyBackground` (fundo de tela cheia), `LobbyGui` (a tela) com `LobbyUIConfig` (valores) e `LobbyUIController` (só aparência e movimento).
- **Tela única de 1672x941** (o tamanho da imagem): `LobbyGui.Canvas` com `UIAspectRatioConstraint` 1,777; cada peça está nas **mesmas coordenadas da imagem**, convertidas para Scale. `ScreenInsets = CoreUISafeInsets`, então nada fica embaixo dos botões do Roblox no topo.

## Cores (tiradas da imagem, pixel a pixel)
Fundo 10,10,10 com grade 18 a cada 94 px; barra do topo e corpo do BUILD 37,37,37; amarelo 246,202,0; azul do LOADOUT 0,135,250; vermelho 222,44,36; RANKED 40,40,40 com borda 58; borda dos painéis 64; linhas 30; linhas de game pass 36; barra de status 57; diamante 8,46,49 com a faceta do meio 12,29,33. **Diferem da paleta D-069** (amarelo 255,194,32 etc.): no lobby vale a imagem (D-093).

## Fontes
Títulos inclinados (logo, ATTACK, LOADOUT, RANKED): **Kanit Heavy Italic**; BUILD BASE: Kanit Heavy; títulos de painel e botões pequenos: Oswald Bold; nomes, números e legendas: Roboto Mono. Testei 12 famílias; só Montserrat, Roboto, RobotoCondensed, TitilliumWeb e Kanit têm itálico de verdade.

## Animações (LobbyUIController, valores em LobbyUIConfig)
- **Hover** nos 4 botões grandes: o conteúdo sobe 14 px para a direita e clareia; a **sombra preta fica parada** atrás (dá profundidade). **Toque/clique**: afunda um pouco.
- Botões pequenos (KICK, INVITE, LEAVE PARTY, abas): clareiam no hover, escurecem ao apertar.
- **Entrada**: botões deslizam da esquerda em sequência, painéis da direita, topo de cima, status de baixo.
- Listras de alerta andando devagar; diamante flutuando; barra de rolagem da lista acompanha a rolagem.
- Nome e foto do jogador reais (só exibição). Moedas `1,250`, amigos e jogadores da lista são **texto de exemplo**.

## Celular
Em tela de toque com área útil abaixo de 560 pontos de altura: o diamante some, PARTY e ONLINE ficam **no mesmo lugar, 1,6x maiores**, trocados por **duas abas** (PARTY / ONLINE). Para testar no PC: atributo `ForcePhone = true` no `LobbyGui`.

## Testes (2026-12-12, Studio)
- Edição e Play: tela igual à imagem (fotos comparadas), sem erro de script; hover no ATTACK com mouse real; abas e rolagem da lista no modo celular (forçado, numa janela de 625x314, tamanho de celular deitado).
- **Não testado:** celular de verdade (nem o emulador de dispositivos), tablet, telas ultralargas, o usuário ainda não viu.
- Aviso no console no Play: `Font family Kanit failed to load: Temp read failed`, mas a fonte apareceu certa; ficar de olho.

## Ajustes de 2026-12-12 (D-095 a D-099)
- **Sem personagem e sem joystick:** o lobby não carrega personagem (`CharacterAutoLoads` desligado) e o movimento por toque e por teclado está desativado. Como o Roblox só copia a interface quando o personagem nasce, o script `LobbyServer` copia `StarterGui` para cada jogador.
- **Lista ONLINE real:** mostra todos os jogadores do servidor (você primeiro, depois em ordem alfabética); título `ONLINE n/máximo`, com o máximo vindo de `Players.MaxPlayers` (o usuário vai configurar 25 nas configurações da experiência). INVITE ainda não faz nada.
- **Nome e foto:** já mostram o nome real e a foto de perfil do jogador (conferido no Play).
- **Layout de celular novo:** as abas saíram; PARTY (direita) e ONLINE (à esquerda) ficam altos, de cima a baixo. Valores em `LobbyUIConfig` (`PhonePanel*`). Altura de toque do KICK ainda ~19 pontos num celular pequeno: **não testado em celular de verdade**.
- Place limpo (D-096). Em 2026-12-25 havia de novo uma cópia antiga do mapa nele, sem custo para o jogador: ver [[Mapa de Código - Lobby]].

## Party (2026-12-12, D-101 e D-105)
Feita no lobby: INVITE na lista ONLINE, aviso ACCEPT/DECLINE (15 s, com barra e animação), KICK e LEAVE PARTY, vagas e travadas por game pass, mensagens curtas. Só o líder convida e dá KICK; o líder que sai passa a vez ao membro mais antigo. **Testado:** a tela com estados simulados pelo servidor (um jogador só). **Não testado:** convidar, aceitar, kick e saída com **2 ou mais jogadores de verdade**. A party ainda **não viaja** com o jogador (falta o teleporte, BUILD BASE).

## BUILD BASE e viagem (2026-12-12, D-102, D-103, D-107)
- O líder (ou quem está sem party) aperta BUILD BASE: a tela de loading aparece com fade, e depois de 1,2 s o servidor cria um **servidor reservado** do place das ilhas e teleporta a party inteira (membro que aperta recebe `ONLY THE LEADER CAN START`). Uma cópia da mesma tela vai para `SetTeleportGui`, e o place das ilhas continua com a mesma tela (`ReplicatedFirst/LoadingScreen`) até a base do líder carregar (mínimo 2,5 s), para a troca de servidor não aparecer.
- No place das ilhas, `SaveServer` carrega o **save ativo do líder** (D-102); quem chega como membro da party **não tem sessão de save** (nada dele é carregado nem sobrescrito).
- **Testado no Studio:** o botão, o loading, o teleporte (a sessão de teste do Studio foi mesmo para o place das ilhas) e o jogo normal das ilhas sem erro.
- **Não testado:** a tela de chegada nas ilhas e o carregamento do save do líder pela viagem (precisa **publicar os dois places**; o Studio usa a versão publicada das ilhas), party de 2 jogadores viajando, falha de teleporte real.
- **Feito depois (D-108, D-109):** membros constroem na base do líder (itens do dono da base, limites pela base inteira), salvam pelo líder mas não carregam; engrenagem com BACK TO LOBBY (confirma, líder leva todos) e DAY/NIGHT de teste; a party se refaz no lobby; tela de chegada no lobby. Testado: engrenagem e painel (visual), envio do pedido de volta e loading; **não testado:** clique real na engrenagem (o mouse do teste não acertou), 2 jogadores, chegada de volta ao lobby e party refeita (precisam dos places publicados).
- **Falta:** limite de jogadores do servidor igual à party (o servidor reservado só aceita quem recebeu o código, mas o `MaxPlayers` do place das ilhas deve ser pelo menos 6).

## Não dito e pendências
- **Tamanho de toque no celular:** num celular deitado pequeno, KICK e INVITE ficam com uns 17 pontos de altura (o recomendado é 44); os 4 botões grandes passam de 50. Melhorar exige um layout próprio de celular.
- O que cada botão faz (ATTACK, BUILD BASE, LOADOUT, RANKED, KICK, INVITE, LEAVE) vem com a lógica da Fase 6 e 7.
- A ponta direita da faixa de listras é reta (na imagem é inclinada).

## Prompt usado (primeira versão, antes das formas de paralelogramo e do LOADOUT)
Medidas propostas na época (tela 1920x1080): barra do topo 80 px; coluna esquerda 560 px com ATTACK 560x130, BUILD BASE 560x130 e RANKED 560x90; party à direita 520 px com 4 espaços de 84 px, 2 travados por game pass e LEAVE PARTY; lista de jogadores com INVITE; toque mínimo 44 px. O texto do prompt (em inglês, para o ChatGPT) pedia: estilo de placa de alerta industrial, cantos retos, cores sólidas sem degradê nem brilho, paleta grafite e amarelo, fontes Oswald e Roboto Mono, diamante ciano apagado ao centro, e os mesmos textos da tela.

## Redesenho de 2026-12-17 (D-221) — DESFEITO por pedido do usuário (D-222)

- UI refeita pela imagem do usuário: fonte pixelada (Arcade), botões em paralelogramo (ATTACK amarelo, BUILD BASE verde, LOADOUT azul, RANKED cinza) com duas faixas à esquerda, barra do topo e de status inclinadas, painéis PARTY e ONLINE com cabeçalho amarelo. Mesmos nomes de elementos de antes, então os scripts seguem funcionando.
- Fundo: o próprio mundo (sem painel preto), com `BlurEffect` LobbyBlur (Size 12) e câmera orbitando `Workspace.BaseSize` (`LobbyCamera`: raio 200 na horizontal, 150 acima, 20 s por volta).
- O lobby não tem personagem; por isso `LobbyServer` pede `RequestStreamAroundAsync` em volta de BaseSize a cada 3 s, senão o mundo não carrega (StreamingEnabled).
- Removidos: Grid, Diamond (e o código do diamante) e a tira de listras (`HazardStrip` está escondida).
- Testado no Play do Lobby: visual, órbita (200/150/20 s medidos) e clique em ATTACK.

## Ajuste de camadas (2026-12-17)

Depois de reconstruir a tela do lobby (D-222), as janelas do ataque (`FilterPanel`, com o seletor de defensores, e `SearchPanel`, "SEARCHING FOR A BASE") ficaram com `ZIndex` 20, igual aos botões, e o `FilterPanel` aparecia atrás deles. Os dois agora têm `ZIndex` 30 (acima dos botões, abaixo de AttackMessage 40, Toast 60 e InvitePrompt 70). Conferido na captura de tela do Edit com cada painel visível. Se a tela do lobby for restaurada pelo Histórico de versões, conferir essas camadas de novo.

## Tutorial (D-288, D-289, 2026-12-27)

Na primeira vez, o lobby mostra uma frase de apresentação e depois só o BUILD BASE aceso; ATTACK e party ficam travados até o tutorial terminar. Detalhes: [[Sistema - Tutorial Obrigatório]].

## Visual atual: retrô (D-294, 2026-12-28)

Cores, fontes e listras descritas acima são do visual antigo. O atual está em [[Sistema - UI em Elementos (Estrutura e Como Mexer)]], seção 8: 4 botões do mesmo tamanho (ATTACK amarelo, BUILD BASE verde, LOADOUT azul, RANKED cinza com COMING SOON), nome BASE INVADERS com borda vermelha, letra pixelada, listras paradas e escondidas.

## Busca sem janela e porcentagens (D-308, 2026-12-30)

- **SEARCH** fecha o filtro e deixa só o trapézio e a barra de baixo. **ATTACK** (ou a barra) durante a busca abre `SearchPanel`: CANCEL no meio e a linha de minimizar em `Band/Minimize`.
- **X vermelho:** `SearchBanner/Stop`. Só o líder cancela; os outros veem ONLY THE PARTY LEADER CAN CANCEL.
- **Porcentagens:** `FilterPanel/Slider/Chance1..4`. O `AttackServer` publica a cada 5 s o atributo `BasesFor` (para cada tamanho de party, quantas bases abertas com 1, 2, 3 e 4 defensores têm vaga para todos); o `AttackClient` transforma em números inteiros que somam 100.
- **Barra em Scale:** os puxadores eram em pixels e cobriam os números no celular.
- **Sombra:** `UIShadow` (elemento `Shadow`) em `FilterPanel`, `SearchPanel` e `InvitePrompt`.
- **Amigos em verde** na lista ONLINE (`LobbyUIController`, `IsFriendsWithAsync`, resposta guardada).
- **Testado** no PC e no Galaxy A16 simulado, com números de bases simulados. **Não testado:** um amigo de verdade na lista, base de verdade na fila.

## Fundo preto e paralelogramos (D-314, 2026-12-30)

- O losango do fundo saiu. Os quatro botões são paralelogramos com 20° para a direita: `Body/Fill` girado dentro de `Body`, que corta em cima e embaixo; `Shadow/Fill` igual.
- Relevo em `Body/Edge` (`Top`, `Sides`, `Bottom`, com peças `Light` e `Dark`); ao apertar, claro e escuro trocam.
- Testado no PC (parado e apertado) e no celular simulado (A16). O passe Bigger Party é reconhecido no lobby.

## Botões (D-342, 2026-12-31)

RANKED virou SETTINGS: [[Sistema - Menu no Lobby (SETTINGS)]]. No ATTACK, número à esquerda e lupa à direita (testado com 0, 7 e 50+).

## Ordem dos painéis no celular (D-361, 2027-01-01)

No celular: PARTY no meio e ONLINE na direita (`LobbyUIController.layout`). Testado no iPhone 17 Pro emulado do Studio, com abrir e fechar o LOADOUT. Aparelho de verdade não testado.

## Quem entra pelo amigo vai para o lobby (D-375, 2027-01-01)

- Entrar por um amigo que está em servidor reservado (construindo ou em partida) abria um servidor público do lugar da base e carregava a base do próprio jogador.
- Todo caminho certo até a base teleporta com `mode = "build"` (PartyServer) ou `"attack"` (AttackServer). Sem isso (`ServerScriptService/DirectArrival`), o `DirectArrivalServer` mostra "BACK TO THE LOBBY", teleporta (4 tentativas) e, se não der, expulsa com aviso. `SaveServer` não pega a trava nem carrega a base; `TutorialServer` não começa.
- No Studio só vale com `ExecutePlayModeAsync({ DirectArrival = true, ... })`.
- **Testado:** chegada simulada (nenhuma peça carregada, sem tutorial, tela, 0 erros). **Não testado:** entrar por um amigo de verdade no jogo publicado.

## BUILD BASE escolhe o save (D-379)

- `SavePanel` mostra os 6 espaços; vazio aparece como NEW BASE. A escolha vai no teleporte como `slot` e o `SaveServer` da Base abre aquele save ou uma base vazia.
- Testado no Studio com uma cópia em memória dos saves do usuário: a vaga 2 abriu a base certa com 192 itens; a vaga 3 abriu uma base vazia, sem save em uso e com os outros dois intactos. Falta testar a viagem entre os dois lugares publicados.

## Conferências de 2027-01-01

- Salvar numa NEW BASE (vaga 3): pelo botão e pelo salvamento automático, grava só na vaga 3; as vagas 1 e 2 ficaram iguais (cópia em memória).
- Som ao passar o mouse e som de dinheiro na compra com moedas tocam (`UiSound`, tipos Hover e Cash). Compra com Robux não testada.
- Editor de botões do celular abre no lobby, com a seta de recolher.
- Não testado: END MATCH de ponta a ponta (só a tela com o aviso foi vista) e AUTOMATIC OPTIMIZATION com outra conta.

## Tempo de jogo escondido (D-387)

- `PlayTimeServer`, igual no lobby e na Base. Registro `PlayTime_v1` (no Studio, `Studio_PlayTime_v1`), chave `u<UserId>`, total em segundos.
- Para usar depois: `ServerStorage.PlayTimeOf:Invoke(userId)`. Nada vai para o cliente.
- Testado em memória nos dois lugares (soma sobre o valor anterior, grava em 60 s e ao sair). Não testado: fechamento do servidor e registro real do jogo publicado. Queda do servidor perde no máximo 60 s.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
