---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-27
atualizado: 2026-12-27
resumo: Medkit da loja (I-120, D-278): pedestal com maleta flutuando que cura 25% na partida
tags: [roblox, sistema, base-invaders]
---
# Sistema - Medkit

## O que o usuário pediu (2026-12-25 e 2026-12-27)
Item posicionável que cura **qualquer um** (atacante ou defensor) que passar por cima: pedestal 4x4 com 1 de altura; maleta de 2 studs voando a 2 studs do chão, sobe e desce 0,25, uma volta a cada 8 s. Vida cheia não coleta; cura 25% da vida total; na construção e no teste da base só exibição; não volta até a partida acabar; o pedestal fica vazio; tiro, mina e torreta não destroem; 350 moedas, máximo 2 por base; aba UTILITIES; visual = modelo 1 da Vitrine, com o ajuste dele.

## Como funciona
- Molde `ReplicatedStorage/Build/Templates/Medkit`: `Pedestal` (colide), `Kit` (sem colisão nem consulta) e `Hitbox` invisível e parada, que reserva o espaço (assim o movimento não atrapalha a construção).
- `ReplicatedStorage/Build/MedkitConfig`: cura, zona de coleta, movimento e o nome do som.
- `ServerScriptService/MedkitServer`: confere a cada 0,1 s; só com `MatchPlaying`. Some a maleta (atributo `Collected`) e cura. Volta quando `MatchPlaying` muda.
- `StarterPlayerScripts/MedkitClient`: só a imagem (flutuar e girar), calculada a cada quadro a partir do pedestal.
- Loja: `ShopConfig` (`Medkit`, 350, até 2). `BuildConfig`: item em Utilities e `BaseLimits.Medkit = 2`.
- Cópias de antes: `ServerStorage/OldTemplates_Backup/Scripts_antes_D278`.

## Eu escolhi (o usuário não disse)
Um sobe e desce a cada 4 s; zona de coleta = os 4x4 do pedestal até 7,5 studs de altura; a cura é na hora.

## Testado no Studio (2026-12-27, 1 jogador)
Limite 2 e recusa do 3º; escondido sem compra; colar, apagar, desfazer, refazer, mover, girar e recarregar a base; na construção e no teste da base não coleta; na partida: vida cheia não, 50 vira 75, 90 vira 100, parado em cima e ferido depois coleta; sobe no pedestal andando; o pedestal segura o tiro (e a maleta também, desde a D-280); clique real para colocar, com fantasma e marcação de apagar sem a caixa invisível aparecer; volta no fim; cartão da loja no PC e catálogo no PC e no Galaxy A16 simulado.

**Não testado:** celular de verdade; 2 jogadores (atacante coletando); partida completa com revanche; compra real na loja.

## Falta
Som de coleta: **definido** (D-286), o candidato 10, de bandagem (conjunto `MedkitPickup`). Regra do usuário: no máximo 1 s, com o volume descendo no fim. Os candidatos 18, 19 e 20 estão em `SavedModels/Sounds`; os outros foram apagados na limpeza da Vitrine (D-287), mas os ids dos 20 continuam nas tabelas desta nota.

Mina e torreta: conferido no código (a mina só destrói itens de vidro, a torreta só a lâmpada); não testado com explosão de verdade. Atenção: o `SoundKit` limita o volume a 3; os candidatos baixos (3, 5, 9, 11 a 16) precisam de um reforço (`AudioFader`) se forem escolhidos, senão soam mais fracos na partida do que na Vitrine.

## Os 10 candidatos (Biblioteca licenciada Pro Sound Effects, escolhidos sem ouvir)
| Nº | Placa | Id | Trecho (s) |
|---|---|---|---|
| 1 | Power Up A | 9117885276 | 0 a 0,95 |
| 2 | Power Up B | 9117886786 | 0,03 a 0,95 |
| 3 | Power Up C | 9117887138 | 0,29 a 1,29 |
| 4 | Magic Pulse B | 9116393976 | 0,03 a 1,0 |
| 5 | Magic Chimes B | 9116394876 | 0,03 a 1,03 |
| 6 | Sparkle Ding | 9126073001 | 0,1 a 0,7 |
| 7 | Sparkle Ping | 9126076030 | 0 a 0,55 |
| 8 | Magic Pulse | 9116393765 | 0,13 a 1,08 |
| 9 | Shimmer Whoosh | 9125646918 | 0,35 a 1,35 |
| 10 | Bandage Rip | 9113828720 | 0,15 a 0,55 |

## Tiro (D-280, substitui o que a D-278 dizia)

A maleta agora **para o tiro** enquanto não foi coletada: peça invisível `ShotBlock` (2,2 x 1,9 x 2,2) no molde, com o atributo `BlocksShots`; o `MedkitServer` desliga ao coletar e religa no fim. Como a maleta gira (3 x 1,5) e o volume é parado, a área que segura o tiro é uma média. Continua indestrutível. Testado no Play: com raio, meio para; coleta de verdade (50 vira 75) deixa o tiro passar e o fim da partida volta a parar.

## Os candidatos 11 a 20 (D-284)

Saíram da Vitrine em 2026-12-27 (D-287). Com o id e o trecho dá para refazer qualquer um.

| Nº | Nome | Id | Trecho (s) |
|---|---|---|---|
| 11 | Magic Glow 3 | 9116394756 | 0,02 a 1,02 |
| 12 | Magic Glow 4 | 9116395089 | 0 a 1,0 |
| 13 | Magic Glow 5 | 9116395085 | 0,21 a 1,21 |
| 14 | Magic Glow 6 | 9116395179 | 0,02 a 1,02 |
| 15 | Magic Glow 7 | 9116395424 | 0,01 a 1,01 |
| 16 | Bell Tree A | 9119447936 | 0,39 a 1,39 |
| 17 | Bell Tree B | 9119448154 | 1,85 a 2,85 |
| 18 | Soft Chime A | 9114301515 | 0,15 a 0,90 |
| 19 | Soft Chime B | 9114302200 | 0,14 a 1,14 |
| 20 | Soft Chime C | 9114302474 | 0,14 a 0,92 |

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
