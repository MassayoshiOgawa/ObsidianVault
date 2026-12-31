---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-30
atualizado: 2026-12-30
resumo: CUSTOMIZE KEYBINDS (só PC): módulo Keybinds, tela na aba SETTINGS, conflitos por cor e gravação (D-305)
tags: [roblox, sistema, base-invaders]
---
# Sistema - Teclas Personalizáveis

## Como funciona
- **Uma porta só:** `ReplicatedStorage/Settings/Keybinds`. Nenhum script lê tecla direto: usa `Keybinds.on(ação, função)`, `isDown`, `label` (nome da tecla para textos) e o sinal `Changed`. Ação nova = uma linha na lista de seções do módulo e um `Keybinds.on`.
- **Padrões:** fuzil E, pistola Q, recarregar R, mirar botão direito, ferramentas 1 a 4, girar R, desfazer Ctrl+Z, refazer Ctrl+Y, usar E, trancar porta F, soltar o mouse Z, troca rápida sem tecla.
- **Tela:** aba SETTINGS, `SettingsBody/Block10` (botão), `KeysHead` e `KeysList` (linhas `Row_<ação>` e avisos `Warn_<ação>`). Some no celular.
- **Conflito:** só conta entre ações que podem acontecer juntas; uma cor por grupo; é permitido.
- **E do fuzil e das portas:** com aviso de porta ou câmera na tela, o aviso ganha e a arma não sai.
- **Gravação:** atributo `Keybinds` do jogador, remoto `SaveKeybinds`, `KeybindServer` (DataStore `Keybinds_v1`, grava 3 s depois da última mudança e ao sair). O servidor recusa ação ou tecla desconhecida.
- **Shift:** usado em alguma ação, desliga o Shift Lock do Roblox. Esc e a tecla Windows não podem ser escolhidas.

## Testado no Studio (só memória, 2026-12-30)
Tela, conflitos, uma e duas teclas, roda e botões do mouse, limpar, voltar ao padrão, recusa no servidor, fuzil e pistola, ferramentas, portas, câmeras, desfazer e refazer, mirar com T, soltar o mouse com M, teclas de volta depois de entrar de novo. **Não testado:** texto do fuzil no tutorial com tecla trocada; lugar publicado.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas - Planejado]]
