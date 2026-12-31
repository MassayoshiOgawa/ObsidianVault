---
tipo: referência
status: ativo
verificacao: n/a
criado: 2026-12-14
atualizado: 2026-12-31
resumo: Procedimento do combate: arma nova, números, chaves (sem recuo, mira no centro, tiro sozinho, corrida), sons e como testar e medir no Studio
tags: [roblox, referencia, base-invaders]
---
# Combate - Como Fazer (Procedimento)

Como mexer no combate sem quebrar nada. Scripts: [[14 - Projetos/Base Invaders/Sistemas/Combate/Mapa de Código - Combate]]. Sistema: [[14 - Projetos/Base Invaders/Sistemas/Combate/Sistema - Combate em Primeira Pessoa]].

## Regras do jeito que fazemos
1. **Números só em configuração:** o que vale para todas as armas fica no `Combat/CombatConfig`; o que é de uma arma fica na definição dela (`Combat/Weapons/<Arma>`). Nada de número solto no `CombatClient`, no `CombatServer` ou nas `Lib`.
2. **O servidor decide** tiro, dano, munição e qual arma o jogador tem; o cliente só pede e desenha.
3. **Medir antes de ajustar pelo olho:** posições, tempos e encaixes (mão na arma, arma no peito) são conferidos por números no Play (ver "Como testar"), depois por captura.
4. **Nunca apagar** o sistema antigo (`ServerStorage/CombatTools/OldWeaponSystem_Backup`) nem os modelos; mover para backup.
5. Ao mudar qualquer script: linha no Mapa de Código - Combate, nota do sistema e decisão no mesmo dia.

## Roteiro com o usuário: toda arma nova segue SEMPRE estes passos (D-342)
Pedido dele (2026-12-31): repetir em toda arma nova o mesmo caminho das 8 primeiras. Não perguntar o roteiro de novo.
1. **Modelo no pedestal**, só visual, copiado das fotos que ele mandar, **sempre no nível de detalhe das duas FAMAS** (D-343): técnica em [[Combate - Modelar Arma Detalhada (Guia)]]. Se houver dúvida de aparência, 2 versões em 2 pedestais e ele escolhe. Sem acessório que ele não pediu (ex.: faca).
2. **Ajuste à mão:** ele muda tamanho de peças direto no modelo do Workspace. Esse modelo passa a ser o oficial: nunca reconstruir nem sobrescrever; é ele que vai para o jogo.
3. **Animações** (sacar, atirar, mirar, recarregar, guardar) e E para pegar no pedestal, só o criador (D-336). Se ele mexeu no tamanho, conferir mãos, pente e pontos (`Muzzle`, `MagWell`...).
4. **Equilíbrio** pela arma inicial da classe (Glock 17 ou M4A1): mesmo tempo para matar, dano com no máximo 1 casa decimal (D-340). Exceção só se ele disser (AWM).
5. **Sons:** 3 opções para cada som, em `GameSounds/GunSounds`, com caixas na Vitrine de Modelos (as caixas arquivadas em `ServerStorage/OldTemplates_Backup/Tudo_antes_D342` servem de molde). Ele diz os números; escrever em `CHOICE` e arquivar as caixas.
6. **LOADOUT só quando ele disser quais:** tirar `Trial`, linha em `LoadoutConfig` e modelo em `WeaponModels` (nos dois lugares), capa se for à venda, tradução de texto novo.
7. **Testar, registrar aqui e avisar** o que não foi testado.

## Arma nova
1. **Modelo:** acrescentar a construção no `ServerStorage/CombatTools/ModelBuilder` (peças no tamanho real, 4 studs por metro) e rodar em Edit; o modelo vai para `ReplicatedStorage/Combat/Models`, mais o pente (`<Nome>Mag`). Pontos (Attachment) obrigatórios na peça principal: `Muzzle`, `RightGrip`, `MagWell`, `Eject`; para segurar com as duas mãos, `LeftGrip` (embaixo do guarda-mão); rifle: `Stock`, `ChargingHandle`. Conferir z-fighting com o `ZFightCheck` e mostrar em `Workspace/Vitrine - Armas do Combate`.
2. **Definição:** copiar `Combat/Weapons/Rifle` (duas mãos) ou `Pistol` (uma arma curta) com outro nome; trocar `Id`, `DisplayName`, `Model`, `MagModel`, dano, cadência, `Automatic`, pente, tempos, `View` (poses de 1ª pessoa), recuo, animações, sons e `ThirdPerson`. O cabeçalho da Pistol explica as unidades.
3. **Lista:** uma linha em `ReplicatedStorage/LoadoutConfig`, na partida e no lobby, e cópia do modelo em `WeaponModels` no lobby (D-322). Não mexer em `CombatConfig.Order`: agora é a lista de slots (Pistol, Rifle).
4. **Ajuste de 1ª pessoa:** `View.Hip` e `View.Ads` (posição da arma), `GunScale`, `ArmWidth`, `HandInset`, `RightShoulder`/`LeftShoulder`; mão esquerda entrando na arma: `View.LeftHandShift` (espaço da arma: Y negativo desce, Z negativo vai para o cano; o rifle usa `Vector3.new(0, -0.4, -0.2)`). Meça parado **e girando a câmera rápido** (a arma balança e o pente pode bater no braço), com ADS, tiro e andando.
5. **Ajuste de 3ª pessoa:** `ThirdPerson.Pose` ("Rifle" ou "Pistol"), `Grip` (arma na mão direita) e, para duas mãos, `RightYaw` (o mesmo ângulo dentro do `Grip`, para o cano ficar reto) e `LeftHand = { Forward, Side, Under, MaxShift, MaxBack }`.
6. **Testar** (abaixo) e registrar.
7. **Padrão do usuário (D-336): sempre nasce em teste.** Definição com `Trial = true`, pedestal com E em `Workspace/VitrineArmas` (atributo `WeaponId`), só o criador, todas as animações prontas. Só depois de aprovada entra em `LoadoutConfig` (passo 3) e ganha sons próprios. Para uma arma parecida com as que já existem, use `Lib/WeaponMoves` (poses e animações prontas pelas medidas) e modele em `CombatTools/TrialModels`. Tudo em [[Combate - Armas em Teste (D-339)]].

## Chaves prontas (`CombatConfig`)
| Chave | Efeito |
|---|---|
| `AimMode = "Circle"` ou `"Dot"` | **a mira (D-171):** "Circle" = círculo branco que atira sozinho em `AutoFireDelay` (0,3 s); "Dot" = bolinha roxa e clique (guardado: [[Combate - Modo Bolinha Roxa (Guardado)]]) |
| `Aim.Circle` (`Radius`, `HipScale`, `Thickness`, `DotSize`, `Color`, `FollowRecoil`) | círculo: raio cheio 6% da altura da tela ao mirar; `HipScale = 0.4` = 60% menor na cintura (D-173); `FollowRecoil` = o círculo sobe com o recuo; `ShotDot` / `ShotDotColor` = ponto vermelho só visual que mostra onde a bala cai (D-174) |
| `Aim.FreeAimScale` | limite da mira livre ao virar a câmera, em parte das margens `FreeAim` da arma; 0.45 = 55% menor (D-177; antes 0.65 na D-176), 1 = como antes |
| `Aim.FreeAimLeftScale` | fator extra só na margem ESQUERDA da mira livre; 0.85 = 15% menos para a esquerda (D-178) |
| `Aim.AlwaysCentered = true` | sem mira livre: o tiro sai sempre do meio da tela |
| `Recoil.Enabled = false` | sem recuo (mira, arma e tremor da câmera) |
| `FireMode = "Auto"` | atira sozinho quando o ponto para num inimigo (jeito do D-074; `AutoFireDelay`) |
| `Sprint.Enabled = true` | corrida: **preparada, não construída**; o comentário no `CombatConfig` diz o que falta |
| `TestKey.Enabled` / `StudioOnly` / `Keys` | teclas de teste: desligar, só no Studio, ou trocar a tecla de cada arma (`[Y] = "Pistol"`, `[H] = "Rifle"`) |
| `Body.ShowTorso` / `ShowLegs` / `BehindEye` | corpo em 1ª pessoa |
| `Camera.FieldOfView` / `ExitZoom` | FOV do combate e zoom da volta à construção |
**Sons:** os ids ficam vazios (mudo) em `CombatConfig.Sounds` e em `W.Sounds` de cada arma; basta colar o `rbxassetid://` do som com o nome certo.

## Como testar (receitas que funcionaram)
- **Rápido:** Play, clicar no jogo, **Y** (pistola) ou **H** (rifle); a outra tecla troca de arma, **J/K/L** também, a mesma tecla de novo desliga. Bonecos: `Workspace/TestDummies` (apagar antes de lançar).
- **Partida sozinho:** no Servidor (`execute_luau`, só em runtime): `MatchDirty = true` (protege o salvamento), `BaseValidatedCheck.OnInvoke` devolvendo verdadeiro, `TestStartNow`, `TestKeepMatchOpen`, `TestMatchSeconds`; no Cliente `MatchRemotes.StartMatch:FireServer()`. Conferir em Edit, no fim, que esses atributos estão `nil`.
- **Olhar para baixo ou para cima:** `BindToRenderStep` na prioridade `Camera` trocando só a inclinação da câmera (`CFrame.fromOrientation`), por um valor global.
- **Ver o próprio personagem em 3ª pessoa:** ancorar o `HumanoidRootPart` **no cliente**, `AutoRotate = false`, câmera fixa num `BindToRenderStep` na prioridade `Last`, que também zera o `LocalTransparencyModifier` do corpo e esconde `CombatViewModel` e `CombatBody`. Sem ancorar, o personagem sai andando sozinho com essa câmera.
- **Mão atravessando a arma:** medir a profundidade de cada canto, meio de aresta e centro de cada peça da arma dentro da caixa do braço (`PointToObjectSpace`); aceitar só profundidade 0. Para escolher o ponto da mão, simular as opções no próprio Play antes de mudar o código.
- **Viewmodel em Edit:** `ViewModel.new(def, boneco)`, `render` com a câmera em `CFrame.new(0, 300, 0)` e `screen_capture` com `camera_position`.
- Armadilhas do Studio para estes testes: [[12 - Boas Práticas/Testar no Studio (Dicas e Armadilhas)]].
- **Qualquer arma na mão, no Studio (D-343):** no Servidor, com o Play rodando, `jogador:SetAttribute("TestLoadout", "FAMAS,TEC9")` (rifle, pistola) troca o loadout na hora; `ServerStorage.EquipWeapon:Fire(jogador, "Rifle")` saca. Só funciona no Studio. `require` do `PlayerLoadout` pelo `execute_luau` não serve (é cópia separada).

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
