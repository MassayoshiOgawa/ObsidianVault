---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-31
atualizado: 2026-12-31
resumo: As 8 armas novas da Vitrine: números, mecânicas, como pegar, como aprovar e o que o motor de armas ganhou
tags: [roblox, sistema, base-invaders]
---
# Combate - Armas em Teste (D-339)

## Como pegar (padrão D-336, vale para toda arma nova)
- 8 pedestais em `Workspace/VitrineArmas`, numerados de 1 a 8. **Só o criador** vê o botão e pega a arma, com E.
- Longe do pedestal, a tecla do RIFLE (E, ou a que o jogador trocou) saca a última arma pega, seja pistola ou rifle; a mesma tecla guarda. Pegar outra arma com uma na mão troca na hora. E de novo no mesmo pedestal devolve, e a tecla volta ao rifle normal.
- Não vale em partida nem no teste de base, e não vai para o save (atributo `TrialWeapon` do jogador).

## As armas (equilibradas pela Glock 17 e pela M4A1, D-340)
| Nº | Arma | Dano | Tiros por segundo | Pente | Mecânica |
|---|---|---|---|---|---|
| 1 | Desert Eagle | 33,4 | 2,24 | 7 | Muito forte e lenta |
| 2 | Beretta 93R | 14,3 | 18 na rajada | 20 | Rajada de 3, pausa de 0,335 s; mira de ponto vermelho |
| 3 | .357 Revolver | 50 | 1,12 | 6 | O tambor gira a cada tiro e abre para o lado na recarga; as 6 cápsulas caem juntas |
| 4 | TEC-9 | 7,7 | 13,4 | 32 | Automática e fraca |
| 5 | AK-47 | 12,5 | 7,1 | 30 | Mais dano e recuo que a M4A1 |
| 6 | FAMAS | 11,2 | 16 na rajada | 25 | Rajada de 3, pausa de 0,307 s; pente atrás do cabo; mira de ferro (modelo FAMAS 2, D-343) |
| 7 | SCAR-H | 16,7 | 5,05 | 20 | Pesada; mira holográfica |
| 8 | AWM | 33,4 | 1 a cada 3 s | 5 | Ferrolho puxado à mão a cada tiro; luneta de aumento único |

## O que o motor ganhou
- `Burst = { Count, Pause }`: rajada; o servidor também cobra a pausa.
- `Animations.X.Parts` e `FireParts`: outras peças que se mexem, em volta do ponto `<Peça>Pivot`. `Follow = { Mag = "Cylinder" }`: o pente acompanha a peça.
- `CasingByHand` e eventos `Casing` e `MagEmpty`: a cápsula sai na animação e não no tiro.
- `Animations.Cycle`: toca depois de cada tiro (ferrolho).
- `Scope = { FieldOfView, Sensitivity, Circle }`: luneta (`StarterGui/ScopeGui`); o campo de visão e a velocidade do mouse voltam sozinhos ao soltar, recarregar, guardar ou morrer.
- `Lib/WeaponMoves`: poses, recuo e animações comuns de pistola e de rifle; a definição só diz o que é dela.
- Modelos: `ServerStorage/CombatTools/TrialModels` (`build("Nome")`), não o `ModelBuilder` (**nunca** rodar `buildAll()`).

## Aprovar uma arma
**Modelo oficial = o do Workspace** (`VitrineArmas/<arma>/Gun`, ajustado à mão pelo usuário, D-342), nunca o do `TrialModels`.
1. Tirar `W.Trial = true` da definição. 2. Uma linha em `LoadoutConfig` nos dois lugares e o modelo em `WeaponModels` do lobby (D-322). 3. Os sons próprios já existem em `GunSounds` (3 opções por som): trocar o número em `CHOICE` pelo que o usuário escolher. 4. Apagar o pedestal. Reprovada: arquivar modelo, definição e pedestal.

## Testado (Studio, PC, 1 jogador, 2026-12-31)
- As 8: sacar, mirar, atirar nos bonecos, matar, recarregar no tempo certo, trocar de uma para outra. Glock e M4A1 iguais a antes.
- Luneta: entra e sai na mira, na recarga, ao guardar e ao morrer; tela conferida no PC e no Galaxy A16 simulado.
- No teste de base a arma em teste não aparece (sai o rifle normal).
- Poses de todas conferidas por fotos (quadril, mira, saque, recarga). Encostos de peças: 0 nas 8. A 60 quadros: TEC-9 e FAMAS gastam o pente inteiro sem perder tiro e a 93R também (a 44); a TEC-9 sai a uns 12 tiros por segundo na prática, porque o tiro espera o próximo quadro. Troca rápida (QUICK SWAP) entre pistola e arma em teste.
- **Corrigido no teste:** (1) dois tiros rápidos podiam chegar juntos ao servidor e um se perdia: agora ele guarda a hora do próximo tiro (`nextAt`, folga `RATE_SLACK` de 0,12 s no `CombatServer`). (2) Em primeira pessoa, o botão de uma porta ou pedestal no meio da tela engolia o clique direito e a arma não mirava: agora o `Keybinds` deixa passar.

## Não testado
- Outro jogador vendo as armas (3ª pessoa) e o espectador vendo a luneta. Uso no celular de verdade. Tiro das outras 5 armas com o Studio a 60 quadros (Desert Eagle, .357, AK-47, SCAR-H e AWM foram testadas a 16, e funcionaram).

## Equilíbrio, bonecos e luneta (D-340, 2026-12-31)

**Regra do usuário:** arma nova mata um boneco no mesmo tempo que a arma inicial da mesma classe (Glock 17 ou M4A1); dano com no máximo 1 casa depois da vírgula. A AWM é exceção: 3 tiros, 3 s entre eles.

Medido no boneco azul (tiros e segundos do primeiro ao último):

| Pistola | Tiros | Tempo | Rifle | Tiros | Tempo |
|---|---|---|---|---|---|
| Glock 17 | 6 | 0,90 | M4A1 | 10 | 0,99 |
| Desert Eagle | 3 | 0,90 | AK-47 | 8 | 1,00 |
| 93R | 7 | 0,90 | FAMAS | 9 | 1,00 |
| .357 | 2 | 0,88 | SCAR-H | 6 | 1,00 |
| TEC-9 | 13 | 0,90 | AWM | 3 | 5,98 |

- A Glock (5,6 tiros por segundo) e a M4A1 (9,1) ganharam cadência exata: antes o tempo variava com os quadros por segundo.
- **Bonecos especiais** (`Workspace/TestDummies`): azul `DEFENDER DAMAGE` recebe o dano cheio; vermelho `ATTACKER DAMAGE` recebe 30% (2 atacantes contra 2 defensores), pelo atributo `DamageAs`. Mortos 0,5 s, voltam com a vida cheia.
- No vermelho, com recarga: Glock 5,1 s, M4A1 5,2 s, TEC-9 5,4 s, Desert Eagle 6,0 s, SCAR-H 6,1 s. A AWM precisa de uns 10 tiros (cerca de 30 s, conta, não medida). 93R e FAMAS não foram medidas no vermelho.
- **Luneta:** sensibilidade 50% só com a luneta toda na tela (`Scope.Sensitivity`), no mouse e no toque. No Galaxy A16 simulado, o mesmo arrasto girou 80° sem mira e 40° com a luneta.
- **Peças que caem** (cápsula, pente): ficam no chão, começam a sumir depois de 2 s, somem em 1 s e são apagadas (`CombatConfig.Effects.DroppedSeconds` e `DroppedFade`).
- **Barra de vida (D-341):** `Head/HealthBar` nos 2 bonecos especiais; `TestDummies/DummyHealthBar` abre a até 20 studs do personagem. Testado: aberta a 19,5 e fechada a 20,5; volta cheia quando o boneco revive.

## FAMAS nova, Glock 17 e M4A1 nos pedestais (D-342, 2026-12-31)

- **`Workspace/VitrineModelosArmas`**: `FAMAS_1`, `FAMAS_2` (iguais às 3 fotos dele, sem faca, sem animação, sem E), `Glock17` e `M4A1` (para ele mudar medidas). Construtor das FAMAS: `ServerStorage/CombatTools/FamasModels` (`build(1 ou 2, nome)`, só em Edit).
- **Trazer as medidas dele para o jogo:** cada peça em `Gun` guarda `PartId` (nome da peça no modelo do jogo), `OrigSize` e `OrigCFrame`; o `Gun` guarda `DisplayScale` (Glock 2,6034; M4A1 1,5046; FAMAS 1,5267). Comparar com o original, dividir a diferença pela escala e aplicar na peça de mesmo nome em `Combat/Models` e no `WeaponModels` do lobby. Depois conferir mãos, pente e mira em 1ª e 3ª pessoa.
- **Ajustes dele nas 8 armas (não desfazer):** Desert Eagle (cabo), Beretta (cabo), SCAR-H (parte de baixo, cabo, pente), AWM (coronha), AK-47 (cabo e pente). TEC-9, .357 e a FAMAS antiga sem mudança.
- **Resolvido na D-343:** ele escolheu a FAMAS 2 e pediu as 8 armas no LOADOUT.

## Rajada e pente vazio (correção, D-342)

FAMAS (25 balas) e Beretta (20) acabam o pente no meio de uma rajada de 3, e o `CombatClient` esperava a rajada terminar: o som de sem bala nunca tocava. Agora a rajada cortada pelo pente vazio toca o som e recarrega. **Testado** com as duas e com a AK-47.

## Aprovadas: as 8 no LOADOUT (D-343, 2026-12-31)

- As 8 saíram do teste (sem `Trial`) e estão no `LoadoutConfig` dos dois lugares: 5 rifles (M4A1, AK-47, FAMAS, SCAR-H, AWM) e 5 pistolas (Glock 17, Desert Eagle, Beretta 93R, .357, TEC-9). **Livres para todos**, sem preço (eu escolhi; ele não falou de preço).
- **Medidas dele aplicadas** em `Combat/Models` e nos pentes: Glock 17 (gatilho, cabo, uma textura só no cabo; ele apagou o botão do pente e a segunda textura), M4A1 (cabo e pente), Desert Eagle, 93R, SCAR-H, AWM e AK-47. TEC-9 e .357 sem mudança.
- **FAMAS** agora é a FAMAS 2: definição refeita (escala 1,12, mira de ferro, recarga que vira a arma de lado para mostrar o pente).
- O jogo só deixa prontos em 1ª pessoa os modelos das duas armas que o jogador trouxe, não os dez.
- O tutorial aceita qualquer rifle no passo do rifle.
- O sistema de pedestal (`WeaponTrialServer`) continua para as próximas armas; os pedestais antigos saíram da Vitrine.
- **Testado (Studio, 1 jogador):** as 10 armas sacam, atiram, recarregam e derrubam o boneco no espaço certo (rifle em E, pistola em Q); troca rápida; botão WEAPON no Galaxy A16 simulado; recarga da FAMAS quadro a quadro; 3ª pessoa de 8 armas por foto; tutorial com a AK-47 até a luta com o bot; 0 erros no console.
- **Não testado:** outro jogador vendo, jogo publicado, celular de verdade.

Relacionados: [[Combate - Como Fazer (Procedimento)]] · [[Sistema - Armas]] · [[Sistema - Loadout]]
