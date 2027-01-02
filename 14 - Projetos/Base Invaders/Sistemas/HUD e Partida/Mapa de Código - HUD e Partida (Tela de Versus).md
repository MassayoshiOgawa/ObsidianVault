---
tipo: referência
status: ativo
verificacao: n/a
criado: 2027-01-01
atualizado: 2027-01-01
resumo: Parte de Mapa de Código - HUD e Partida: scripts da tela de versus (D-349)
tags: [roblox, referencia, base-invaders]
---
# Mapa de Código - HUD e Partida (Tela de Versus)

Parte de [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida]] (separada em 2027-01-01 para a nota principal não passar de 16 KB).

## Scripts da tela de versus (D-349)

| Caminho no Studio | Tipo | Roda em | O que faz | Detalhe |
|---|---|---|---|---|
| `ReplicatedStorage/Versus/VersusConfig` | ModuleScript | Ambos | Números da tela de versus: tempos, câmera, lugares dos nomes | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Tela de Versus]] |
| `ReplicatedStorage/Versus/VersusPoses` | ModuleScript | Cliente | As 4 poses, escritas pelo VersusPoseExport | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Tela de Versus]] |
| `ReplicatedStorage/Versus/VersusScene` | ModuleScript | Cliente | Bonecos nos ViewportFrames: borda macia, branco, respiração | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Tela de Versus]] |
| `ReplicatedStorage/Versus/VersusScreen` | ModuleScript | Cliente | Toca a tela de versus do começo ao fim | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Tela de Versus]] |
| `ServerScriptService/VersusServer` | ModuleScript | Servidor | Quem aparece, quando mostrar e a espera até a partida | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Tela de Versus]] |
| `StarterPlayer/StarterPlayerScripts/VersusClient` | LocalScript | Cliente | Recebe o remoto Versus/Show; botão do versus e suportes de som da Vitrine | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Tela de Versus]] |
| `ServerStorage/VersusPoseExport` | ModuleScript | Edição | Lê as poses da Vitrine e escreve o VersusPoses | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Tela de Versus]] |

## Mudanças de D-388

- `VersusClient` sem os botões da Vitrine; `VersusConfig.Cards` com as posições dos nomes movidas pelo usuário. `WeaponTrialServer` (área Combate) sai cedo sem `VitrineArmas`.
