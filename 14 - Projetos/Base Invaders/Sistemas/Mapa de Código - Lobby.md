---
tipo: referência
status: ativo
verificacao: lido do Studio do lobby em 2026-12-12
criado: 2026-12-12
atualizado: 2026-12-12
resumo: Scripts e objetos do place do lobby (placeId 104096778273519): LobbyGui, LobbyBackground, LobbyUIConfig, LobbyUIController
tags: [roblox, referencia, base-invaders]
---
# Mapa de Código - Lobby

Place do lobby: **placeId 104096778273519** (mesma experiência das ilhas, universeId 10784126123). Nota do sistema: [[14 - Projetos/Base Invaders/Sistemas/Sistema - Lobby (Tela Inicial)]].

| Caminho | Tipo | Onde roda | O que faz |
|---|---|---|---|
| `StarterGui/LobbyBackground` | ScreenGui | Cliente | Fundo 10,10,10 em tela cheia (`ScreenInsets None`, DisplayOrder 49) |
| `StarterGui/LobbyGui` | ScreenGui | Cliente | A tela do lobby (`CoreUISafeInsets`, DisplayOrder 50); atributo `ForcePhone` liga o layout de celular para teste |
| `LobbyGui/Canvas` | Frame | Cliente | Tela única de 1672x941 com `UIAspectRatioConstraint`; filhos: `Diamond`, `Grid`, `TopBar` (com `Logo`), `HazardStrip`, `Coin`, `Coins`, `Divider`, `PlayerName`, `Avatar`, `AttackButton`, `BuildButton`, `LoadoutButton`, `RankedButton`, `PartyPanel`, `OnlinePanel`, `PhoneTabs`, `StatusBar` |
| `Canvas/<X>Button` | Frame | Cliente | Botão inclinado: `Shadow` (parado), `Content` (`Body`/`Border` + textos, é o que se move) e `Hit` (TextButton invisível que recebe o mouse e o toque); atributo `Slant` |
| `LobbyGui/LobbyUIConfig` | ModuleScript | Cliente | **Só valores**: tela de projeto, layout de celular, hover, entrada, listras, diamante |
| `LobbyGui/LobbyUIController` | LocalScript | Cliente | Só aparência e movimento: nome e foto do jogador, hover e toque, entrada, abas do celular, barra de rolagem, listras andando, diamante flutuando. **Nenhuma função de jogo** |

**Atenção:** o place do lobby foi criado como **cópia do place das ilhas** (Publish As), então ainda contém o mapa, os scripts de construção, armas e saves, `BuildGui` e `SaveGui`. Nada disso foi mexido.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
