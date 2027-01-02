---
tipo: referência
status: ativo
verificacao: n/a
criado: 2026-12-14
atualizado: 2026-12-31
resumo: Mapa de código, área Combate: todos os scripts, remotos, modelos e atributos do combate em primeira pessoa (caminho, tipo, onde roda, o que faz)
tags: [roblox, referencia, base-invaders]
---
# Mapa de Código - Combate

Parte de [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]]. Área: o combate em primeira pessoa da partida, que substituiu o sistema antigo de armas em 2026-12-13. Como funciona: [[14 - Projetos/Base Invaders/Sistemas/Combate/Sistema - Combate em Primeira Pessoa]]. Como acrescentar arma, mudar números e testar: [[14 - Projetos/Base Invaders/Sistemas/Combate/Combate - Como Fazer (Procedimento)]].

## Scripts
| Caminho no Studio | Tipo | Roda em | O que faz |
|---|---|---|---|
| `ReplicatedStorage/Combat/CombatConfig` | ModuleScript | Ambos | **Só valores** gerais: câmera (FOV 80, `ExitZoom` 12,5), mira livre, recuo, momentum, passos, teclas, efeitos, sons, `TestKey` (tecla Y), `Body` (torso e pernas em 1ª pessoa), `ThirdPerson` (suavização e envio da mira) |
| `ReplicatedStorage/Combat/WeaponRegistry` | ModuleScript | Ambos | Carrega as definições de `Combat/Weapons` pelo `Id` (`get(id)`); arma nova = arquivo novo nessa pasta |
| `ReplicatedStorage/Combat/Weapons/Pistol` | ModuleScript | Ambos | Definição da Glock 17: dano, cadência, munição, poses `View` (1ª pessoa), recuo, faixas de animação (saque, recarga, ferrolho), `ThirdPerson` (pose "Pistol"), sons. O cabeçalho explica as unidades |
| `ReplicatedStorage/Combat/Weapons/Rifle` | ModuleScript | Ambos | Definição da M4A1, mesmo formato. `View.LeftHandShift` leva a mão esquerda para baixo e para frente no guarda-mão (1ª pessoa); `ThirdPerson.RightYaw` 45°, `Grip` compensado e `LeftHand` (mão esquerda sob o guarda-mão em 3ª pessoa) |
| `ReplicatedStorage/Combat/Lib/ViewModel` | ModuleScript | Cliente | Arma e braços na câmera, desenhados a 0,25 do tamanho na direção do olho (`View.Scale`, nunca entram na parede); braços com a camisa e a cor de pele do jogador; `GunScale`, `ArmWidth`, `HandInset`, `LeftHandShift`; um corpo soldado por grupo que se mexe e `makeReady` (medida, escala e solda uma vez por arma), D-271 |
| `ReplicatedStorage/Combat/Lib/FirstPersonBody` | ModuleScript | Cliente | Torso ao olhar para baixo: cópia do torso com camisa, calça, camiseta e cor de pele, desenhada como a arma, com a frente `Body.BehindEye` (0,4) atrás do olho; mostra as pernas reais (`Body.LegsFollow` 0 = no lugar delas) |
| `ReplicatedStorage/Combat/Lib/AimSystem` | ModuleScript | Cliente | Mira livre: o ponto roxo vai à frente da câmera até a margem; o ADS recentraliza; chutes do recuo |
| `ReplicatedStorage/Combat/Lib/WeaponAnimator` | ModuleScript | Cliente | Toca as faixas de animação (curvas) das definições: saque, recarga, ferrolho, alavanca de manejo |
| `ReplicatedStorage/Combat/Lib/Gait` | ModuleScript | Cliente | Fase do passo compartilhada: pernas, balanço da câmera, sons de passo |
| `ReplicatedStorage/Combat/Lib/CameraEffects` | ModuleScript | Cliente | Tremor do tiro e balanço da câmera |
| `ReplicatedStorage/Combat/Lib/Movement` | ModuleScript | Cliente | Momentum (acelera e freia em vez de parar seco). Lê `StarterPlayer.PlayerModule...CharacterContext.MoveAction` (PlayerModule novo) e reescreve `Humanoid:Move` |
| `ReplicatedStorage/Combat/Lib/BodyPoser` | ModuleScript | Cliente | Poses em 3ª pessoa de todos os personagens em combate, em todos os clientes (`Motor6D.Transform` no `PreSimulation`): pernas andando, braços na arma, pescoço; mão esquerda no `LeftGrip` da arma (`leftOnGun`); pernas do jogador local (`setLocalBodyBack`); `combatOn(player)`; ponto da mão guardado por arma (`gripOf`, D-249) |
| `ReplicatedStorage/Combat/Lib/Effects` | ModuleScript | Cliente | Fumaça no cano, clarão, cartucho, rastro, impacto, pente caindo; `fadeAway` some com as peças do chão depois de 2 s (D-340) |
| `ReplicatedStorage/Combat/Lib/Sounds` | ModuleScript | Cliente | Sons de combate: a arma diz o nome do conjunto (`PistolShot`) e o SoundKit toca; id `rbxassetid` direto também vale; vazio = mudo (D-251) |
| `ReplicatedStorage/Combat/Lib/Hud` | ModuleScript | Cliente | Ponto roxo, marcador de acerto, munição, botões de toque (seguem o layout do jogador, D-245). A caixa de munição só aparece atacando: MatchPlaying ou BaseTestActive (D-250) |
| `ReplicatedStorage/Combat/Lib/CombatInput` | ModuleScript | Cliente | Ações de teclado, mouse e toque (atirar, mirar, recarregar, trocar) |
| `ReplicatedStorage/Combat/Lib/Ballistics` | ModuleScript | Ambos | Raio do tiro, o mesmo nos dois lados; stops() decide o que para o tiro: sólido, corpo e peça visível de item colocado, com ou sem colisão (D-280) |
| `ReplicatedStorage/Combat/Lib/Curve` `ReplicatedStorage/Combat/Lib/Spring` `ReplicatedStorage/Combat/Lib/ScreenMath` | ModuleScript | Ambos | Matemática: curvas das animações, molas (em passos curtos desde a D-249: uma travada longa não some mais com a arma), projeção na tela |
| `ServerScriptService/CombatServer` | Script | Servidor | **O servidor decide:** equipar (arma do mundo soldada na mão direita, `HandWeld` com `ThirdPerson.Grip`), tiro, dano, munição, recarga. Tecla Y (`TestToggle`): para todos os jogadores na construção (`TestKey.Everyone = true`, D-179; `false` = só Studio ou o dono); na partida a remota `Equip` puxa a arma (1 = pistola, 2 = rifle) e a mesma tecla guarda; `s.last` guarda a última arma; o teste acaba ao começar partida ou teste da base e ao renascer; boneco com `DamageAs` recebe o dano do papel (D-340) |
| `StarterPlayer/StarterPlayerScripts/CombatClient` | LocalScript | Cliente | Orquestra o cliente (contas por quadro enxutas na D-246, na D-249 e na D-271: `foesNow`, `mayTouchCircle`, `ownGunParts`, um raio só sob o ponto de mira): liga o combate (partida, chave global `CombatTest` ou atributo `CombatTest` do jogador), 1ª pessoa travada, FOV, viewmodel, corpo, efeitos, HUD; tecla Y; J/K/L só em teste; ao sair volta o modo Classic e o zoom; cadência exata e luneta 50% também no toque (D-340) |
| `ReplicatedStorage/Weapons/WeaponConfig` | ModuleScript | Ambos | Camada de compatibilidade: `SaveServer`, `BaseTestServer` e `MatchQueueServer` ainda leem o formato antigo |
| `ServerStorage/CombatTools/ModelBuilder` | ModuleScript | Edição | Constrói por código os modelos M4A1, M4A1Mag, Glock17 e Glock17Mag |
| `ServerStorage/CombatTools/ZFightCheck` | ModuleScript | Edição | Procura z-fighting nos modelos |
| `ServerStorage/CombatTools/OldWeaponSystem_Backup/WeaponServer` | Script (desligado) | Nenhum | Sistema antigo guardado em 2026-12-13. **Não apagar** |
| `ServerStorage/CombatTools/OldWeaponSystem_Backup/WeaponClient` | LocalScript (desligado) | Nenhum | Idem |
| `ServerStorage/CombatTools/OldWeaponSystem_Backup/WeaponModels` | ModuleScript | Nenhum | Idem |
| `ServerStorage/CombatTools/OldWeaponSystem_Backup/WeaponConfig_Old` | ModuleScript | Nenhum | Idem (o `WeaponConfig` antigo inteiro) |
| `ServerScriptService/SpectateRelayServer` | Script | Servidor | Espectador: guarda quem assiste quem (SpectateTarget, validado), liga BeingSpectated no espectado e retransmite ViewState só a quem assiste (D-211). |
| `ReplicatedStorage/Combat/Lib/TurretAim` | ModuleScript | Cliente e Servidor | Pontos visíveis da torreta para a mira e o tiro: qualquer pedaço à vista pode ser acertado (D-319) |
| `ReplicatedStorage/LoadoutConfig` | ModuleScript | Cliente e Servidor | Armas de cada slot, números do cartão e sons da tela; cópia idêntica no lobby e na partida (D-322) |
| `ServerScriptService/PlayerLoadout` | ModuleScript | Servidor | Partida: lê a escolha do teleporte (ou do save) e diz qual arma o jogador tem em cada slot (D-322); no Studio, o atributo TestLoadout do jogador troca na hora (D-343) |
| `ReplicatedStorage/Combat/Lib/WeaponMoves` | ModuleScript | Ambos | Poses, recuo e animações comuns das armas novas, feitos pelas medidas de cada uma (`pistol`, `rifle`, `seconds`, `streamRecoil`) e nomes dos sons de cada uma (`sounds`, D-340) |
| `ReplicatedStorage/Combat/Weapons/DesertEagle` | ModuleScript | Ambos | Definição em teste (`Trial`): Desert Eagle, forte e lenta |
| `ReplicatedStorage/Combat/Weapons/Beretta93R` | ModuleScript | Ambos | Definição em teste (`Trial`): Beretta 93R, rajada de 3 |
| `ReplicatedStorage/Combat/Weapons/Revolver357` | ModuleScript | Ambos | Definição em teste (`Trial`): revólver .357, tambor |
| `ReplicatedStorage/Combat/Weapons/TEC9` | ModuleScript | Ambos | Definição em teste (`Trial`): TEC-9, automática fraca |
| `ReplicatedStorage/Combat/Weapons/AK47` | ModuleScript | Ambos | Definição em teste (`Trial`): AK-47 |
| `ReplicatedStorage/Combat/Weapons/FAMAS` | ModuleScript | Ambos | Definição em teste (`Trial`): FAMAS, rajada de 3 |
| `ReplicatedStorage/Combat/Weapons/SCARH` | ModuleScript | Ambos | Definição em teste (`Trial`): SCAR-H, pesada |
| `ReplicatedStorage/Combat/Weapons/AWM` | ModuleScript | Ambos | Definição em teste (`Trial`): AWM, ferrolho e luneta |
| `ServerScriptService/WeaponTrialServer` | Script | Servidor | Pedestais das armas em teste: só o criador pega e devolve com E |
| `Workspace/VitrineArmas/OnlyCreator` | Script | Cliente (RunContext) | Esconde o botão dos pedestais de armas de quem não é o criador |
| `ServerStorage/CombatTools/TrialModels` | ModuleScript | Edit | Constrói os modelos das 8 armas em teste e os pentes (`build(nome)`) |
| `ServerStorage/CombatTools/FamasModels` | ModuleScript | Edit (ferramenta) | Constrói as duas FAMAS detalhadas a partir de contornos em pixels da foto; molde para as próximas armas (D-342, D-343) |
| `ReplicatedStorage/Combat/Lib/WorldHold` | ModuleScript | Cliente | Pose e recarga da 1ª pessoa aplicadas ao corpo visto pelos outros (D-346) |
| `ReplicatedStorage/Combat/Lib/WorldGun` | ModuleScript | Servidor | Arma do mundo presa ao tronco, com as peças que o WorldHold move (D-346) |

## Remotos (`ReplicatedStorage/Combat/Remotes`)
| Remoto | Direção | Para quê |
|---|---|---|
| `Equip` | cliente → servidor | pedir troca de arma (J/K/L no teste, 1 e 2 na partida) |
| `Fire` | cliente → servidor | o tiro: origem, direção e (modo `Circle`, D-171) a parte do corpo escolhida; o servidor confere (inimigo vivo, alcance, até 15° da direção) e mira na própria cópia da parte; aplica o dano |
| `Reload` | cliente → servidor | recarregar |
| `Shot` | servidor → clientes | efeitos do tiro dos outros jogadores |
| `HitConfirm` | servidor → cliente | marcador de acerto |
| `AimState` | cliente → servidor (UnreliableRemoteEvent) | inclinação da mira e ADS; os outros veem pelos atributos `AimPitch` e `Aiming` |
| `TestToggle` | cliente → servidor | tecla Y (pistola) ou H (rifle), manda o id da arma: liga o teste do combate do próprio jogador, troca de arma ou desliga (mesma tecla) |
| `StarterPlayer/StarterPlayerScripts/FootstepMute` | LocalScript | Cliente |

## Modelos, objetos e atributos
- `ReplicatedStorage/Combat/Models`: `M4A1` (83 peças, pontos `Muzzle`, `LeftGrip`, `RightGrip`, `MagWell`, `Eject`, `Stock`, `ChargingHandle`), `M4A1Mag` (13), `Glock17` (47), `Glock17Mag` (8). Avaliação: `Workspace/Vitrine - Armas do Combate`.
- Na câmera do jogador (só no cliente): `CombatViewModel` (arma e braços) e `CombatBody` (torso).
- No personagem: `WeaponWorld` (arma que os outros veem, soldada pelo `HandWeld`).
- Atributos do jogador: `Weapon`, `CombatTest` (tecla Y), `AimPitch`, `Aiming`, `Reloading`. Do `ReplicatedStorage`: `CombatTest` (chave global de teste, **só em runtime**).

## Mudanças de 2026-12-17 (D-207, D-211)

- `CombatServer`: `damageScale(shooter, victimModel)` multiplica o dano de quem atira como defensor num atacante (`CombatConfig.DefenderDamage`: -70%, -5 pontos por defensor a mais até -80%, +10% por atacante a mais que defensores). Conta os jogadores com `Role` (mortos incluídos).
- `CombatClient`: manda `ViewState` (câmera final, arma, mãos, marcas do HUD) a ~20 Hz quando o atributo `BeingSpectated` está ligado; trecho "spectator mirror" redesenha a imagem do espectado (atributos `SpecTarget` e `SpecMirror`). Ver [[Sistema - Espectador Espelhado]].
- `ShotTargets.LockSeconds` 3 para 1,25 (mira em mina e bloco); `ShotTargetsServer`: farelos do bloco quebrável sem colisão com jogadores (grupos `Debris` e `PlayerBodies`), diminuem e somem (5 s + 3 s).
- Remotos novos em `Combat/Remotes`: `ViewState` (UnreliableRemoteEvent) e `SpectateTarget` (RemoteEvent).

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
