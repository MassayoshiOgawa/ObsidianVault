---
tipo: referência
status: ativo
verificacao: lido do Studio do lobby em 2026-12-12
criado: 2026-12-12
atualizado: 2026-12-17
resumo: Scripts e objetos do place do lobby (placeId 104096778273519): LobbyGui, LobbyBackground, LobbyUIConfig, LobbyUIController
tags: [roblox, referencia, base-invaders]
---
# Mapa de Código - Lobby

Place do lobby: **placeId 104096778273519** (mesma experiência das ilhas, universeId 10784126123). Nota do sistema: [[14 - Projetos/Base Invaders/Sistemas/Lobby/Sistema - Lobby (Tela Inicial)]].

| Caminho | Tipo | Onde roda | O que faz |
|---|---|---|---|
| `StarterGui/LobbyBackground` | ScreenGui | Cliente | Fundo 10,10,10 em tela cheia (`ScreenInsets None`, DisplayOrder 49) |
| `StarterGui/LobbyGui` | ScreenGui | Cliente | A tela do lobby (`CoreUISafeInsets`, DisplayOrder 50); atributo `ForcePhone` liga o layout de celular para teste |
| `LobbyGui/Canvas` | Frame | Cliente | Tela única de 1672x941 com `UIAspectRatioConstraint`; filhos: `Diamond`, `Grid`, `TopBar` (com `Logo`), `HazardStrip`, `Coin`, `Coins`, `Divider`, `PlayerName`, `Avatar`, `AttackButton`, `BuildButton`, `LoadoutButton`, `RankedButton`, `PartyPanel`, `OnlinePanel`, `StatusBar` (as abas `PhoneTabs` foram removidas, D-097) |
| `Canvas/<X>Button` | Frame | Cliente | Botão inclinado: `Shadow` (parado), `Content` (`Body`/`Border` + textos, é o que se move) e `Hit` (TextButton invisível que recebe o mouse e o toque); atributo `Slant` |
| `LobbyGui/LobbyUIConfig` | ModuleScript | Cliente | **Só valores**: tela de projeto, layout de celular, hover, entrada, listras, diamante |
| `LobbyGui/LobbyUIController` | LocalScript | Cliente | Aparência e movimento: nome e foto do jogador, hover e toque, entrada, layout de celular (PARTY à direita e ONLINE à esquerda, ambos altos), lista ONLINE com **todos os jogadores do servidor** (uma linha por jogador, título `ONLINE n/máximo`), barra de rolagem, listras, diamante. **Nenhuma função de jogo** (INVITE, KICK etc. ainda não fazem nada) |
| `ReplicatedStorage/PartyConfig` | ModuleScript | Ambos | Só valores da party: tamanho 4, +2 com game pass (`GamePassId` 0 até existir), convite 15 s |
| `ServerScriptService/PartyServer` | Script | Servidor | Dono da party (o servidor decide): convidar, aceitar/recusar, KICK, LEAVE, passar a liderança ao mais antigo, desfazer party de 1; cria `ReplicatedStorage/PartyRemotes` (Invite, Respond, Kick, Leave, Ready, Update, Incoming, Notice) |
| `LobbyGui/PartyClient` | LocalScript | Cliente | Desenha as linhas da party (líder, membros com KICK, vagas, travadas), INVITE da lista ONLINE (só líder, ou quem não tem party), aviso ACCEPT/DECLINE com barra de tempo, mensagens curtas (toast) |
| `ReplicatedStorage/TravelConfig` | ModuleScript | Ambos | Id do place das ilhas (78887852201083) e o tempo de fade antes do teleporte |
| `ReplicatedStorage/LoadingScreenUI` | ModuleScript | Cliente | Tela de loading (grade, logo inclinado, listras andando, barra amarela, texto). **Cópia idêntica** em `ReplicatedFirst/LoadingScreenUI` no place das ilhas |
| `LobbyGui/TravelClient` | LocalScript | Cliente | Botão BUILD BASE (`BuildButton.Hit`) pede a viagem; ao receber `Travel` mostra o loading e entrega uma cópia à `TeleportService:SetTeleportGui`; `TravelFailed` tira o loading |
| `PartyServer` (parte BUILD BASE) | Script | Servidor | Só o líder leva a party; avisa `Travel`, espera o fade, `ReserveServer` + `TeleportAsync` com `TeleportData {mode="build", leaderUserId, members, maxPlayers}`; erro volta com `TravelFailed` |
| `ServerScriptService/LobbyServer` | Script | Servidor | Desliga `Players.CharacterAutoLoads` e copia `StarterGui` para o `PlayerGui` de cada jogador (sem personagem o Roblox não copia sozinho) |
| `ReplicatedFirst/ArrivalScreen` | LocalScript | Cliente | Quem volta de uma base (`TeleportData.mode == "lobby"`) fica com a tela de loading até a `LobbyGui` aparecer (D-109) | [[14 - Projetos/Base Invaders/Sistemas/Lobby/Sistema - Lobby (Tela Inicial)]] |
| `StarterGui/LobbyGui/Canvas` | Frame |  | Elementos do Lobby, incluindo Toast, InvitePrompt, SearchPanel, FilterPanel e AttackMessage (D-204) |

**Limpeza (2026-12-12, D-096):** o place do lobby era cópia do das ilhas; foi limpo (mapa, vitrines, scripts de construção, armas, saves, `BuildGui`, `SaveGui`, ferramentas). Sobraram `Terrain` vazio, `LobbyBackground`, `LobbyGui` e `LobbyServer`. `Players.CharacterAutoLoads = false`; `StarterPlayer.DevTouchMovementMode` e `DevComputerMovementMode = Scriptable` (sem joystick nem andar, D-095).

## Volta ao lobby e base da party (2026-12-12, D-108, D-109)
Lobby: `ReplicatedFirst/ArrivalScreen` (LocalScript) mantém a tela de loading quando o jogador volta de uma base (`TeleportData.mode == "lobby"`) até a `LobbyGui` aparecer; `PartyServer` (função `reunite`) refaz a party com `TeleportData.leaderId` e `members`.
Ilhas (outro place): `ReplicatedStorage/SettingsConfig` (id do lobby), `SettingsServer` (BACK TO LOBBY: o líder leva todos que constroem na base dele, o membro vai só; remotos em `ReplicatedStorage/SettingsRemotes`), `StarterPlayerScripts/SettingsClient` (desde D-121 é a aba SETTINGS do menu, ver Mapa de Código - HUD e Partida; confirmação, DAY/NIGHT de teste só na tela do jogador, loading), `ServerScriptService/BaseParty` (atributo de jogador `BaseOwnerId` = líder, vindo do `TeleportData`). `BuildServer`, `MineBlast` e os clientes de Delete, Stretch e Move comparam o dono com `BaseOwnerId` (ou o próprio `UserId`); `SaveServer` manda **Sync e Save** do membro para a sessão do líder (Load, New, Edit e Delete só o líder).

## Fila de pareamento: lado do atacante (Fase 7, D-132, D-133)
| Caminho | Tipo | O que faz |
|---|---|---|
| `ReplicatedStorage/QueueConfig` | ModuleScript | Só valores da fila (nomes dos mapas do MemoryStore, ids dos dois lugares, tempos). **Cópia idêntica** no lugar das Ilhas: manter as duas iguais |
| `ServerScriptService/QueueStore` | ModuleScript | Única porta da fila no MemoryStore (anúncio da base, reserva atômica de vagas, desistir). Sem acesso à API no Studio usa um substituto em memória. **Cópia idêntica** nas Ilhas |
| `ServerScriptService/AttackServer` | Script | Botão ATTACK: só o líder (ou quem está sozinho); procura a base mais antiga com vagas e com defensores dentro da faixa pedida (D-187), para a party inteira (nunca divide), reserva as vagas, espera o mínimo e teleporta a party para o servidor reservado da base com `TeleportData {mode="attack", ownerId}`. Remotos em `ReplicatedStorage/AttackRemotes` (`Search`, `Cancel`, `State`) |
| `StarterGui/LobbyGui/AttackClient` | LocalScript | Tela de busca (centro) com MINIMIZE e CANCEL e status no rodapé (`StatusBar`); clicar na barra reabre a tela minimizada; o botão ATTACK abre antes a janela FilterPanel com a faixa de defensores de 1 a 6 e aviso a partir de 5 (D-187) |
| `PartyServer` (mudança) | Script | BUILD BASE grava o código do servidor reservado na fila (`QueueStore.setCode`) e expõe `ServerStorage/PartyOf` (BindableFunction: líder e membros) |


Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
