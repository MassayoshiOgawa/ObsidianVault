---
tipo: referência
status: ativo
verificacao: n/a
criado: 2026-12-17
atualizado: 2026-12-17
resumo: Parte de Mapa de Código - HUD e Partida: Migração da UI para elementos (D-204)
tags: [roblox, referencia, base-invaders]
---
# Sistema - Migração da UI para Elementos

Parte de [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida]] (separada em 2026-12-17 para a nota principal não passar de 16 KB).

## Migração da UI para elementos (D-204)

Regra D-204: toda a UI é feita com elementos do Roblox salvos no lugar; scripts só ligam o comportamento. A migração mantém a UI idêntica (medida a 1920 x 1080).

**Como migrar uma tela (método testado no saldo de moedas):**
1. Dar nome único aos elementos sem nome no script (os nomes viram o caminho que o script procura).
2. Play a 1920 x 1080; no Client, `require(ReplicatedStorage.DevTools.UISnapshot)`: `measure(gui)` (medidas de antes) e `dump(gui)` (tabela com todas as propriedades diferentes do padrão).
3. Parar o Play; no Edit, cópia do script original em `ServerStorage/UIMigrationBackup` (desligada); `build(tabela, StarterGui)` cria os elementos; o script troca a criação por `WaitForChild`.
4. Play de novo e `measure`: posições, tamanhos, textos e visibilidade têm de bater com os de antes.
- `TextScale` (+10% nos textos) marca o atributo `TextBumped`; elementos copiados já trazem o atributo e não crescem duas vezes.
- Manter `ResetOnSpawn = false` onde o original tinha; manter os `UIScale` e o código de `rescale` (comportamento, não criação), para o celular continuar igual.
- Itens repetidos (linhas de saves, cartões da loja, prompts) viram moldes clonados por script.
- `ReplicatedStorage/DevTools/UISnapshot` era a ferramenta da migração; no fim (2026-12-17) saiu do jogo e foi guardada em `ServerStorage/UIMigrationBackup/UISnapshot` (a pasta `DevTools` vazia foi apagada).

**Checklist (jogo principal):**
- [x] Saldo de moedas `CoinHud` (2026-12-17; medidas idênticas)
- [x] Menu `MenuShell` (botão, janela, abas) (2026-12-17; elementos em `StarterGui/MenuGui` e `StarterGui/MenuWindowGui`; medidas idênticas; abrir, trocar de aba e fechar testados com clique real). As páginas das abas ainda são preenchidas pelos scripts de cada aba; `addTab` agora acha o botão e a página pelo nome (id) e não cria mais nada; o tamanho de celular da `WindowFrame` é aplicado pelo script.
- [x] Aba SETTINGS `SettingsClient` (2026-12-17; elementos em `MenuWindowGui/.../Pages/Inner/Settings/SettingsBody`; medidas idênticas; NIGHT, BACK TO LOBBY, CANCEL e DAY testados com clique real). A tela de viagem (`LoadingScreenUI`) continua por código até a migração da tela de carregamento.
- [x] Aba SAVES `SaveGuiController` (2026-12-17; fixos em `MenuWindowGui/.../Pages/Inner/Saves/SavesBody` (Status, LowerTitle); moldes clonados em `StarterGui/SaveGui/Templates`: SlotRow, EmptyRow, Editor, Toggle, Entry, EmptyList; medidas idênticas com estado de teste só na tela (5 vagas, editor aberto, 3 listas abertas); EDIT, abrir listas e o 1º clique do LOAD ("SURE?") testados com clique real; o 2º clique não foi testado para não mexer nos saves).
- [x] Aba SHOP `ShopClient` (2026-12-17; fixos em `MenuWindowGui/.../Pages/Inner/Shop/Grid` (com `UIGridLayout` de 4 colunas) e `Pages/Inner/ShopDetail`; cada item é um clone do molde `MenuWindowGui/Templates/ShopCard`; os blocos 3D dentro das imagens (ViewportFrame) continuam montados pelo script a partir do `ShopConfig`, porque são modelos e não UI; no celular o script troca para 3 colunas; a imagem da moeda vem do `EconomyConfig`; medidas idênticas; clicar num cartão e no BUY testados).
- [x] Partida `MatchClient` (vitória/derrota, espectador, avisos) (2026-12-17; `StarterGui/MatchHudGui` com MatchTimer, MatchNotice, Spectate e LeaveToLobby; `StarterGui/MatchResultGui` com Result/Box; medidas idênticas com tudo aberto e textos de exemplo; partida real não testada).
- [x] START MATCH e MATCH SETUP `MatchSetupClient` (2026-12-17; `StarterGui/MatchGui` com StartMatch, Popup, TestTimer, QueueStrip e Info; `StarterGui/MatchCenterGui` com SetupWindow, ReadyWindow e LogWindow (as três antes se chamavam "Panel"); medidas idênticas com tudo aberto; NIGHT, o slider de atacantes (aviso do passe aparece no 5) e o X testados com clique real; START TEST, a fila e o pop-up do dono não foram testados de ponta a ponta, porque disparam o servidor; os textos continuam vindo do `MatchConfig`; se o `MatchConfig` pedir mais de 6 atacantes, o script copia o `Tick1` para os números extras).
- [x] HUD de combate `Combat/Lib/Hud` (2026-12-17; `StarterGui/CombatGui` com AimDot, AimCircle, AimCircleDot, HitMark (Bar1, Bar2), Ammo e FIRE; `StarterGui/CombatPad` com os botões de celular PISTOL, RIFLE, WEAPON, UNEQUIP, RELOAD e AIM; cores e espessura da mira continuam vindo do `CombatConfig`; uma arma nova em `CombatConfig.Order` ganha um botão copiado de PISTOL; medidas idênticas com tudo à mostra; arma na mão e celular não testados).
- [x] Prompts `PromptClient` (2026-12-17; molde `ReplicatedStorage/Prompt/PromptReticle` (BillboardGui: SizeScale, Root com Scale, Reticle/Bracket1 a 8 com Glow, Label/Key/KeyText com WordPadding, Label/Action, Hit); cada prompt mostrado recebe uma cópia; valores do `PromptConfig` no molde; medidas idênticas; segurar E carrega o brilho e dispara; clique do mouse não testado).
- [x] Construção `BuildGuiController` (painel e barra) (2026-12-17; `StarterGui/BuildGui` com Panel (TitleBar/Title e Close/X1 e X2, Tabs, Body/Grid, Hint, History/RemoveAll, Undo e Redo, Footer/ItemLabel e GridTag), ToolBar, Toast e RotateButton; moldes escondidos em `BuildGui/Templates`: Tile, Tab, Return, Slot e Icons (Build, Shape, Move, Stretch, Delete, Letter; peças com atributo Ink); a Camera de cada cartão continua criada por código, porque uma Camera salva no molde não é copiada para o PlayerGui; medidas idênticas com Build e Delete; aba UTILITIES, cartão Lamp e o X testados com clique real).
- [x] Tela de carregamento `ReplicatedFirst/LoadingScreenUI` (2026-12-17; a ScreenGui `LoadingScreen` fica salva dentro do módulo (Root com GridV, GridH, Logo, Strip/Stripes/S, Text, Track/Fill); `create(visible)` entrega uma cópia; `setText`, `fade` e `animate` não mudaram; cópia idêntica, propriedade por propriedade, mostrada e escondida; o `SettingsClient` e a tela de entrada continuam usando o módulo).

**Checklist (Lobby; a `LobbyGui` já é feita de elementos):**
- [x] `PartyClient` (cria e clona partes da UI) (2026-12-17; as linhas já eram moldes; a mensagem virou `Canvas/Toast` (Bar, Text) e o convite virou `Canvas/InvitePrompt` (Edge, Text, Accept, Decline, Timer), feitos com as mesmas propriedades do código; aparecem uma vez e sem erros; convite real entre dois jogadores não testado).
- [x] `AttackClient` (painel de ataque e sliders) (2026-12-17; `Canvas/SearchPanel` (Band/Title, Headline, Detail, Minimize, Cancel), `Canvas/FilterPanel` (Band/Title, Caption, Range, Slider/Rail com Track, Fill, MinHandle e MaxHandle com Inner, Tick1 a 6, Warning com Bar e Text, Cancel, Search), `Canvas/AttackMessage` e `StatusBar/Hit`; se o `QueueConfig` pedir mais defensores, o script copia o Tick1; testado com clique real: ATTACK abre o filtro, o trilho leva o MAX a 6 e mostra o aviso, CANCEL fecha; busca real não testada).
- [x] `LobbyUIController` (partes criadas por código) (2026-12-17; a única peça criada por código era o suporte `HazardStrip/Stripes`, agora elemento com as 24 listras S dentro; as listras continuam andando).
- [x] Tela de carregamento `LoadingScreenUI` (2026-12-17; `ReplicatedStorage/LoadingScreenUI` do Lobby, mesma troca do lugar principal (o módulo era igual nos dois); usado pelo `ArrivalScreen` e pelo `TravelClient`; teleporte não testado).

## Fim da migração (2026-12-17)

- Todas as telas dos dois lugares viraram elementos; uma varredura final nos scripts (fora do `ServerStorage`) não achou mais nenhuma UI criada por código. Sobram só as bibliotecas `UIStyle` e `CoinIcon`, que ainda têm funções de criar UI, mas nenhum script do jogo chama essas funções (usam só cores, escala e `CoinIcon.format`).
- Coisas que continuam por código, porque não são UI: a Camera dos cartões 3D (o `ViewportFrame` precisa dela, e uma Camera salva no molde não é copiada para o PlayerGui) e os modelos 3D dentro dos cartões.
- Os scripts originais estão em `ServerStorage/UIMigrationBackup` nos dois lugares (Lobby: `LoadingScreenUI`, `PartyClient`, `AttackClient`, `LobbyUIController`).
- Não testado: celular, partida real, teleporte entre os lugares e convite de grupo entre dois jogadores.

## Guia permanente

O mapa de todas as telas, as regras de como mexer e os roteiros (criar tela nova, converter tela antiga) estão em [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - UI em Elementos (Estrutura e Como Mexer)]]; esta nota guarda o histórico da migração.

## Auditoria do Lobby (2026-12-17)

- A pedido do usuário, o Lobby foi revisto de novo por inteiro. Resultado: nenhum script do lugar cria UI por código; tudo é elemento salvo em `StarterGui/LobbyGui/Canvas` (mais `LobbyBackground`) ou no módulo `ReplicatedStorage/LoadingScreenUI`.
- Testado em Play com eventos simulados do servidor de teste: aviso e convite de grupo aparecem como antes e o DECLINE fecha; a busca de partida mostra a tela, o MINIMIZE esconde e a barra de status reabre; console sem erros.
- Continua por código só o que não é UI (`RemoteEvent`, `TeleportOptions`, clones de linhas e a cópia da `LobbyGui` para o jogador pelo `LobbyServer`).

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]]
