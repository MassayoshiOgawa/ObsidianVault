---
tipo: referência
status: ativo
verificacao: n/a
criado: 2026-12-30
atualizado: 2027-01-01
resumo: Scripts das animações da interface, nos dois lugares (D-299)
tags: [roblox, referencia, base-invaders]
---
# Mapa de Código - Interface

Área criada em 2026-12-30 (D-299). Nota do sistema: [[Sistema - Animações da Interface]]. O visual (`Retro`) está em [[Mapa de Código - HUD e Partida]] e no [[Mapa de Código - Lobby]].

## Scripts
| Caminho | Tipo | Onde roda | O que faz | Nota |
|---|---|---|---|---|
| `ReplicatedStorage/UI/UiMotion` | ModuleScript |  | Animações de botões e telas pelos atributos Motion (D-299); no lobby é ReplicatedStorage/UiMotion, cópia igual; `pop` pode ser mudo (D-340) | [[14 - Projetos/Base Invaders/Sistemas/Interface/Sistema - Animações da Interface]] |
| `ReplicatedStorage/UiMotion` | ModuleScript |  | Lobby: cópia igual ao ReplicatedStorage/UI/UiMotion | [[14 - Projetos/Base Invaders/Sistemas/Interface/Sistema - Animações da Interface]] |
| `StarterPlayer/StarterPlayerScripts/UiMotionClient` | LocalScript |  | Liga o UiMotion; o mesmo script nos dois lugares | [[14 - Projetos/Base Invaders/Sistemas/Interface/Sistema - Animações da Interface]] |
| `StarterGui/LobbyGui/SearchView` | ModuleScript |  | Lobby: barra que pulsa, segundos, trapézio com a luz e estimativa de uma busca (D-300) | [[14 - Projetos/Base Invaders/Sistemas/Interface/Sistema - Animações da Interface]] |
| `ServerScriptService/SearchWaits` | ModuleScript |  | Lobby: guarda as últimas 21 esperas reais e publica a do meio em SearchEstimate (D-300) | [[14 - Projetos/Base Invaders/Sistemas/Interface/Sistema - Animações da Interface]] |
| `ReplicatedStorage/Settings/Keybinds` | ModuleScript | Cliente | Todas as teclas do PC: lista de ações, padrões, conflitos, on/isDown/label (D-305) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Teclas Personalizáveis]] |
| `StarterPlayer/StarterPlayerScripts/KeybindMenu` | LocalScript | Cliente | Tela CUSTOMIZE KEYBINDS da aba SETTINGS (D-305) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Teclas Personalizáveis]] |
| `ServerScriptService/KeybindServer` | Script | Servidor | Confere e grava as teclas de cada jogador (Keybinds_v1) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Teclas Personalizáveis]] |
| `ServerScriptService/CodeServer` | Script | Servidor | Códigos de resgate: lista, uma vez por conta, Codes_v1 (D-306) | [[14 - Projetos/Base Invaders/Sistemas/Lobby/Sistema - Party de 4 e Códigos de Resgate]] |
| `StarterPlayer/StarterPlayerScripts/RedeemClient` | LocalScript | Cliente | Bloco REDEEM CODE, último das SETTINGS (D-306) | [[14 - Projetos/Base Invaders/Sistemas/Lobby/Sistema - Party de 4 e Códigos de Resgate]] |
| `ReplicatedStorage/UI/StartIcons` | ModuleScript |  | Os 5 desenhos novos do START MATCH, para escolha (D-356) | [[14 - Projetos/Base Invaders/Sistemas/Lobby/Sistema - Fundo do Lobby]] |
| `Workspace/VitrineStartMatch/StartStands` | Script |  | Pedestais da Vitrine que experimentam o START MATCH novo (D-356) | [[14 - Projetos/Base Invaders/Sistemas/Lobby/Sistema - Fundo do Lobby]] |

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas - Planejado]]
