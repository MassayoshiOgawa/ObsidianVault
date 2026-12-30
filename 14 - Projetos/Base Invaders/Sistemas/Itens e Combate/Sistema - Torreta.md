---
tipo: sistema
status: implementado
verificacao: parcial (testado por mim no Play, PC, com o jogador e medições; visual, celular e o usuário ainda não)
criado: 2026-12-11
atualizado: 2026-12-23
resumo: Torreta minigun (TripodTurret): gira 360° em 7 s, trava no atacante, espera 1,5 s, 34 de dano por segundo (D-061)
tags: [roblox, sistema, torreta, base-invaders]
---
# Sistema · Torreta minigun · Base Invaders

Passo da Fase 2 do [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]]. Decisão: D-061. Item `TripodTurret` (categoria Hostile, grade 4, `Oriented`) do sistema de [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]].

## O que o usuário pediu (2026-12-11)
- Depois de colocada, **gira 360° sem parar**; uma volta leva **cerca de 7 s**.
- Ao **olhar para um jogador**, para de girar, olha para ele e **dá vários tiros**.
- Um **atacante** que ficar **3 s** no raio de tiro **morre**; o dano e a cadência foram calculados por mim.
- Ao localizar, **espera 1,5 s** para começar a atirar.
- Sons (I-034) e variações de ângulo fixo (I-035) ficam como ideias futuras.

## Como funciona
- `TurretServer` (Script) cuida de todo item `TripodTurret` em `PlacedItems`. As peças do tripé (`Hub`, pernas, pés) ficam paradas; o resto gira em torno do `Hub`, soldado num corpo só (D-249).
- **Procurando:** gira 51,4° por segundo. Cada jogador que **não** seja defensor (dono ou `Role = "Defender"`, via `MineBlast.isDefender`) e esteja a até 80 studs, com linha de visão livre e dentro de um **cone de ±10°** à frente do cano, vira o alvo.
- **Travada:** para de girar, vira até o alvo (240°/s) e, **1,5 s depois**, atira **10 tiros por segundo**, **3,4 de dano** cada (34 por segundo: vida 100 morre em 2,94 s). O tiro é um raycast da boca do cano (`Hub` + (0, 1,3, -2)) até o jogador, com um **traçador** dourado de 0,06 s. Se algo bloqueia, o tiro não fere.
- **Perde o alvo** se ficar sem linha de visão ou fora do alcance por 1 s; aí volta a girar.
- **Vidro não bloqueia** a visão nem o tiro (e não quebra). Blocos, portas e outras peças sólidas bloqueiam. Os corpos dos jogadores não bloqueiam.
- Valores em `ReplicatedStorage/Build/TurretConfig`.

## Testes (por mim, Play)
Giro 51,3°/s (esperado 51,4) · **dono** parado 9 s na frente: 0 de dano · **atacante** morreu 2,99 s depois do primeiro dano (travou, esperou 1,5 s e rajou) · atrás de **parede sólida** por 10 s: 0 de dano · atrás de **vidro**: morreu · console sem erros.

## Não dito (escolhas minhas, confirmar)
Alcance 80; cone de ±10°; perde o alvo em 1 s; o cano **só gira na horizontal** (não inclina para cima nem para baixo); sem espalhamento nos tiros; sem som, sem faíscas, sem munição nem superaquecimento (tiro infinito); o dono e os defensores nunca são atingidos; **só mira jogadores** (não derruba bloco nem mina); uma torreta não vê a outra; vários atacantes: pega o primeiro que achar.

## Interruptor de teste (D-067)
O dono conta como defensor, então sozinho no Studio a torreta o ignora. O atributo **`TestOwnerIsAttacker`** em `ReplicatedStorage` (hoje **ligado**) faz o dono contar como atacante na torreta, na mina e no arame (`MineBlast.isDefender`). Teste com ele ligado: a torreta travou no dono e ele morreu 3 s depois do primeiro dano. **Desligue antes de jogar de verdade.**

## Pendências
Aprovar os sons (D-242), variação de ângulo fixo (I-035), inclinar o cano, muzzle flash, limite por jogador (P-017), teste no celular, visual conferido pelo usuário. Ao colocar, a grade é de 4 em X e Z (ex.: x -126 funcionou, -128 não).

## Vidro não deixa a torreta atirar (D-236)

Usuário disse: a torreta continua mirando em quem está atrás do vidro, mas só atira quando a visão não passa por um bloco sólido; vidro não vale como vão para o tiro.
Como funciona: `seeThrough(inst, solidGlass)` e `blocker(..., breakLamps, solidGlass)`; `step` exige `blocker(muzzle, alvo, corpos, false, true) == nil` para disparar e `fire` usa `blocker(..., true, true)`. Testado no Play: com um vidro entre a torreta e o alvo o alvo não perdeu vida em 11 s; ao tirar o vidro a vida passou a cair.

## Sons (D-242)

Os sons pedidos em I-034 estão feitos (D-242): giro em laço só em teste e partida e sem alvo, aviso curto ao travar e um de 5 sons de tiro por disparo, sem repetir o anterior. Ids, volumes e distâncias em `ReplicatedStorage/Build/TurretConfig.Sounds`; quem toca é `StarterPlayerScripts/TurretSoundClient`, lendo os atributos `AimUserId` e `Shots` que o `TurretServer` grava na torreta. Falta o usuário ouvir e aprovar.

2026-12-22 (D-243): o usuário achou o laço do giro curto e pediu pelo menos 5 segundos. O laço agora dura 6,6 s (som 9118047912, de `LoopFrom` 0,1 a `LoopTo` 6,7) e cada torreta começa num ponto sorteado, para duas não baterem juntas. Medido no Play: 6,60 s entre voltas.

2026-12-22 (D-244): o som do giro só toca para quem está perto, num quadrado de 5×5 blocos (20×20 studs) em volta da torreta, até 12 studs de diferença de altura (`TurretConfig.Sounds.Turn.AreaStuds` e `AreaHeight`). Aviso de mira e tiros não mudaram. Testado no Play: toca a 6 studs e para a 15.

## A parte que gira virou um corpo só (D-249, 2026-12-23)

Só desempenho: giro, mira, dano, sons e tempo de travar são os mesmos.
- **Antes:** o servidor movia as 16 peças da arma uma a uma, e cada uma ia pela rede. **Agora:** `weldGun` solda 15 delas na peça `GunBody` (`TurretConfig.GunRootName`), que é a única ancorada. O servidor move só essa. Com 6 torretas a rede caiu de 226 para 65 KB/s.
- **Fixas:** `Hub`, `Leg1` a `Leg3` e `Foot1` a `Foot3`. O atributo `GunRel` guarda a posição da arma em relação ao `Hub`.
- **Torreta movida ou girada pelo menu de construção:** a arma acompanha o `Hub` na hora (antes continuava girando no lugar antigo).
- **Trocar o molde:** manter os nomes acima; peça nova que deva girar entra sozinha na solda.
- **Testado:** 5 tiros derrubam, some inteira, mata o atacante, mover, girar, desfazer e refazer.
