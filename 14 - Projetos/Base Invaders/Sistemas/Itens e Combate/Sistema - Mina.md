---
tipo: sistema
status: implementado
verificacao: parcial (testado por mim no Play, PC, com o jogador e medições; visual, som, celular e o usuário ainda não)
criado: 2026-12-11
atualizado: 2027-01-01
resumo: Mina (Landmine): explode ao pisar, raio 18, dano 50 linear, raycast, quebra vidro, defensores levam 25% (D-059)
tags: [roblox, sistema, mina, explosão, base-invaders]
---
# Sistema · Mina (Landmine) · Base Invaders

Passo da Fase 2 do [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]]. Decisão: D-059. Item `Landmine` (categoria Hostile, grade 2) do sistema de [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]].

## O que o usuário pediu (2026-12-11)
- Explode **ao pisar**; **todos** podem ativar.
- **Defensores e o dono** que pisarem ou forem atingidos levam **75% a menos** de dano.
- **Raio de 18 studs**; a explosão usa **raycast**, para não atravessar blocos e proteções.
- **Dano máximo 50 no centro**, caindo **linear** até a borda.
- **Todo vidro dentro do raio quebra na hora.**
- Qualquer **parte do corpo** dentro do raio (e à vista) leva dano.
- **Não renasce na invasão.**
- Como saber quem é defensor fica para o sistema de times (I-031, passo novo na Fase 3).

## Como funciona
- `MineServer` (Script): para cada modelo com a tag `Landmine` dentro do Workspace, escuta `Touched` em todas as peças; ao ser tocado pelo personagem de um **jogador vivo**, explode uma vez só. O molde em `ReplicatedStorage` é ignorado.
- `MineBlast` (ModuleScript em `ServerScriptService`): `explode(mina, placa)` faz, nesta ordem: (1) explosão **visual** do Roblox sem pressão e sem quebrar juntas; (2) **destrói todo item de vidro** (`Glass`, `GlassSlab`, `GlassRamp`, `GlassStairs`) que encoste na esfera; (3) para cada jogador, raio **da placa + 0,6 stud** até cada parte do corpo dentro do raio (`RespectCanCollide`, ignorando a mina e **todos os corpos**); a parte alcançável **mais próxima** define o dano: `50 x (1 - distância / 18)`; (4) destrói a mina (a vaga do limite por jogador volta).
- **Defensor** = dono da mina (`OwnerUserId`) **ou** jogador com atributo `Role = "Defender"`; leva `x 0,25`. Os times de verdade ainda serão decididos.
- Valores em `ReplicatedStorage/Build/MineConfig` (raio, dano, multiplicador, ids do vidro, altura do raio, raio visual).

## Testes (por mim, Play)
Dono a 8 studs: 6,93 (25% de 27,7) · atacante a 8 studs: 27,71 · a 17 studs: 2,78 · a 20 studs (fora): nenhum · atrás de parede sólida: nenhum · parede sem colisão: dano · jogador com `Role = Defender` (não dono): 6,93 · **pisar de verdade**: os 2 vidros do raio (11 e 15 studs) quebraram, a mina sumiu, o dono levou ~11 de dano. Console sem erros.

## Não dito (escolhas minhas, confirmar)
Vidro quebra **antes** dos raios, então nunca protege; sem empurrão (knockback); explosão visual padrão do Roblox (raio visual 10), **sem som** nem partículas próprias; a mina **não destrói** blocos que não sejam vidro (o bloco quebrável virá depois, D-053); **uma mina não aciona outra**; a mina não tem aviso ao pisar (sem clique nem atraso); sem aviso de morte nem crédito de quem causou o dano. Quem é "defensor" por atributo `Role` ainda é provisório (I-031).

O usuário aprovou a explosão simples por ora (2026-12-11); o VFX melhor com nuvem de fumaça é a ideia I-032.

## Pendências
Visual e som da explosão, atraso ao pisar (se o usuário quiser), mina visível ou escondida para o atacante, limite por jogador (P-017), teste no celular, times (I-031), o que acontece com a mina fora da invasão (Fase 4).

## Tiro, desativar e vida (D-205, D-206)

**Pedido do usuário (2026-12-17) e feito:**
- Mina: um tiro a faz explodir; só atacantes podem atirar nela (D-360; antes, qualquer jogador). Para começar a atirar o ponto central da mira tem de ficar na mina por 3 s: círculo e ponto fecham e vão suavemente de branco a vermelho (`Hud:setLock`); ao tirar, volta a branco em 0,5 s. Desativada: ao ser destruída a tiro não explode nem fere, só some.
- Prompt de ligar/desligar (tecla E): para todos os jogadores, cooldown de 1 s, sem ver através de parede (RequiresLineOfSight; o prompt fica num `Attachment` `PromptPoint` 0,9 stud acima da placa para o corpo da mina não escondê-lo). Atributo `Disabled` na mina; o `StatusLED` fica cinza. Mina desativada não explode ao pisar. Só vale com `TrapsLive`.
- Torreta: 5 tiros (rifle ou pistola igual), sem os 3 s: o círculo a puxa como a um inimigo (ponto de mira = peça `Hub`). Só atacantes. Efeitos: faíscas por tiro, fumaça a partir do 3º, explosão visual ao cair. Sem barra de vida.
- Bloco quebrável: mesma mira de 3 s; a cada 2 tiros muda o estágio (rachaduras `Cracks` geradas no bloco, atributo `CrackStage`), no 8º tiro quebra com entulho. Só atacantes. O `BreakableBlock` de areia já tinha a cor do conjunto Adobe escolhido; os estágios são rachaduras por cima.
- No teste da base (`BaseTestActive`) o que for destruído volta depois de 4 s; na partida fica destruído.
- Valores em `ReplicatedStorage/Combat/Lib/ShotTargets` (Config). Servidor: `CombatServer.onFire` chama `ShotTargetsServer.hit` quando a bala não acerta corpo.
**Testado no Play:** trava 3 s com cor branco→vermelho→branco; mina explode (dano) e mina desativada some sem dano; prompt E liga/desliga; torreta destruída em 5 tiros automáticos; bloco com estágios 1, 2, 3 nos tiros 2, 4, 6 e quebra no 8º; defensor não atira em torreta nem bloco; console sem erros.
**Limite conhecido:** o servidor não confere os 3 s de mira (só o cliente); alcance e ângulo são conferidos.

## Som e efeito próprios (D-245)

- A instância `Explosion` saiu, porque sempre traz o som padrão do Roblox. O servidor avisa por `Build/Remotes/MineBlast` e o `MineBlastClient` faz o efeito em cada tela: fogo, fumaça, terra, clarão e som.
- Som em 3 camadas (`MineConfig.Sound`): estalo `112627943804905` (enviado por GleonoffG na Creator Store), estrondo grave `9114224354` e terra caindo `9114034463` (os dois da Pro Sound Effects), com tom um pouco diferente a cada vez. São carregados ao entrar: o primeiro som sai em menos de 0,1 s.
- Partículas emitidas pelo servidor com `Emit` numa peça recém-criada não aparecem para o jogador (visto na captura). O `burst` do `ShotTargetsServer` usa o mesmo jeito: conferir.
- Dano, raio e quebra de vidro não mudaram.

## Defensor não dispara nem leva dano (D-253)

Na partida o defensor (e o dono) não dispara a mina nem leva dano dela ou do arame (o arame ainda deixa lento). No teste da base todos contam como atacantes e levam dano normal. Testado no Play.

## Só atacantes atiram na mina (D-360) e pedacinhos (D-362), 2027-01-01

- Defensor não atira mais na mina; atacante sim. Substitui a linha "qualquer jogador (inclusive defensor)" acima.
- Pedacinhos do que quebra a tiro: função `rubble` do `ShotTargetsServer`, 10 peças, `DEBRIS_STAY` 5 s e `DEBRIS_FADE` 3 s, grupo de colisão `Debris` (não colide com `PlayerBodies`).
- **Testado:** mina de pé com defensor mirando e destruída com atacante; pedaços da porta, do bloco e do dispenser; transparência 0 aos 4,5 s, 0,34 aos 6 s, 0,67 aos 7 s, apagados aos 8 s; nenhum sobra.
