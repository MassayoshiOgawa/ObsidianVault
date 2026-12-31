---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-31
atualizado: 2026-12-31
resumo: Catálogo numerado: 10 almofadas, 5 sons de tecido e 15 sons do Loadout para o usuário escolher
tags: [roblox, sistema, base-invaders]
---
# Vitrine - Almofadas e Sons do Loadout

## Almofadas (`Workspace/VitrineAlmofadas`)
**Modelos antigos, redondos, já trocados (ver a seção de D-327):** 1 CLASSIC, 2 CREAM, 3 PINWHEEL, 4 BOLSTERS, 5 TASSELS, 6 STRIPES, 7 PLUMP, 8 STITCHED, 9 RUFFLE, 10 PETALS. Todas 4x4 com 0,5 de altura, branco e Pastel brown, 4 gomos e botão no meio. A base escura não faz parte da almofada.

## Sons de cair na almofada (`Workspace/VitrineSonsAlmofada`)
| Nº | Nome | Id |
|---|---|---|
| 1 | CLOTH FLAP A | 9113819689 |
| 2 | CLOTH FLAP B | 9113820124 |
| 3 | SOFT FALL | 9113469292 |
| 4 | DUFFEL BAG | 9114201357 |
| 5 | LEATHER SOFA | 9116257108 |

## Sons do Loadout (`Workspace/VitrineSonsLoadout`)
| Som | Opções (id) | Em uso até a escolha |
|---|---|---|
| Cortina abrindo | 1 (9116580704), 2 (9114153853), 3 (9114156829) | 2 |
| Cortina fechando | 4 (9116570547), 5 (9114153595), 6 (9120370871) | 5 |
| Pegar a arma | 7 (9114701864), 8 (9114350527), 9 (9119111750) | 7 |
| Soltar na maleta | 10 (9113245336), 11 (9113246398), 12 (9119112006) | 10 |
| Trocar de maleta | 13 (9119196598), 14 (9114159981), 15 (9120843779) | 13 |

Ouvir: Play na base, chegar perto da caixa e apertar E (testado nas caixas 1 da almofada e 7 do Loadout). Cortes e volumes estão em `LoadoutConfig.Sounds`; a escolha é `LoadoutConfig.Choice`.

## Almofadas refeitas sem nada redondo (D-327)

Em `Workspace/VitrineAlmofadas`, só caixas, 4 x 4 x 0,5: 1 CLASSIC, 2 QUILTED, 3 FRAMED, 4 STRIPES, 5 CHECKER, 6 ROYAL, 7 STRAPPED, 8 PATCHWORK, 9 MATTRESS, 10 WOODEN TRAY. As antigas estão no backup `Tudo_antes_D324/VitrineAlmofadas_redondas`.

## Escolhidos e no jogo (D-329)

Almofada 9 (MATTRESS), som 5 (LEATHER SOFA) e, no Loadout, os sons 13, 12, 8, 4 e 2 (os da cortina acabam aos poucos).
- **No jogo:** item `Cushion` da SHOP (60 moedas, até 3). `CushionConfig.under` diz se há almofada embaixo dos pés; `FallDamageServer`, `BaseTestServer` e `SoundClient` perguntam a ele na hora do pouso.
- **Testado:** compra, limite, colocar, bloco em cima, salvar e recolocar; queda de mais de 28 studs no centro e na beirada sem dano na partida (canto também) e sem voltar ao spawn no teste da base; fora dela, dano normal; som certo.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas - Planejado]]
