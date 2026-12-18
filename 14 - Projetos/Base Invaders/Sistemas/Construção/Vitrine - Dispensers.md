---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-18
atualizado: 2026-12-18
resumo: Os 10 desenhos candidatos do Dispenser na Vitrine (D-232); o 1 é o molde oficial
tags: [roblox, sistema, base-invaders]
---
# Vitrine - Dispensers

Onde: `Workspace/VitrineDispensers` (pasta), uma fila de 10 modelos em cima da Vitrine de Modelos (x = 262,5; z de -158,5 a -68,5, de 10 em 10), cada um com placa de número e nome na frente. A frente do dispenser (o buraco) aponta para -X (para quem vem do lado do spawn da Vitrine). Só visual: sem scripts. Construídos por `ServerStorage/_DispenserLib` (estilos 1 a 10), todos com 0 z-fighting exato e 0 "quase" (conferido pelo detector).

O modelo que o usuário fez (`Workspace/Dispenser`, com `bloco`, `buraco` e a peça vermelha da linha) ficou como estava.

| Nº | Estilo | Descrição |
|---|---|---|
| 1 | Industrial | Grafite com moldura de metal, cantos amarelos, anel amarelo, listras amarelas nas laterais. Foi o molde oficial até D-233 (backup em OldTemplates_Backup). |
| 2 | Stone Brick | Pedra velha de castelo com musgo, anel de ferro, verga e soleira de pedra clara. |
| 3 | Wooden Crate | Caixote de madeira com cintas de ferro e boca de latão. |
| 4 | Cyber | Casca escura com linhas neon ciano, anel neon e luz magenta. |
| 5 | Military | Vermelho militar, anel branco, tiras de perigo amarelo e preto em cima, marca de alerta branca nas laterais. |
| 6 | Steampunk | Cobre e latão, cano com flanges, medidor de pressão com ponteiro, rebites. |
| 7 | Skull | Caveira de osso: duas órbitas com brilho laranja, a boca é o buraco, dentes embaixo. |
| 8 | Ice | Gelo azul com neve nos cantos, cristais nas laterais e pingentes de gelo em cima do buraco. |
| 9 | Obsidian | Vidro vulcânico preto, anel e runas roxos neon, cristais nos cantos. |
| 10 | Eye | Um olho vigilante: globo branco, íris vermelha, sobrancelhas pesadas e aletas de resfriamento em cima. |

Escolha do usuário (2026-12-18): o 2 é o molde oficial; o 8 está guardado em SavedModels/Dispensers para a variação de lentidão; o 4 (Cyber) ele achou muito ruim (regra: nada futurista, ver [[Estilo dos Modelos da Vitrine (Nada Futurista)]]). Trocar o molde oficial: backup do atual em `ServerStorage/OldTemplates_Backup` (nunca apagar), manter as peças `bloco`, `buraco` e `Lens` (o `DispenserServer` usa esses nomes) e `Footprint` 2x2x2 no `BuildConfig`.

Relacionados: [[Sistema - Dispenser]], [[Vitrine - Modelos Candidatos]]
