---
tipo: sistema
status: ativo
verificacao: n/a
criado: 2026-12-17
atualizado: 2026-12-17
resumo: Mapa de todas as telas feitas de elementos (nomes, caminhos, moldes), regras de como mexer, armadilhas e roteiro para criar ou mudar uma tela (D-204)
tags: [roblox, sistema, base-invaders]
---
# Sistema - UI em Elementos (Estrutura e Como Mexer)

**Regra (D-204):** toda a UI dos jogos é feita de **elementos do Roblox salvos no lugar** (visíveis no Explorer, editáveis no Studio). Script nenhum cria tela: ele só **liga** (cliques, textos, números, mostrar e esconder) a elementos que já existem. Peças que se repetem (linhas, cartões, abas) são **moldes** escondidos, clonados pelo script. Base de tamanho: **1920 x 1080**. Como a migração foi feita e o histórico: [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos]]. Estilo visual: D-069 (skill `roblox-ui-estilo-usuario`).

## 1. Onde fica cada tela

### Lugar principal (`StarterGui`, salvo no lugar)
| Tela | Elementos | Script que liga | Notas |
|---|---|---|---|
| Moedas | `CoinHud` | `StarterPlayerScripts/CoinHud` | a moeda usa `EconomyConfig.CoinImage` |
| Menu (botão e janela) | `MenuGui`, `MenuWindowGui` (`WindowFrame/Window/Pages/Inner/...`) | `ReplicatedStorage/UI/MenuShell` | a faixa MENU só fica amarela com o menu aberto (normal) |
| Aba SETTINGS | `MenuWindowGui/.../Settings/SettingsBody` (Block2, Block3) | `SettingsClient` | a tela de viagem usa o `LoadingScreenUI` |
| Aba SAVES | `SaveGui` (`Saves/SavesBody`), moldes em `SaveGui/Templates` (SlotRow, EmptyRow, Editor, Toggle, Entry, EmptyList) | `SaveGui/SaveGuiController` | função `clone(mould,name,order)` |
| Aba SHOP | `.../Pages/Inner/Shop/Grid`, `ShopDetail`, molde `MenuWindowGui/Templates/ShopCard` | `ShopClient` | os blocos 3D de cada cartão são montados pelo script (`picture`) |
| START MATCH, aviso, fila | `MatchGui` (DisplayOrder 25) | `MatchSetupClient` | |
| Janelas SETUP, READY, LOG | `MatchCenterGui` (DisplayOrder 26, sem inset) | `MatchSetupClient` (`panelOf(name)`) | cada janela: TitleBar, Stripes, Body; escala Setup 1.84, outras 1.15 |
| HUD da partida | `MatchHudGui` (24): MatchTimer, MatchNotice, Spectate, LeaveToLobby | `MatchClient` | |
| Resultado | `MatchResultGui` (30, sem inset) | `MatchClient` | |
| Combate (mira, munição, FIRE) | `CombatGui` (5) | `ReplicatedStorage/Combat/Lib/Hud` | cor e espessura da mira vêm do `CombatConfig` |
| Botões de arma do celular | `CombatPad` (5): PISTOL, RIFLE, WEAPON, UNEQUIP, RELOAD, AIM | `Combat/Lib/Hud` (`layout`) | arma nova em `CombatConfig.Order` ganha botão copiado do PISTOL |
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

## 6. Não testado ainda
Celular (toque), uma partida real de ponta a ponta, o teleporte entre os dois lugares, convite de grupo entre dois jogadores reais, busca real de partida (no Lobby o convite, o aviso, a tela de busca, MINIMIZE e a barra de status foram testados com eventos simulados pelo servidor de teste e cliques reais).

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Organização da Tela (HUD)]] · [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos]] · [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida]]
