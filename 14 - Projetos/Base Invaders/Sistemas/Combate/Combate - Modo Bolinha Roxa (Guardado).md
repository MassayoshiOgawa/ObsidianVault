---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-14
atualizado: 2026-12-14
resumo: Onde está e como religar a mira da bolinha roxa (mira livre, clique para atirar), guardada sem uso desde D-171
tags: [roblox, sistema, base-invaders]
---
# Combate - Modo Bolinha Roxa (Guardado)

> **Guardado, sem uso.** O usuário pediu (2026-12-14, D-171) que a mira da bolinha roxa **não fosse apagada**: talvez volte em um "modo especial". Hoje o jogo usa o círculo branco que atira sozinho. Para religar a bolinha **basta uma linha**.

## Como religar
No Studio, `ReplicatedStorage/Combat/CombatConfig`: trocar `Config.AimMode = "Circle"` por `Config.AimMode = "Dot"`. Nada mais precisa mudar. (Para um modo especial só para alguns jogadores ou partidas: ler `Config.AimMode` de um atributo; hoje é um valor fixo do módulo.)

## O que volta com `"Dot"`
- A **bolinha roxa** (`Hud.dot`, `setDot`): é o ponto onde o tiro realmente vai, vista pela câmera final (cor `Config.Aim.DotColor`, tamanho `DotSize`, `ShowDot`).
- A **mira livre**: a arma acompanha o giro da câmera com atraso (`Aim.FollowRatio`, `VerticalFollowRatio`, `MaxFollowSpeed`) e a mira por ADS; no `"Circle"` o `AimSystem` mantém a mira zerada (`centered()`).
- **Atirar com o clique** (ou botão FIRE no celular), `Config.FireMode` "Manual" ou "Auto" (o "Auto" antigo da D-134: a bolinha parada num inimigo por `AutoFireDelay` segundos).
- O botão FIRE do celular volta a aparecer (no círculo ele fica escondido).

## Onde está o código (tudo ainda no jogo)
| Peça | Onde |
|---|---|
| Interruptor | `CombatConfig.AimMode` |
| Desenho da bolinha | `Combat/Lib/Hud` (`self.dot`, `setDot`); o círculo é `setCircle` |
| Cálculo do ponto de tiro (mira livre, ADS, recuo) | `Combat/Lib/AimSystem` |
| Raio da bolinha (`dotResult`), tiro pelo clique, `FireMode` | `StarterPlayerScripts/CombatClient` (`step`, `tryFire`, entrada `Fire`) |
| Sistema ANTIGO de armas (círculo por cobertura, 1,5 s) | `ServerStorage/CombatTools/OldWeaponSystem_Backup` (`WeaponClient`, `WeaponServer`, `WeaponModels`, `WeaponConfig_Old`) |

Regras de guarda: **não apagar** nenhuma dessas peças; no modo `"Dot"` o remoto `Fire` não manda o 3º argumento (a parte do corpo) e o servidor atira ao longo da direção do cliente como antes de D-171.
Ver [[Sistema - Combate em Primeira Pessoa]] e a decisão D-171.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
