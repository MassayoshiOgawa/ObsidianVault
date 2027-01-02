---
tipo: referência
status: ativo
verificacao: lido do Studio do lobby em 2026-12-12
criado: 2026-12-12
atualizado: 2027-01-01
resumo: Scripts e objetos do place do lobby (placeId 78887852201083): LobbyGui, LobbyBackground, LobbyUIConfig, LobbyUIController
tags: [roblox, referencia, base-invaders]
---
# Mapa de Código - Lobby

Place do lobby: **placeId 78887852201083** (mesma experiência das ilhas, universeId 10784126123). Nota do sistema: [[14 - Projetos/Base Invaders/Sistemas/Lobby/Sistema - Lobby (Tela Inicial)]].

| Caminho | Tipo | Onde roda | O que faz |
|---|---|---|---|
| `StarterGui/LobbyBackground` | ScreenGui | Cliente | Fundo 10,10,10 em tela cheia (`ScreenInsets None`, DisplayOrder 49) |
| `StarterGui/LobbyGui` | ScreenGui | Cliente | A tela do lobby (`CoreUISafeInsets`, DisplayOrder 50); atributo `ForcePhone` liga o layout de celular para teste |
| `LobbyGui/Canvas` | Frame | Cliente | Tela única de 1672x941 com `UIAspectRatioConstraint`; filhos: `Diamond`, `Grid`, `TopBar` (com `Logo`), `HazardStrip`, `Coin`, `Coins`, `Divider`, `PlayerName`, `Avatar`, `AttackButton`, `BuildButton`, `LoadoutButton`, `RankedButton`, `PartyPanel`, `OnlinePanel`, `StatusBar` (as abas `PhoneTabs` foram removidas, D-097) |
| `Canvas/<X>Button` | Frame | Cliente | Botão inclinado: `Shadow` (parado), `Content` (`Body`/`Border` + textos, é o que se move) e `Hit` (TextButton invisível que recebe o mouse e o toque); atributo `Slant` |
| `LobbyGui/LobbyUIConfig` | ModuleScript | Cliente | **Só valores**: tela de projeto, layout de celular, hover, entrada, listras, diamante |
| `LobbyGui/LobbyUIController` | LocalScript | Cliente | Aparência e movimento: nome e foto do jogador, hover e toque, entrada, layout de celular (PARTY à direita e ONLINE à esquerda, ambos altos), lista ONLINE com **todos os jogadores do servidor** (uma linha por jogador, título `ONLINE n/máximo`), barra de rolagem, listras; relevo em camadas dos quatro botões em paralelogramo (`Body/Edge`, D-314). **Nenhuma função de jogo** (INVITE, KICK etc. ainda não fazem nada) |
| `ReplicatedStorage/PartyConfig` | ModuleScript | Ambos | Só valores da party: tamanho 4, +2 com game pass (`GamePassId` 0 até existir), convite 15 s |
| `ServerScriptService/PartyServer` | Script | Servidor | Dono da party (o servidor decide): convidar, aceitar/recusar, KICK, LEAVE, passar a liderança ao mais antigo, desfazer party de 1; cria `ReplicatedStorage/PartyRemotes` (Invite, Respond, Kick, Leave, Ready, Update, Incoming, Notice); D-307: vaga extra pelos atributos `Pass_PartySlot` e `Free_PartySlot` (lê `Codes_v1`) |
| `LobbyGui/PartyClient` | LocalScript | Cliente | Desenha as linhas da party (líder, membros com KICK, vagas, travadas), INVITE da lista ONLINE (só líder, ou quem não tem party), aviso ACCEPT/DECLINE com barra de tempo, mensagens curtas (toast) |
| `ReplicatedStorage/TravelConfig` | ModuleScript | Ambos | Id do place das ilhas (104096778273519, trocado na D-269) e o tempo de fade antes do teleporte |
| `ReplicatedStorage/LoadingScreenUI` | ModuleScript | Cliente | Tela de loading (grade, logo inclinado, listras andando, barra amarela, texto). **Cópia idêntica** em `ReplicatedFirst/LoadingScreenUI` no place das ilhas |
| `LobbyGui/TravelClient` | LocalScript | Cliente | Botão BUILD BASE (`BuildButton.Hit`) pede a viagem; ao receber `Travel` mostra o loading e entrega uma cópia à `TeleportService:SetTeleportGui`; `TravelFailed` tira o loading |
| `PartyServer` (parte BUILD BASE) | Script | Servidor | Só o líder leva a party; avisa `Travel`, espera o fade, `ReserveServer` + `TeleportAsync` com `TeleportData {mode="build", leaderUserId, members, maxPlayers}`; erro volta com `TravelFailed` |
| `ServerScriptService/LobbyServer` | Script | Servidor | Lobby sem personagem: copia o StarterGui para o PlayerGui (CharacterAutoLoads desligado) |
| `ReplicatedFirst/ArrivalScreen` | LocalScript | Cliente | Quem volta de uma base (`TeleportData.mode == "lobby"`) fica com a tela de loading até a `LobbyGui` aparecer (D-109) | [[14 - Projetos/Base Invaders/Sistemas/Lobby/Sistema - Lobby (Tela Inicial)]] |
| `StarterGui/LobbyGui/Canvas` | Frame |  | Elementos do Lobby, incluindo Toast, InvitePrompt, SearchPanel, FilterPanel e AttackMessage (D-204) |
| `ServerScriptService/TutorialGate` | ModuleScript |  | Quem ainda deve o tutorial: lê o registro, as chaves live/everyone e os saves; atributo TutorialLocked (New, Back ou nil); resetado trava de novo; erro de leitura espera e relê (D-292); só escreve no SKIP TUTORIAL do criador (D-293) |
| `StarterGui/TutorialGui` | ScreenGui |  | Tela do tutorial no lobby (DisplayOrder 60): luz, paredes de toque, escuro e caixa da frase, iguais aos do lugar das ilhas |
| `StarterGui/TutorialGui/TutorialGuide` | LocalScript |  | Os dois passos do lobby: apresentação de 3 s e a luz no BUILD BASE com o resto travado; some enquanto há tela de loading e volta se a viagem falhar |
| `ReplicatedStorage/Retro` | ModuleScript |  | Visual retrô (D-294): cópia igual ao ReplicatedStorage/UI/Retro da partida |
| `ServerScriptService/LoadoutService` | ModuleScript |  | Lobby: guarda a arma de cada slot, salva em PlayerLoadout_v1, trava e envia no teleporte (D-322) |
| `ServerScriptService/LoadoutServer` | Script |  | Lobby: liga o LoadoutService |
| `LobbyGui/LoadoutClient` | LocalScript |  | Tela LOADOUT: cortinas, câmera de cima, arrastar a arma até a maleta, troca rifle/pistola (D-322) |
| `StarterPlayerScripts/SettingsClient` | LocalScript |  | Aba AJUSTES do lobby e o botão SETTINGS (D-342) |
| `StarterPlayerScripts/ShopClient` | LocalScript |  | Aba SHOP; igual ao da partida menos o texto de bases perdidas (D-342) |
| `StarterPlayerScripts/RedeemClient` | LocalScript |  | Bloco RESGATAR CÓDIGO (D-342) |
| `StarterPlayerScripts/KeybindMenu` | LocalScript |  | Tela PERSONALIZAR TECLAS (D-342) |
| `StarterPlayerScripts/HudEditorClient` | LocalScript |  | Editor dos botões do celular (D-342) |
| `StarterPlayerScripts/HudSamples` | LocalScript |  | Botões de exemplo e lugares padrão para o editor (D-342) |
| `StarterPlayer/StarterPlayerScripts/LobbyView` | LocalScript |  | Gira a câmera em volta de LobbyScenery atrás do lobby (D-356) |
| `ServerScriptService/DirectArrival` | ModuleScript |  | diz se o jogador chegou direto, sem vir do lobby (D-375) |
| `ServerScriptService/DirectArrivalServer` | Script |  | manda ao lobby quem chegou direto no lugar da base (D-375) |
| `ServerScriptService/BaseSaves` | Script |  | D-379: lê os saves do jogador para a tela BUILD BASE do lobby (só leitura) |
| `StarterGui/LobbyGui/BuildBaseClient` | LocalScript |  | D-379: tela BUILD BASE: escolher um save ou NEW BASE, CANCEL e BUILD |
| `ReplicatedStorage/SceneryRoutes` | ModuleScript |  | D-380: as 5 rotas dos bonecos do cenário do lobby |
| `ServerScriptService/SceneryLooks` | Script |  | D-380: aparência dos 5 bonecos: maiores doadores ou skins prontas |
| `StarterPlayer/StarterPlayerScripts/SceneryBots` | LocalScript |  | D-380: anda com os 5 bonecos pelas rotas, 10 s dentro e 10 s fora da base, sem colisão |
| `ServerScriptService/PlayTimeServer` | Script |  | D-387: conta e grava os segundos de jogo de cada jogador (nos dois lugares, código igual); escondido; ServerStorage/PlayTimeOf lê o total |

**Limpeza (2026-12-12, D-096):** o place do lobby era cópia do das ilhas; foi limpo (mapa, vitrines, scripts de construção, armas, saves, `BuildGui`, `SaveGui`, ferramentas). Sobraram `Terrain` vazio, `LobbyBackground`, `LobbyGui` e `LobbyServer`. `Players.CharacterAutoLoads = false`; `StarterPlayer.DevTouchMovementMode` e `DevComputerMovementMode = Scriptable` (sem joystick nem andar, D-095). **Em 2026-12-25 (D-271) havia de novo uma cópia antiga do mapa neste lugar:** `MapIsland` (10.914 objetos), `Trees`, `TreesAroundBig`, `BushesAroundMap` e 126 scripts de cor de folha e flor. Não chega ao jogador (o cliente recebe 1 peça) e não custa fps; não apaguei nada, o usuário decide.

## Volta ao lobby e base da party (2026-12-12, D-108, D-109)
Lobby: `ReplicatedFirst/ArrivalScreen` (LocalScript) mantém a tela de loading quando o jogador volta de uma base (`TeleportData.mode == "lobby"`) até a `LobbyGui` aparecer; `PartyServer` (função `reunite`) refaz a party com `TeleportData.leaderId` e `members`.
Ilhas (outro place): `ReplicatedStorage/SettingsConfig` (id do lobby), `SettingsServer` (BACK TO LOBBY: o líder leva todos que constroem na base dele, o membro vai só; remotos em `ReplicatedStorage/SettingsRemotes`), `StarterPlayerScripts/SettingsClient` (desde D-121 é a aba SETTINGS do menu, ver Mapa de Código - HUD e Partida; confirmação, DAY/NIGHT de teste só na tela do jogador, loading), `ServerScriptService/BaseParty` (atributo de jogador `BaseOwnerId` = líder, vindo do `TeleportData`). `BuildServer`, `MineBlast` e os clientes de Delete, Stretch e Move comparam o dono com `BaseOwnerId` (ou o próprio `UserId`); `SaveServer` manda **Sync e Save** do membro para a sessão do líder (Load, New, Edit e Delete só o líder).

## Fila de pareamento: lado do atacante (Fase 7, D-132, D-133)
| Caminho | Tipo | O que faz |
|---|---|---|
| `ReplicatedStorage/QueueConfig` | ModuleScript | Só valores da fila (nomes dos mapas do MemoryStore, ids dos dois lugares, tempos). **Cópia idêntica** no lugar das Ilhas: manter as duas iguais |
| `ServerScriptService/QueueStore` | ModuleScript | Única porta da fila no MemoryStore (anúncio da base, reserva atômica de vagas, desistir). Sem acesso à API no Studio usa um substituto em memória. **Cópia idêntica** nas Ilhas |
| `ServerScriptService/AttackServer` | Script | Botão ATTACK: procura base na fila, reserva vaga e teleporta (D-113, D-116, D-132, D-133); D-238: a cada 5 s conta as bases abertas com vaga e publica em ReplicatedStorage.BasesSearching; D-308: publica `BasesFor`; só o líder cancela |
| `StarterGui/LobbyGui/AttackClient` | LocalScript | Cliente do botão ATTACK: filtro de defensores, busca, cancelar, mensagens; D-238: selo com o número de bases esperando (BasesBadge; só lupa e número desde a D-341); D-308: porcentagens, busca começa minimizada, X do trapézio |
| `PartyServer` (mudança) | Script | BUILD BASE grava o código do servidor reservado na fila (`QueueStore.setCode`) e expõe `ServerStorage/PartyOf` (BindableFunction: líder e membros) |


## Tutorial no lobby (D-288, D-289, 2026-12-27)

`AttackServer` recusa a busca de quem deve o tutorial (ou tem alguém na party que deve); `PartyServer` recusa convite mandado, recebido e aceito, e não refaz a party com quem deve; `AttackClient` avisa no lugar de abrir o filtro. BUILD BASE nunca é barrado. Cópias de antes, desligadas: `ServerStorage/OldTemplates_Backup/AttackServer_D288_before`, `PartyServer_D288_before` e `AttackClient_D288_before`. Teste no Studio: `ExecutePlayModeAsync({SaveInMemory=true, Gate='{"live":true}'})` faz o jogador parecer novo.

## Mudanças de 2026-12-30 (D-299, D-300)

`AttackClient` passou a barra e o texto da busca para o `SearchView` e ganhou a lupa com a bolinha que pulsa (`BasesBadge/Lens`, `Dot`, `Halo`); `AttackServer` manda o filtro de defensores no evento `Searching` e grava a espera pelo `SearchWaits`; `LobbyUIController` e `PartyClient` deixaram a animação dos botões pequenos com o `UiMotion`; `CoinsDisplay` conta as moedas. Detalhes: [[Sistema - Animações da Interface]].

## Doações e tradução (D-326, D-327)

O lobby tem cópias próprias de `DonationConfig`, `DonationService` (iguais às da base) e do `TranslationWords` (só as frases do lobby). O `PartyServer` avisa a compra do passe. Ver [[Mapa de Código - HUD e Partida (Doações e Tradução)]].

## Menu SETTINGS: cópias da partida (D-342, 2026-12-31)

Detalhes e diferenças em [[Sistema - Menu no Lobby (SETTINGS)]].

| Caminho no lobby | Tipo | O que faz aqui |
|---|---|---|
| `ServerScriptService/ShopServer` | Script | Compra com moedas |
| `ServerScriptService/RobuxServer` | Script | Passes e produtos; único `ProcessReceipt` do lobby |
| `ServerScriptService/KillSoundServer` | Script | Só guarda a escolha do som de abate |
| `ServerScriptService/CreatorServer` | Script | Testes do criador: loja, passes, tutorial, Robux |
| `ServerScriptService/CodeServer`, `TestMode`, `EconomyService` | Script, ModuleScripts | Iguais aos da partida |
| `ServerScriptService/HudLayoutServer`, `KeybindServer`, `PlayerSettingsServer` | Scripts | Guardam botões, teclas e opções 1 s depois da mudança |
| `StarterPlayerScripts/KillSoundClient` | LocalScript | Bloco SOM DE ABATE |
| `ReplicatedStorage/UI/MenuShell` | ModuleScript | Janela do menu e fundo escuro; os outros módulos de `UI` são cópias |
| `StarterGui/MenuWindowGui`, `MenuDimGui`, `HudEditorGui` | ScreenGui | Menu (56), fundo escuro (55), editor de botões (58) |
| `StarterGui/BuildGui`, `CombatPad`, `MenuGui` | ScreenGui | Só botões de exemplo invisíveis para o editor |

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
