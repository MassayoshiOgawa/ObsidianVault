---
tipo: referência
status: ativo
verificacao: n/a
criado: 2026-12-18
atualizado: 2026-12-25
resumo: Parte de Mapa de Código - HUD e Partida: Chegada do lobby e volta (place das ilhas, D-102 a D-109)
tags: [roblox, referencia, base-invaders]
---
# Mapa de Código - HUD e Partida - Lobby e Fila

Parte de [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida]] (separada em 2026-12-18 para a nota principal não passar de 16 KB).

## Chegada do lobby e volta (place das ilhas, D-102 a D-109)
Linhas da tabela para o `vault conferir-studio` achar cada script (o fluxo completo está em [[14 - Projetos/Base Invaders/Sistemas/Lobby/Mapa de Código - Lobby]], seção "Volta ao lobby e base da party").

| Caminho no Studio | Tipo | Roda em | O que faz | Detalhe |
|---|---|---|---|---|
| `ReplicatedFirst/LoadingScreen` | LocalScript | Cliente | Quem chega do lobby (BUILD BASE) fica com a mesma tela de loading até a base ficar pronta; quem entra direto não vê (D-102, D-103, D-107) | [[14 - Projetos/Base Invaders/Sistemas/Lobby/Sistema - Lobby (Tela Inicial)]] |
| `ReplicatedFirst/LoadingScreenUI` | ModuleScript | Cliente | Desenha a tela de loading; desde a D-275 está em Scale com constraint e mede a tela sozinha. A cópia do lobby (`ReplicatedStorage/LoadingScreenUI`) ficou como era: igual no PC, no celular a faixa e a barra são mais grossas lá | idem |
| `ServerScriptService/BaseParty` | Script | Servidor | Dono da base de cada jogador: atributo `BaseOwnerId` = líder da party, vindo do `TeleportData` (D-108) | idem |
| `ServerScriptService/SettingsServer` | Script | Servidor | BACK TO LOBBY: o líder (ou quem constrói sozinho) leva todos da base; o membro vai só; remotos em `ReplicatedStorage/SettingsRemotes` (D-109) | idem |
| `ReplicatedStorage/SettingsConfig` | ModuleScript | Ambos | Só valores do BACK TO LOBBY (id do place do lobby) | idem |
| `StarterPlayer/StarterPlayerScripts/SettingsClient` | LocalScript | Cliente | Aba SETTINGS do menu (D-121): BACK TO LOBBY com confirmação e DAY/NIGHT só de teste (luz só nesta tela); CUSTOMIZE BUTTONS no celular e RESET SHOP ITEMS só do criador (D-245) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Organização da Tela (HUD)]] |
