---
tipo: sistema
status: em-desenvolvimento
verificacao: parcial (testado por mim no Play, PC, sozinho; celular, 2 jogadores e mouse real só o usuário confere)
criado: 2026-12-13
atualizado: 2026-12-31
resumo: Combate em 1ª pessoa da partida: viewmodel com os braços do jogador, torso ao olhar para baixo, mira livre, recuo, recarga, momentum, poses em 3ª pessoa, tecla Y de teste
tags: [roblox, sistema, base-invaders]
---
# Sistema - Combate em Primeira Pessoa

Scripts, remotos, modelos e atributos: [[14 - Projetos/Base Invaders/Sistemas/Combate/Mapa de Código - Combate]]. Como acrescentar arma, mudar números e testar: [[14 - Projetos/Base Invaders/Sistemas/Combate/Combate - Como Fazer (Procedimento)]]. Análise dos vídeos: [[14 - Projetos/Base Invaders/Sistemas/Combate/Combate - Análise dos Vídeos de Referência]]. Decisões: D-161 a D-164.

## O que o usuário pediu
- **2026-12-13 (D-161):** réplica dos 17 vídeos de referência (`C:\Medal\Clips\Roblox\`, 05 e 10 em `C:\Medal\Edits\`): câmera, mira, armas, recarga e animações. Só na partida iniciada. Braços com a skin do jogador, sem capacete, fumaça no cano, ferrolho da pistola, M4A1 (40+ peças, sem mira) e Glock 17 (25+ peças). Código pronto para: arma nova, sem recuo, mira sempre no centro, sons e corrida (preparada, não ligada). Nenhuma pergunta durante o desenvolvimento, todas no fim.
- **2026-12-14:** o torso também tem que aparecer ao olhar para baixo (D-162); a tecla Y puxa uma arma e começa o teste sem partida (D-163); a mão esquerda do rifle fica embaixo de onde segura, sem a arma atravessar a mão, conferido por capturas (D-164).

## Como funciona (resumo)
- **Quando liga:** com `MatchPlaying`, com a chave global `CombatTest` do `ReplicatedStorage` (só em runtime) ou com o atributo `CombatTest` do jogador (tecla Y). O servidor dá a arma (`Weapon`); o `CombatClient` trava a 1ª pessoa, põe o FOV 80 e cria o `CombatViewModel` e o `CombatBody` na câmera.
- **Primeira pessoa:** arma e braços desenhados a 0,25 do tamanho na direção do olho (parecem do tamanho certo e nunca entram na parede). O torso é uma cópia vestida, desenhada do mesmo jeito, com a frente 0,4 atrás do olho; as pernas são as reais. Mira livre: o ponto roxo vai à frente da câmera até uma margem; o ADS recentraliza.
- **Terceira pessoa (o que os outros veem):** cada cliente posa todos os personagens em combate pelo `BodyPoser` (pernas andando, braços na arma, pescoço seguindo a mira de cada um pelo atributo `AimPitch`). No rifle o braço direito gira 45° para dentro com a arma compensada, e o braço esquerdo é apontado a cada quadro para baixo da frente do guarda-mão (ponto `LeftGrip` da arma), com o ombro avançando até 1,3 stud (medido 1,21).
- **Saída:** ao fim da partida, ao morrer ou ao desligar o Y, a arma some, o FOV volta e a câmera volta à 3ª pessoa da construção **com o zoom** (o Roblox deixava a câmera colada na cabeça; `CombatConfig.Camera.ExitZoom` 12,5 depois da partida, o zoom anterior depois do Y).

## Mira em círculo (D-171) e a bolinha roxa guardada
O interruptor é `CombatConfig.AimMode`: **"Circle"** (hoje) = círculo branco com ponto branco que ACOMPANHA a mira livre como a bolinha (D-172) e vai ao centro ao mirar; inimigo dentro dele por 0,3 s e a arma atira sozinha na parte do corpo sob o ponto (senão a mais perto do meio); sem clique. **"Dot"** = a bolinha roxa de antes, guardada sem uso: como religar e onde está cada peça em [[Combate - Modo Bolinha Roxa (Guardado)]]. Recarga da pistola: a esquerda põe o pente e segura a arma; a direita puxa o ferrolho, solta e volta à empunhadura (faixa `RightHand`).

## Substituição do sistema antigo (D-179)
- **Partida:** começa de **mãos vazias** (`MatchConfig.StartWeapon = ""`); no PC **1 = pistola, 2 = rifle**, a mesma tecla guarda a arma; no celular os botões PISTOL e RIFLE fazem o mesmo.
- **Construção:** todos os jogadores podem puxar a arma para testar (Y/H no PC, botões PISTOL e RIFLE no celular, que agem como Y/H); a arma guarda a ferramenta de construção e vice-versa.
- **Botões do celular (D-180):** ficam no `ScreenGui` `CombatPad` (`Hud.pad`), empilhados por `Hud:layout()` acima do botão MENU, centrados nele, 8 px de espaço. Construção: **WEAPON** (vira **SWITCH** com a arma na mão, D-181; rifle, pistola, rifle...) e, com a arma na mão, UNEQUIP, RELOAD, AIM. Partida: PISTOL e RIFLE, mais UNEQUIP, RELOAD e AIM com a arma na mão. FIRE continua no `CombatGui` (só no modo Dot).
- **Testado (Play, PC):** Y puxa a pistola, H troca para o rifle, H de novo guarda; com `MatchPlaying` ligado, 1 puxa a pistola, 2 troca, 2 de novo guarda; console limpo. Regras de visibilidade dos botões testadas num `Hud.new()` à parte. **Não testado:** toque real no celular, partida real de ponta a ponta, 2 jogadores.

## Testes no Play
- **2026-12-13:** saque (pistola e rifle com a alavanca de manejo), rajada e dano nos bonecos, ADS, recarga com pente caindo, ferrolho, troca J/K e 1/2 na partida, pernas ao olhar para baixo, momentum (0 a 16 em cerca de 0,35 s), 3ª pessoa, morte, fim da partida (câmera volta a Classic).
- **2026-12-14 (D-170):** pistola em ADS dá o pulo reto para cima (`Recoil.Ads.Side` 0, `Recoil.Gun.AdsRoll` 0); medido 0,00° de inclinação. No Studio, o emulador de celular estava ligado (iPhone 17 Pro): o mouse simulado não chega ao jogo assim; testei em modo desktop e devolvi o emulador.
- **2026-12-14 (D-169):** pistola em ADS no meio da tela, braços esticados, mira de ferro empilhada sob o ponto roxo (`View.Ads` x -0,02, y -0,23, z -2,5). Versão anterior na decisão.
- **2026-12-14 (D-168):** mira do rifle também à direita (x +0,16, rolagem -6°); pistola em ADS refeita (sem inclinação, na altura do quadril, `AdsKick` 0,5: arma e câmera pulam metade ao mirar). Versão antiga anotada na decisão, se ele preferir voltar.
- **2026-12-14 (D-166):** rifle no quadril 10% da largura da tela para a direita (D-167; 25% cortava a mão direita e 15% foi demais); mira livre com velocidade máxima (`Aim.MaxFollowSpeed` 0,5 H/s, sem fila: parou a câmera, parou a arma; um giro de 52° moveu o ponto 0,044 H); pernas em `Body.LegsBack` 0,75. Console sem erros.
- **2026-12-14 (D-165):** teclas Y (pistola) e H (rifle) ligam o teste; a outra tecla troca a arma e a mesma desliga. Bug "anda sozinho olhando para baixo e voa olhando para cima": o torso desenhado na câmera (`CombatBody`) ficava com `CanCollide` verdadeiro (o Humanoid do modelo refaz isso) e empurrava o corpo de verdade; corrigido com `NoCollisionConstraint` para cada peça do personagem. Medido a 89° e 60° para cima e para baixo: 0,00 de deslocamento em 2 s (antes subia 75 studs a 89° para cima em 1,5 s). Pernas: um só movimento (o de ir para a frente) em qualquer direção, 32° nas três (W, S, A). Pistola em ADS: arma à direita (x +0,3, z -2,5, giro e rolagem espelhados, recuo lateral para a direita). Pernas do jogador local 1 stud para trás (`Body.LegsBack`); olhando para baixo ficam escondidas atrás do torso desenhado. Console sem erros.
- **2026-12-14:** tecla Y liga (pistola, 1ª pessoa, FOV 80, viewmodel e corpo) e desliga (sem arma, Classic, FOV 70, zoom 12,5 de volta, corpo visível); J e K no teste. Torso: capturas a 0°, 50°, 55°, 70°, 72° e 80° para baixo. Mão esquerda do rifle, por medida da profundidade de cada peça dentro do braço (120 quadros por situação): 1ª pessoa 0 parado, girando a câmera rápido, girando mais rápido com sobe e desce, com ADS segurado, com tiro segurado e andando; roça o guarda-mão em ADS girando rápido (0,003, a mão segurando) e o encaixe do pente na recarga (0,019, 3 quadros). 3ª pessoa: mão encostando (0,001) mirando 45° para cima, reto, 45° para baixo e em ADS; recarga inteira 0; cano reto; capturas de frente, de lado e de baixo. Coronha no peito em 3ª pessoa: 0,037 reto e 0,14 mirando 45° (apoiada; antes 0,24). Na primeira medida com a câmera girando, o pente entrava 0,06 no braço: corrigido levando a mão 0,2 para frente no guarda-mão. Zoom ao sair do teste: a volta usa o mínimo do `StarterPlayer` (0,5), nunca um valor lido na hora (dois Y seguidos prendiam o mínimo em 12,5); conferido com Y apertado 4 vezes rápido (o servidor ignora Y a menos de 0,4 s do último) e depois desligado: zoom 12,5, mínimo 0,5. Capturas novas em 3ª pessoa (lado esquerdo, frente-esquerda, de cima, de frente): mão sob o guarda-mão; o braço esquerdo fica visivelmente à frente do ombro (pergunta ao usuário). Partida solo de 10 s: defensor com pistola, fim da partida volta a Classic e ao zoom (limitado por uma parede da base atrás, normal). Sem erros nem avisos no console (servidor e cliente).
- **Não testado:** celular, 2 jogadores (como os outros veem as poses), mira livre com mouse real (o Studio não gira a câmera com mouse simulado; testada no módulo), recarga em 3ª pessoa depois da mudança da mão esquerda.

## O que eu escolhi sem o usuário dizer (vira pergunta no fim)
FOV 80; tiro manual (clique ou segurar, como nos vídeos) em vez do tiro sozinho do D-074 (`CombatConfig.FireMode`); cor, forma e visibilidade do ponto roxo; tamanho das armas em 1ª e 3ª pessoa; J/K/L só no teste; tempos de recarga e saque; hitbox do servidor na pose padrão; sistema antigo guardado; velocidade de andar; quem pode usar o Y num servidor ao vivo (só o dono) e se o Y mostra um aviso na tela; distância do torso (`BehindEye` 0,4); o ombro esquerdo avançando 1 stud em 3ª pessoa.

## Pendente
Respostas do usuário às perguntas acima; sons (ids); corrida (preparada, não ligada); apagar `Workspace/TestDummies` antes de lançar.

## Botões de arma do celular (D-247, 2026-12-23)

Vale no lugar do que a D-180 dizia sobre PISTOL e RIFLE: há **um só botão de arma**, `CombatPad.WEAPON`, na preparação e na partida. Sem arma na mão mostra **WEAPON**; com arma, **SWITCH**. Cada toque saca rifle, pistola, rifle... Na partida **UNEQUIP não aparece**; fora dela continua. Layouts salvos antes usam a posição antiga do PISTOL (`HudLayout.clean`).
**Testado (Play, celular simulado):** preparação e partida trocam de arma; editor CUSTOMIZE BUTTONS mostra só um botão de arma. **Não testado:** celular de verdade.

## Mais leve e sem a arma sumir (D-249, 2026-12-23)

- **Erro corrigido:** depois de uma travada longa a arma sumia da tela até trocar de arma. A conta da mola (`Combat/Lib/Spring`) estourava com um quadro muito comprido; agora ela anda em passos curtos. A sensação da arma não muda.
- **Mais leve:** o `CombatClient` lança um raio por quadro onde lançava dois iguais (sob o ponto de mira) e reaproveita a lista de exclusão; o `BodyPoser` guarda o ponto da mão de cada arma (de 25,5 para 19,7 µs por personagem). Mira, alvos e dano: mesma regra, conferida contra o código antigo.

## Munição só no ataque (D-250, 2026-12-24)

- A caixa de munição (nome da arma, contagem e barra de recarga) só aparece atacando: partida (`MatchPlaying`) ou teste da base (`BaseTestActive`). Na construção, com a arma na mão, fica escondida (pedido do usuário; o teste da base contar como ataque foi escolha minha).
- Testado no Play no PC: na construção com arma, escondida; partida e teste simulados ligando os atributos no cliente (não joguei uma partida real). Celular não testado.

## Terceira pessoa igual à primeira e mira (D-346, D-347, 2026-12-31)

- `Combat/Lib/WorldGun` (servidor) prende a arma ao tronco; `Combat/Lib/WorldHold` (cliente) aplica a pose e a recarga da primeira pessoa no corpo visto pelos outros. Vale para as 10 armas e para o robô do tutorial (testado: atira e recarrega, 0 erros).
- Rifles miram inclinados como a M4A1 (`WeaponMoves`); pistolas retas. A AWM usa a luneta e a bala sai do olho: o ponto vermelho fica no centro da cruz (conferido na foto; tiro em alvo pela luneta não testado).
- Seta de dano (`DamageGui.Arrow`) 50% transparente, uma peça só.
- Porta trancada: `ShotTargets.DoorShots = 3`.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
