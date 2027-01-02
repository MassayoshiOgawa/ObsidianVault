---
tipo: sistema
status: arquivado
verificacao: parcial (testado por mim no Play, PC, com um boneco de teste; o jogo em si, o celular e o visual de perto só o usuário confere)
criado: 2026-12-11
atualizado: 2027-01-01
resumo: Armas da Fase 3 (D-071 a D-074): pistola e rifle, primeira pessoa, tiro automático com círculo no centro, 100 de vida sem regeneração
tags: [roblox, sistema, armas, combate, base-invaders]
---
# Sistema · Armas e primeira pessoa · Base Invaders

> **Substituído em 2026-12-13** pelo [[14 - Projetos/Base Invaders/Sistemas/Combate/Sistema - Combate em Primeira Pessoa]]. Os scripts deste sistema estão guardados, desligados, em `ServerStorage/CombatTools/OldWeaponSystem_Backup`. Esta nota fica como histórico das decisões D-071 a D-074.

Passo da Fase 3 do [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]]. Decisões: D-071, D-072, D-073 e D-074.

> **Substituído (D-161 a D-179):** esta nota descreve o sistema ANTIGO (guardado em `ServerStorage/CombatTools/OldWeaponSystem_Backup`). O que vale hoje é [[14 - Projetos/Base Invaders/Sistemas/Combate/Sistema - Combate em Primeira Pessoa]]; só a camada `ReplicatedStorage/Weapons/WeaponConfig` (lista de armas e papéis) segue em uso.

## O que o usuário pediu
- Por enquanto **só pistola e rifle** (depois haverá vários tipos, equipamentos, loadouts e arsenal customizável: I-046). Números de dano, cadência, munição e recarga são **de amostra**; ele testa e pede ajustes.
- A **primeira pessoa liga sempre que a arma está na mão**, **só braços e arma** visíveis; sem arma, volta à 3ª pessoa.
- **Teclas provisórias** (1 e 2 são da construção): **J = pistola, K = rifle, L = soltar** (guarda todas as armas). Em partida real serão 1 e 2.
- **Tiro automático:** um **círculo no centro da tela, sem ponto no meio** (D-075); quando **qualquer parte do corpo** de um inimigo toca o círculo, a arma **atira sozinha** no **centro da parte mais coberta pelo círculo**. Mesmo jeito no PC e no celular, para não desbalancear.
- **100 de vida, sem regeneração** (I-033). Morrer = virar espectador (**ainda não feito**, vem no próximo passo).

## Como funciona
- **Servidor (`WeaponServer`)** decide tudo: qual arma está na mão (atributo `Weapon` do jogador), munição por arma (`Ammo`, `MagSize`), recarga (`Reloading`, `ReloadTime`), cadência, o raio e o dano. O cliente só pede (`Equip`, `Fire`, `Reload`) e desenha.
- **Tiro:** o cliente manda a posição da câmera e a direção até o alvo; o servidor confere cadência, munição, recarga, que a origem está a até 8 studs da cabeça, lança o raio (regra `Ballistics.stops`, D-280: para em tudo que é sólido, em corpo e em toda peça **visível** de item colocado, com ou sem colisão; zonas invisíveis e vegetação do mapa deixam passar) e dá dano ao primeiro `Humanoid` **inimigo** (papel `Role` diferente; sem `Role` conta como atacante; boneco de teste sem jogador é sempre inimigo; nunca fere a si mesmo).
- **Amostra:** pistola 18 de dano, 4 tiros/s, pente 12, recarga 1,4 s, alcance 160; rifle 11 de dano, 10 tiros/s, pente 30, recarga 2,2 s, alcance 260. Tudo em `ReplicatedStorage/Weapons/WeaponConfig`.
- **Recarga:** automática ao zerar o pente, ou na tecla **R**. Trocar de arma cancela a recarga. Cada arma guarda o próprio pente; ao nascer de novo, pentes cheios.
- **Cliente (`WeaponClient`):** primeira pessoa travada (`LockFirstPerson`); modelo de primeira pessoa com braços e arma (peças, escala 0,62) com animações por código: **puxar a arma**, **recuo**, **recarga** e leve balanço ao andar; clarão e traço do tiro; **círculo** (a única coisa redonda da interface, pedida pelo usuário; fica vermelho com alvo dentro), marca de acerto (vermelha ao matar), caixa de munição e barra de recarga no estilo cinza e amarelo (D-069). No celular há 4 botões (PISTOL, RIFLE, RELOAD, DROP).
- **Os outros jogadores veem** a arma na mão do personagem (arma soldada ao braço direito; braço direito para frente, e o esquerdo também no rifle) e o traço do tiro saindo do cano.
- **Equipar uma ferramenta de construção** guarda a arma (e equipar a arma guarda a ferramenta). Morrer guarda a arma.
- **Sem regeneração:** um `Script` vazio chamado `Health` em `StarterCharacterScripts` substitui o padrão do Roblox.

## Testes (por mim, Play, PC)
Pistola e rifle equipam (câmera em 1ª pessoa, modelo na câmera, círculo e munição); tiro automático acerta o boneco de teste (rifle: 8 acertos de 11 = 88; pistola: 6 tiros mataram); munição desce, recarga manual (6 para 12 em 1,4 s); soltar (L) volta à 3ª pessoa e apaga tudo; equipar a ferramenta Build guarda a arma; braços e arma do personagem apontam para frente (medido: 1,00); vida em 50 continua em 50 depois de 8 s. Console sem erros.

## Bonecos de teste
Na base pequena há 6 bonecos em `Workspace/TestDummies` (tag `WeaponDummy`), virados para o ponto de nascimento; quem morre volta em 3 s (`DummyRespawn`). **Só para teste: apagar a pasta antes de publicar.**

## Não testado / pendente
Dois jogadores de verdade (times, dano entre eles, o traço visto por outro), celular (botões), visual de perto dos braços e das armas (braços ficam com a cor de pele do avatar e são um pouco grossos), som, o espectador e a vitória (próximos passos), animação de puxar a arma vista por outros. **Não dito:** tamanho do círculo (agora 6% da altura da tela de raio, D-075), se o defensor também atira sozinho (usei sim), se vidro deve parar o tiro (parou).

## Arquivos
`ServerScriptService/WeaponServer`; `ReplicatedStorage/Weapons/WeaponConfig`, `WeaponModels` e `Remotes` (Equip, Fire, Reload, Tracer, HitConfirm); `StarterPlayer/StarterPlayerScripts/WeaponClient`; `StarterPlayer/StarterCharacterScripts/Health`.

## Dano dos defensores por proporção, sem pernas e mira lenta (2026-12-17)

- **D-223 (substitui D-207):** o dano do defensor no atacante é `EqualDamage (0,30) x atacantes / defensores`, com teto `MaxDamage` (1,0 = dano cheio da arma, escolha minha). 4x4 = 30%; dobro de defensores = 15%; dobro de atacantes = 60%. Mortos contam. Em `CombatConfig.DefenderDamage` e `CombatServer.damageScale`. Não testado no Play.
- **D-226, pernas:** `CombatConfig.LegsHittable = false`. O círculo não puxa para pernas (`CombatClient.isAimPart`), o servidor não aceita perna como parte escolhida e tiro na perna não causa dano (nem HitConfirm). Testado: perna 100 -> 100, tronco 100 -> 89. Para trazer as pernas de volta: `LegsHittable = true`.
- **D-226, mira lenta:** com ADS (atributo `Aiming`) o jogador anda `Movement.AimSpeedFactor = 0,4` (60% mais lento desde a D-277; antes 0,8), atacante ou defensor. O `WalkSpeedServer` é o dono único do WalkSpeed: base x mira x `WireSlow` (atributo do Humanoid que o arame farpado agora publica). Testado: 11,2 -> 8,96.

## Dano sem teto e mira conferida no servidor (D-253)

- Dano dos defensores sem teto (`CombatConfig.DefenderDamage.MaxDamage = math.huge`).
- Mira em mina, bloco quebrável e porta trancada descoberta: `LockSeconds` 0,2 s (mais 0,3 s do tiro automático, comum a todos).
- O cliente avisa o item sob a bolinha (`Combat/Remotes/AimLock`); o `CombatServer` só deixa o tiro ferir a estrutura se a parte escolhida for desse item há pelo menos `LockSeconds`. Torreta não tem mira travada. Testado no Play: sem mirar, recusado; mira do jogo acerta após uns 0,57 s.

## Testes da D-280 (2026-12-27, Studio, 1 jogador)

Tampa aberta do alçapão: antes o tiro atravessava e acertava o boneco, agora não, nem com a arma encostada; torreta e dispenser também não veem através dela. Com a mira de verdade, seguem levando tiro a porta trancada, a mina, o bloco quebrável e a torreta. **Não testado:** 2 jogadores, celular, lugar publicado.

## Pistola do atacante (D-381)

`CombatConfig.AttackerPistol = 0.8`, aplicado no `CombatServer`. Medido no Studio: 18 normal, 14,4 para o atacante; fuzil continua 11.
