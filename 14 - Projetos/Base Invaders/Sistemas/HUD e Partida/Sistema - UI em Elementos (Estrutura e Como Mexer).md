---
tipo: sistema
status: ativo
verificacao: n/a
criado: 2026-12-17
atualizado: 2026-12-30
resumo: Mapa de todas as telas feitas de elementos (nomes, caminhos, moldes), regras de como mexer, armadilhas e roteiro para criar ou mudar uma tela (D-204)
tags: [roblox, sistema, base-invaders]
---
# Sistema - UI em Elementos (Estrutura e Como Mexer)

**Regra (D-204):** toda a UI dos jogos é feita de **elementos do Roblox salvos no lugar** (visíveis no Explorer, editáveis no Studio). Script nenhum cria tela: ele só **liga** (cliques, textos, números, mostrar e esconder) a elementos que já existem. Peças que se repetem (linhas, cartões, abas) são **moldes** escondidos, clonados pelo script. Base de tamanho: **1920 x 1080**. Como a migração foi feita e o histórico: [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos]]. Estilo visual: D-069 (skill `roblox-ui-estilo-usuario`).

## 1. Onde fica cada tela

### Lugar principal (`StarterGui`, salvo no lugar)
| Tela | Elementos | Script que liga | Notas |
|---|---|---|---|
| Indicador de dano | `DamageGui` | `StarterPlayerScripts/DamageFromClient` | molde `Arrow`; a caixa de moedas `CoinHud` saiu (D-311) |
| Menu (botão e janela) | `MenuGui`, `MenuWindowGui` (`WindowFrame/Window/Pages/Inner/...`) | `ReplicatedStorage/UI/MenuShell` | a faixa MENU só fica azul com o menu aberto (normal); moedas e foto em `TabBar/Wallet` (D-294) |
| Aba SETTINGS | `MenuWindowGui/.../Settings/SettingsBody` (Block2, Block3) | `SettingsClient` | a tela de viagem usa o `LoadingScreenUI` |
| Aba SAVES | `SaveGui` (`Saves/SavesBody`), moldes em `SaveGui/Templates` (SlotRow, EmptyRow, Editor, Toggle, Entry, EmptyList) | `SaveGui/SaveGuiController` | função `clone(mould,name,order)` |
| Aba SHOP | `.../Pages/Inner/Shop/Grid`, `ShopDetail`, molde `MenuWindowGui/Templates/ShopCard` | `ShopClient` | os blocos 3D de cada cartão são montados pelo script (`picture`) |
| START MATCH, aviso, fila | `MatchGui` (DisplayOrder 25) | `MatchSetupClient` | |
| Janelas SETUP, READY, LOG | `MatchCenterGui` (DisplayOrder 26, sem inset) | `MatchSetupClient` (`panelOf(name)`) | cada janela: TitleBar, Stripes, Body; escala Setup 1.84, outras 1.15 |
| HUD da partida | `MatchHudGui` (24): MatchTimer, MatchNotice, Spectate, LeaveToLobby | `MatchClient` | |
| Resultado | `MatchResultGui` (30, sem inset) | `MatchClient` | |
| Soltar o mouse (Z) | `MouseGui` (35): MouseHint, MouseFree | `MouseUnlockClient` | fica por cima do resultado (D-265) |
| Combate (mira, munição, FIRE) | `CombatGui` (5) | `ReplicatedStorage/Combat/Lib/Hud` | cor e espessura da mira vêm do `CombatConfig` |
| Botões de arma do celular | `CombatPad` (4): WEAPON, UNEQUIP (fora da partida), RELOAD, AIM; um botão de arma só desde a D-247 | `Combat/Lib/Hud` (`layout`) | o WEAPON alterna só entre as 2 primeiras armas de `CombatConfig.Order` (arma nova: ajustar no CombatClient) |
| Construção | `BuildGui`: Panel, ToolBar, Toast, RotateButton; moldes em `BuildGui/Templates` (Tile, Tab, Return, Slot, Icons/Build, Shape, Move, Stretch, Delete, Letter) | `BuildGui/BuildGuiController` | ícones: peças com atributo `Ink` recebem a cor do espaço |
| Prompts de interação | molde `ReplicatedStorage/Prompt/PromptReticle` (BillboardGui) | `StarterPlayerScripts/PromptClient` | valores em `Prompt/PromptConfig`; cada prompt mostrado ganha uma cópia |
| Tela de carregamento | ScreenGui `LoadingScreen` **dentro** do módulo `ReplicatedFirst/LoadingScreenUI` | `LoadingScreen`, `SettingsClient` (`create`, `setText`, `fade`, `animate`) | `create(visible)` entrega uma cópia |

### Lobby (`StarterGui/LobbyGui/Canvas`)
Auditoria completa do Lobby (2026-12-17): todos os scripts do lugar foram varridos e **nenhum cria UI por código** (os `Instance.new` que sobram são só RemoteEvents, pastas e `TeleportOptions` dos scripts de servidor; os `Clone` são moldes de linhas e a cópia da `LobbyGui` para o jogador). Os botões ATTACK, BUILD BASE, LOADOUT e RANKED (`Shadow`, `Content`, `Hit`), o fundo (`LobbyBackground`), o diamante, a grade, a barra de cima, as moedas, o painel PARTY (`PartyPanel/Rows`, com linhas de exemplo `Leader`, `Member1`, `Empty`, `GamePass1` que o script usa como molde e apaga ao rodar) e o painel ONLINE (`OnlinePanel/List`, molde `Row1`) já eram elementos. Entraram na D-204: `Toast` (Bar, Text) e `InvitePrompt` (Edge, Text, Accept, Decline, Timer) para o `PartyClient`; `SearchPanel` e `FilterPanel` (slider: Slider/Rail com Track, Fill, MinHandle, MaxHandle, Tick1 a 6, Warning) e `AttackMessage`, mais `StatusBar/Hit`, para o `AttackClient`; `HazardStrip/Stripes` (24 listras `S`) para o `LobbyUIController`. `ReplicatedStorage/LoadingScreenUI` é o mesmo módulo do lugar principal (têm de ficar iguais).

## 2. Regras para mexer (valem para qualquer tela)
1. **Mudar o visual** (cor, posição, tamanho, texto fixo): edite o elemento no Explorer. Não precisa mexer em script.
2. **Textos já vêm 10% maiores:** os `TextLabel` e `TextButton` ficam salvos com o `TextSize` já aumentado (D-125) e o atributo `TextBumped = true`, para o `TextScale.watch` não aumentar outra vez. Elemento de texto **novo** na mão: ponha o tamanho final que quer ver e crie o atributo `TextBumped = true`.
3. **Escala:** cada tela tem um `UIScale` salvo com o valor de 1080p (por exemplo 1.15). O script ainda recalcula (`rescale`) para outras telas; o valor salvo é só o ponto de partida.
4. **Estado inicial:** o que o script mostra ou esconde fica salvo com `Visible = false`. Moldes ficam com `Visible = false` dentro de uma pasta `Templates`; o script clona e liga `Visible = true`.
5. **Nunca mude um nome** de elemento sem trocar no script: os scripts acham tudo por `WaitForChild("Nome")`. Para ler o rótulo chamado `Name` use `row:FindFirstChild("Name")` (é também propriedade).
6. **Camera de ViewportFrame não é copiada** para o PlayerGui: ela, os modelos 3D dos cartões e quem for `Camera` continuam criados pelo script.
7. **Lista que cresce com a configuração** (ticks do slider, botões de arma): o script copia o primeiro elemento (por exemplo `Tick1`, `PISTOL`) se a configuração pedir mais do que existe.
8. **Texto do jogador em inglês**, também nos elementos.

## 3. Roteiro: criar uma tela nova
1. Desenhe os elementos no Studio (ou monte pela API em Edit): ScreenGui com `ResetOnSpawn = false`, nomes claros, `UIScale`, `AutoLocalize = false`, `BorderSizePixel = 0`, cores do D-069 (INK, SLAB, SLABON, BAND, TEXT, DIM, ACC, RED).
2. Script só com `WaitForChild` e ligações; repetição vira molde em `Templates`.
3. Teste em Play a 1920 x 1080, com clique real (`user_mouse_input` por `instance_path`), e olhe o console.
4. Registre no Vault: linha na tabela da seção 1, `vault script ...`, e `vault auditar`.

## 4. Roteiro: converter uma tela antiga feita por código
É o método da migração, e a ferramenta ainda existe: `ServerStorage/UIMigrationBackup/UISnapshot` (mova de volta para `ReplicatedStorage/DevTools` enquanto usar e guarde de novo depois).
1. Play a 1920 x 1080; mostre tudo; `S.measure(gui)` (medidas de antes) e `S.dump(gui)` (tabela de propriedades).
2. Pare o Play. Em Edit, dentro de `ChangeHistoryService:TryBeginRecording`, `S.build(tabela, game.StarterGui)`; guarde o script original em `ServerStorage/UIMigrationBackup` (Clone, `Enabled = false`).
3. Reescreva o script trocando a criação por `WaitForChild`; confira com `loadstring(src)` e procure sobras (`Instance.new`, `UI.new`, `UI.label`).
4. Play: `measure` de novo (**tem de ser igual**), clique real, console.
5. Registre no Vault no mesmo dia.

## 5. Armadilhas já pagas
- Nunca chame `require` do `MenuShell` pelo `execute_luau`.
- Em `execute_luau`, linha que começa com `(` dá "Ambiguous syntax": ponha `;` antes ou use uma variável.
- Para trocar o `Source`, use strings `[==[ ]==]`; confira com `loadstring`.
- `multi_edit` é atômico: se um `old_string` não bater, nada muda.
- Durante o Play o Edit fica indisponível; pare o Play antes de editar.
- Para medir um estado de saves sem tocar nos dados reais, use um estado falso enviado só à tela (`SaveState:FireClient`).
- Salvar o lugar (Ctrl+S) é do usuário, sempre, nos dois lugares.
- **Molde em `Folder` dentro de `ScreenGui` aparece na tela** (D-250): a pasta não esconde nada. Deixe o molde com `Visible = false` e ligue `Visible = true` no clone. Foi assim que os moldes do painel RECOVERY viraram uma linha cinza no topo.

## 6. Não testado ainda
Celular (toque), uma partida real de ponta a ponta, o teleporte entre os dois lugares, convite de grupo entre dois jogadores reais, busca real de partida (no Lobby o convite, o aviso, a tela de busca, MINIMIZE e a barra de status foram testados com eventos simulados pelo servidor de teste e cliques reais).

## 7. Prévia na edição e constraint manual (D-273)

- **Regra:** quem coloca o `UIAspectRatioConstraint` é o usuário. Criou uma tela ou elemento novo: deixar sem a constraint e **lembrar o usuário** de colocar, dizendo o endereço.
- **Prévia desligada em 2026-12-25 (D-275):** o usuário pediu para voltar como estava; conferido em 444 peças, visibilidade igual à cópia `UI_antes_D273`. O script `PreviaDeTelas` foi apagado.
- **Aguardando o teste no celular (D-275):** as telas do lugar principal estão em Scale com constraint em cada peça; ver [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Telas em Scale (UiFit)]]. Se o usuário confirmar, a regra acima muda. Os itens abaixo descrevem como era antes da D-275.
- **Constraints tiradas** (valores, se o usuário quiser repor): `CoinHud/Balance` 3,842 ScaleWithParentSize Width · `CoinHud/Balance/Coin` 1 FitWithinMaxSize Height · `MenuWindowGui/WindowFrame` 1,216 FitWithinMaxSize Width. A do lobby (`LobbyGui/Canvas`) foi reposta (D-274). Ficaram as das vitrines `ReplicatedStorage/UIShowcases`.
- **Sem elas:** a moeda do canto fica esticada por cima do número (visto no Play, PC 1920x1080). E no celular a janela do menu (`MenuFrameTouch` 0,72 x 0,94, com o conteúdo escalado só pela largura) passa da tela em aparelho mais largo que ~16:10 (conta pelo código, não visto em aparelho).
- **Causa provável dos botões enormes (achada no código, não reproduzida em celular):** o redimensionamento automático tem piso: `math.clamp(math.min(largura/1280, altura/760), 0.66, 1.15)` no toque (`UIStyle.autoScale`, `MenuShell.screenScale`, `BuildGuiController`, `MatchClient`, e o `rescale` do `MatchSetupClient`). Numa tela lógica de 640x360 o certo seria 0,47 e o piso força 0,66 (40% maior). Enquanto ele existir, ajustar só o Size não resolve: o `UIScale` multiplica por cima.
- **Scripts que sobrescrevem posição ou tamanho em jogo:** BuildGui (Panel, ToolBar, Toast, RotateButton, ConfirmButton), MatchGui (StartMatch, QueueStrip, TestTimer), janelas do MatchCenterGui, MatchHudGui (LeaveToLobby, Spectate, MatchNotice), CombatPad (os 4), WindowFrame do menu (só em toque). O lobby não usa redimensionamento por script.

## 8. Visual retrô (D-294, 2026-12-28)

- **Onde moram as cores e a letra:** módulo `ReplicatedStorage/UI/Retro` (partida) e `ReplicatedStorage/Retro` (lobby), iguais. O `UIStyle` aponta para ele. O relevo e os contornos são `UIStroke` salvos nos elementos (atributo `Px` = espessura em 1080p); o `RetroClient` ajusta à tela e afina a letra pequena.
- **Mudar a cor de tudo:** a tabela `Retro.Color` só vale para o que o script pinta; a cor parada fica salva em cada elemento.
- **Telas novas ou refeitas:** `MenuWindowGui/WindowFrame/Window/TabBar/Wallet` (Coin, Amount, Divider, Avatar: moedas e foto no canto direito, preenchidas pelo `MenuShell`); `CoinHud/Balance` com a moeda **dentro** da caixa e com metade do tamanho (pedido do usuário em 2026-12-30: `Coin` 0,130 x 0,5 da caixa, posição 0,19); no lobby, `Canvas/Coin/Picture` (a moeda do jogo), `LogoEdge` e os 4 botões do mesmo tamanho. O que saiu do desenho (listras, sombra, grade) está escondido, não apagado.
- **Cópia do visual antigo:** `ServerStorage/OldTemplates_Backup/UI_antes_D294` nos dois lugares.
- **Aviso de tecla (`PromptClient`):** a letra nova dá erro em `GetTextSize`; a largura agora é calculada (0,362 do tamanho por letra) e as letras subiram para 24 e 26.
- **Testado (Studio, só memória):** menu, saves, loja, construção, partida curta com o fim VICTORY, tutorial e lobby no computador e no Galaxy A16 simulado; aviso de tecla nos dois. **Só vistas ligando à mão:** Spectate, LeaveToLobby, Forfeit, câmera, MATCH SETUP e RECOVERY no celular, READY, LOG (vazia), escolha do fim do tutorial e o monitor da Estação de Câmeras. **Não testado:** aparelho real, dois jogadores, viagem do lobby para a partida já publicada.
- **Falta de propósito:** animação e som das telas (o usuário pede depois). Constraint a pôr pelo usuário: as 4 peças da `Wallet` e a própria `Wallet`, e `Canvas/Coin/Picture` no lobby.
- **É o padrão fixo (D-309, usuário, 2026-12-30):** a interface atual foi aprovada ("muito boa") e toda tela nova ou mudada segue este visual e as animações do `UiMotion`.

## Celular: borda da tela e letras (D-296, D-298)

- `CombatGui`, `CombatPad` e `BuildGui` têm `ClipToDeviceSafeArea` desligado: um botão personalizado aparece inteiro até a borda real. Não ligar de novo.
- Letras maiores no toque: mudar o atributo `DText` (e `DH` para altura) e chamar `UiFit.refresh`; mexer direto no `Size` ou no `MaxTextSize` não adianta, o `UiFit` refaz. Feito no `ShopClient` (descrição, imagem do painel some) e no `BuildGuiController` (nome do item e instrução).
- O editor de botões testado no Studio grava em `Studio_HudLayouts_v1` mesmo no Play em memória.

## Animações (D-299, 2026-12-30)

Janela nova recebe o atributo `Motion` (`Top`, `Bottom`, `Left`, `Right` ou `Page`); botão transparente ou de fundo recebe `NoPress`. O módulo só mexe no Offset, então Position e margens salvas devem ficar em Scale. Tabela completa: [[Sistema - Animações da Interface]].

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Organização da Tela (HUD)]] · [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos]] · [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida]]
