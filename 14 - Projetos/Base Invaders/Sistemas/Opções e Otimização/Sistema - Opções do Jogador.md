---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-17
atualizado: 2027-01-01
resumo: Opções do jogador na aba Settings: Optimization e MobileBuild (Legacy/Default); PlayerSettings, PlayerSettingsServer, construção no celular com CONFIRM (D-212).
tags: [roblox, sistema, base-invaders]
---
# Sistema - Opções do Jogador

## Pedido do usuário (2026-12-17)
Nas Settings, uma linha "sistema de construção no celular" que só aparece no celular: texto à esquerda e, no meio, **Legacy** (o atual) ou **Default** (o novo), com duas setinhas, uma em cada canto. No Default há um botão **CONFIRMAR** junto do botão ROTATE (quadrado): o jogador toca quantas vezes quiser para posicionar o bloco e confirma para colocar de verdade.

## Como é
- `ReplicatedStorage/Settings/PlayerSettings` (ModuleScript): define cada opção (nome, padrão, valores). `Optimization` (true/false, padrão true) e `MobileBuild` ("Legacy"/"Default", padrão **Default**). Funções `valid`, `get(player, nome)`, `step(player, nome, direção)`. Opção nova = uma linha em `Defs` + uma linha na UI.
- Valor = atributo do jogador `Setting<Nome>`. O cliente muda o atributo na hora e avisa o servidor (`ReplicatedStorage/Settings/SetSetting`).
- `ServerScriptService/PlayerSettingsServer`: valida (só opções e valores conhecidos), grava o atributo e salva no DataStore `PlayerSettings_v1` (chave = userId) **só fora do Studio**, 5 s depois da última mudança e ao sair. No Studio as opções vivem só na sessão (nada real é lido nem escrito). Nunca grava antes de ler.
- UI em elementos (D-204): `StarterGui/MenuWindowGui/.../Pages/Inner/Settings/SettingsBody/Block4` com `OptionRow1` (otimização) e `OptionRow2` (celular); cada linha tem `Label` e `Selector` (`ArrowL`, `Value`, `ArrowR`). `SettingsClient` liga as setas. A linha do celular só aparece com `UserInputService.TouchEnabled`. O bloco some junto com a tela "Leave the base?".
- Construção no celular: `BuildClient` lê `MobileBuild`. **Legacy**: tocar de novo no bloco (ou nele mesmo) coloca. **Default**: cada toque só move o bloco fantasma (fica vermelho se não cabe) e o botão `BuildGui/ConfirmButton` coloca. O botão fica à esquerda do ROTATE (posição feita no `BuildGuiController`, tamanho 76) e acende em amarelo quando há um bloco esperando.

## Testado (Play, 2026-12-17)
Settings mostra a linha da otimização (ON); a seta direita desliga (cliente e servidor viram false e o otimizador para). **Não testado:** a linha do celular e o CONFIRM em tela de toque de verdade; o salvamento no DataStore (só existe fora do Studio).

## Não dito (perguntas)
Se o padrão do celular deve ser Default; o texto da linha ("PHONE BUILDING", inglês, escolhido por mim).

No código o comentário diz D-207 (o pacote do dia); a decisão é a D-212.

## Personalização dos botões no celular (D-245, I-101)

- **Onde:** Settings, botão `CUSTOMIZE BUTTONS` (`Block6`, só em tela de toque). Tela: `StarterGui/HudEditorGui`; código: `HudEditorClient`; dados e geometria: `ReplicatedStorage/UI/HudLayout`; salvar: `HudLayoutServer` (remoto `Settings/SaveHudLayout`, DataStore `HudLayouts_v1`; no Studio, `Studio_HudLayouts_v1`).
- **Uso:** o fundo escurece (60%) e aparecem cópias dos botões. Tocar seleciona, arrastar o meio move, os 4 quadradinhos dos cantos esticam. `CIRCLE` mantém a proporção; `RECTANGLE` estica nos dois sentidos; `SIZE` aumenta e diminui sem mudar a proporção. `LAYOUT 1/2`, `RESET TO DEFAULT` (layout da tela), `SAVE`, `EXIT` (avisa `NOT SAVED!`). A barra some ao arrastar e com `HIDE THIS BAR`, para usar também o topo da tela.
- **Categorias:** construção = ROTATE e CONFIRM; combate = PISTOL, RIFLE, UNEQUIP, RELOAD e AIM (FIRE só se `AimMode` deixar de ser `Circle`). O botão WEAPON/SWITCH da fase de construção usa o lugar do PISTOL.
- **Dados:** centro em fração da tela e tamanho em fração da altura; só os botões mudados são guardados, os outros seguem o padrão do código. O servidor só aceita nomes conhecidos e números dentro dos limites, e nunca grava antes de ter lido.
- **Botão novo no celular:** pôr o nome em `HudLayout.Names` e, no código que o posiciona, chamar `HudLayout.setDefault` e `HudLayout.apply` e refazer o layout em `HudLayout.Changed`.
- **Testado (Play, mouse, 1920×1080):** abrir, mover, esticar, círculo, slider, 2 layouts, salvar, recarregar, voltar ao padrão e os botões reais no lugar escolhido. **Não testado:** toque num celular de verdade e telas pequenas.
- **Falta de I-101:** definir as teclas no PC.

## Também no lobby (D-342)

O lobby abre as mesmas opções pelo botão SETTINGS, menos voltar ao lobby, hora do dia e sair da base: [[Sistema - Menu no Lobby (SETTINGS)]].

## Botões do celular (D-383)

O padrão de todos é a posição montada pelo usuário (`HudLayout`). O editor não tem mais LAYOUT 1 e 2 e ganhou a seta que recolhe o painel. No PC, com o painel de construir aberto, START MATCH desliza para a esquerda dele; clicar guarda a ferramenta (visto no Studio).

Relacionados: [[Sistema - Otimização Automática]], [[Mapa de Código - Opções e Otimização]]
