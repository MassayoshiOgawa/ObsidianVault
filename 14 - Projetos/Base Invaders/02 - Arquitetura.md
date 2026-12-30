---
tipo: sistema
status: rascunho
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-11
resumo: Estrutura de pastas e scripts do Base Invaders no Studio e padrões de código
tags: [roblox, arquitetura, base-invaders]
---
# Arquitetura · Base Invaders

Mapa de como o lugar está organizado no Studio e quem fala com quem. Desde 2026-12-10 o lugar tem o **sistema de construção** ([[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]]); os modelos de porta, torreta, mina e arame ainda não têm script de comportamento. Preencher conforme os sistemas forem criados ([[00 - Guias/04 - Como Adicionar um Sistema]]).

## Mapa do Studio (conferido em 2026-12-10)
```
Workspace
├─ Wood, Stone, Glass, BreakableBlock   ← blocos 4x4x4 do usuário (Parts simples)
├─ Vitrine de Modelos                    ← bloco 120x4x60 onde o Claude coloca o que cria (2026-12-11, D-034)
├─ Bushes                                ← 5 arbustos, em cima da vitrine
├─ BushesAroundMap                       ← 90 arbustos espalhados pela ilha (2026-12-11, D-035)
├─ Door (Model)                         ← porta 4x8, preparada para o sistema de porta (ver abaixo)
├─ TripodTurret (Model, 23 Parts)       ← torreta de tripé com minigun, só visual
├─ Landmine (Model, 43 Parts)           ← mina terrestre, só visual
├─ BarbedWireBlock (Model, 138 Parts)   ← bloco de arame farpado 4x4x1, só visual
├─ PlacedItems (Folder)                 ← itens colocados pelos jogadores (sistema de construção)
└─ MapIsland (Folder, ~12 mil Parts)     ← a ilha flutuante: MainIsland + FloatingIslands (gerada pelo IslandGenerator; ver [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Mapa Ilha Flutuante]])

ReplicatedStorage
├─ Build (Folder)                       ← sistema de construção: BuildConfig, BuildGrid, BuildState, BuildTapDetector, BuildStretch, BuildPick,
│   ├─ Templates (Wood, Stone, Glass, BreakableBlock, Door, TripodTurret, Landmine, BarbedWireBlock)   ← cópias dos modelos
│   ├─ Remotes (PlaceItem, PlaceResult, RemoveItem, StretchItem)
│   └─ BuildInput/BuildContext (InputContext: Place)
└─ BaseSizes (Folder)                   ← 3 plataformas do usuário: Small 120x60, Medium 180x100, Big 220x160 (os 3 tamanhos de plataforma de base, D-024)

ServerScriptService
└─ BuildServer (Script)

StarterPlayer/StarterPlayerScripts
├─ BuildClient (LocalScript)
├─ DeleteClient (LocalScript)
└─ StretchClient (LocalScript)

StarterPack
└─ Build · Delete · Stretch (Tool, sem Handle, atributo BuildTool)   ← o modo de construção é a ferramenta equipada (D-031)

StarterGui
└─ BuildGui (ScreenGui) + BuildGuiController (LocalScript)

ServerStorage
├─ Door_OriginalBackup (Model)          ← a porta original do usuário (3 partes), guardada antes da reforma
├─ GrassGround_OriginalBackup (Model)  ← o chão plano antigo (2 Parts), guardado em 2026-12-10 ao gerar a ilha
└─ MapTools/IslandGenerator (ModuleScript) ← gerador da ilha (só roda no Studio, nunca no jogo)
```
**Plataformas de base:** as peças `Small`, `Medium` e `Big` (as do Workspace e as cópias em `BaseSizes`) têm a tag `BuildBase`; só se constrói em cima delas (D-032).
Os modelos originais continuam no Workspace como cenário (e **bloqueiam** a construção onde estão). Os templates em `ReplicatedStorage/Build/Templates` são cópias: mudar o original não muda o que é colocado.
(Também existem `Terrain` (vazio), `SpawnLocationNormal`, `SpawnLocationAtacantes` (D-257) e `Small`, do cenário. O antigo `GrassGround` foi **substituído** pela ilha em 2026-12-10 e está em `ServerStorage`.)

## Modelos de armas e armadilhas (só visuais, sem script)
- **TripodTurret** (2026-12-10): tripé de 3 pernas com minigun de 6 canos. Cabe em **4 x 4 x 4** (medido 4.00 x 3.74 x 4.00). Frente = -Z. Partes principais: `Hub`, `Leg1..3`, `Foot1..3`, `Column`, `Cradle`, `GunBody`, `MuzzleHousing`, `Barrel1..6`, `BarrelRing`, `AmmoBox`, `AmmoFeed`, `GripBar`, `GripPostL/R`.
- **Landmine** (2026-12-10): mina de disco com **2.5 x 1 x 2.5** (medido). Flange com 4 travas, corpo oliva com 12 faixas de aviso, 8 parafusos, placa de pressão com ranhuras, botão detonador vermelho, LED neon e pino de segurança com argola. `PrimaryPart` = `Body`. Os cilindros ficam em pé por rotação, então o `GetBoundingBox` sai "deitado" (1 x 2.5 x 2.5); no mundo mede 2.5 x 1 x 2.5. O usuário corrigiu alguns blocos pequenos depois; **não reconferi** (o Studio vale).
- **BarbedWireBlock** (2026-12-10): **4 x 4 x 1** (medido), D-007 e D-008. Dois postes, 5 fios com farpas em cruz a cada 0.5 stud, presilhas de latão, fio vertical central. `PrimaryPart` = `Post1`. A profundidade de 1 stud foi escolha minha (P-006).

## Correção de z-fighting nos modelos (2026-12-10, D-011)
Auditoria por faces coplanares (mesmo plano, mesma direção, área em comum, visíveis). Achados e correções, **sem mudar o visual nem as medidas**:
- **TripodTurret:** `Cradle` encurtado 0.05 na frente (compartilhava o plano de trás com `GunBody`); `GripPostL/R` com 0.1 de profundidade (a barra tem 0.12).
- **Landmine:** as 4 ranhuras da placa de pressão tinham o topo na mesma altura (o piscar real). Agora os topos são escalonados (0.030, 0.024, 0.018 e 0.012 acima da placa).
- **BarbedWireBlock:** topo dos postes e topo das tampas estavam no mesmo plano (piscava): tampas 0.02 mais baixas; postes com 0.28 de largura (nervuras, bases e tampas com 0.30, então as laterais não ficam mais no mesmo plano); braços das farpas com 0.03 de espessura.
- **Door:** já estava com 0 pares.
- Resta só o que **não aparece**: faces de baixo apoiadas no chão ou numa placa. O piscar visual no jogo **não foi confirmado pelo usuário depois da correção**.

## Porta (`Door`): arquitetura para o futuro sistema de porta
Reformada em 2026-12-10 a partir do modelo do usuário (4 x 8 x 1, medido 4.00 x 8.00 x 1.00; a original tinha 3 partes soltas e não ancoradas). **Só o modelo, sem script.** Todas as partes ancoradas.

**Segunda versão (2026-12-10, D-011):** o usuário notou blocos pretos do batente piscando (z-fighting) porque o cabeçote terminava no mesmo plano dos montantes e as molduras estavam coladas por cima deles com a mesma largura. A porta foi refeita com **0 pares de faces coplanares** (auditoria no Studio). Depois o usuário esclareceu que peça em cima de peça é aceitável; a porta continua assim por já estar boa. A folha agora é feita de montantes, travessas e painéis rebaixados que só se encostam. O giro foi testado a 30°, 60° e 100° sem tocar o `Frame`.

```
Door (Model)  PrimaryPart = Frame/DoorPivot  (base central da célula 4x8)
│  Attributes: IsOpen=false, IsLocked=false      Tag (CollectionService): "Door"
├─ Frame (Model)                       ← parte ESTÁTICA
│   ├─ HingeJamb  (Attachment "HingeAxis" na posição do eixo)
│   ├─ StrikeJamb, Header (entre os montantes), Threshold, StrikePlate
│   ├─ JambTrim{Hinge,Strike}{Front,Back}, HeaderTrim{Front,Back}  ← placas finas que só encostam no miolo
│   └─ DoorPivot (invisível, sem colisão, abaixo do piso)
└─ Leaf (Model)  PrimaryPart = HingePivot       ← parte MÓVEL (folha)
    ├─ HingePivot (invisível) = eixo de rotação, no canto da face +Z do lado da dobradiça
    ├─ StileLeft, StileCenter (Attachment "SoundEmitter"), StileRight  ← montantes verticais
    ├─ Rail{Bottom,Mid,Top}{L,R} (travessas), PanelBase{Lower,Upper}{L,R} (painéis rebaixados),
    │   PanelInset{Lower,Upper}{L,R}{Front,Back} (relevos que tocam o painel)
    ├─ HingeBarrel1..3, HingePinCap1..3, HingePlate1..3
    ├─ LatchBolt, PeepholeRim, PeepholeLens
    ├─ Handle_Front  (Model, face +Z)  ┐ BackPlate, Rose, Neck, Knob (Attachment "Interact_Front"/"Interact_Back"),
    └─ Handle_Back   (Model, face -Z)  ┘ KeyholeRound/Slot, DeadboltRose/Turn, LockLight (neon verde = destrancada)
```

**Como o sistema deve mexer na porta (decisão D-009):**
- **Abrir/fechar:** girar `Leaf` em torno do eixo com `Leaf:PivotTo(fechada * CFrame.Angles(0, -math.rad(ângulo), 0))`, animado com `TweenService`. O sinal **negativo** abre para o lado **+Z** (frente), e o `HingePivot` fica no canto +Z justamente para a folha não atravessar o batente. Testado: com 100° abertos não há sobreposição com o `Frame`, e a porta voltou à posição exata.
- Guardar o `CFrame` fechado ao iniciar (o `GetPivot()` da folha fechada).
- **Estado:** atributos `IsOpen` e `IsLocked` no modelo `Door`. O valor de ângulo, duração, som e distância do prompt vão num **ModuleScript de configuração** do sistema (regra de configs), não em atributos.
- **Interação:** `ProximityPrompt` nos attachments `Interact_Front` e `Interact_Back` (um por lado).
- **Trava:** trocar a cor do `LockLight` nos dois `Handle_*` (verde destrancada, vermelha trancada).
- **Som:** tocar no attachment `SoundEmitter` do `StileCenter` (na folha).
- **Encontrar portas:** `CollectionService:GetTagged("Door")`.
- **Por que sem `HingeConstraint`:** a folha fica ancorada e é movida por CFrame (previsível, sem física, sem jitter, combina com a regra de blocos ancorados). Se algum dia a porta precisar ser empurrada fisicamente, o attachment `HingeAxis` já está no lugar.
- **Só abre para +Z** por enquanto. Abrir para os dois lados pediria um segundo eixo no canto -Z (ou espelhar a porta ao posicioná-la).

## Convenções
[[00 - Guias/07 - Convenções de Código]]
