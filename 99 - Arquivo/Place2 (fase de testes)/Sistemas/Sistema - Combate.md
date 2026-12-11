---
tipo: sistema
status: arquivado
verificacao: verificado em Play (2026-12-10) + relato do usuário; animações não vistas por mim em câmera
criado: 2026-12-10
atualizado: 2026-12-10
dependências: [StarterCharacter R6, animações publicadas]
tags: [roblox, sistema, combate, place2]
---
> 📦 **ARQUIVADO (2026-12-10).** Este é o projeto de **testes** `Place2` (fase de estudo). **Não é o jogo Base Invaders**, que é um projeto novo e separado ([[14 - Projetos/Base Invaders/00 - Visão Geral]]). Mantido só como referência de técnicas e sistemas já testados; nada daqui vale para o Base Invaders sem o usuário pedir.

# Sistema - Combate

## Resumo
**implementado (versão simples)**. Soco com combo de 2 animações, hitbox 3D visível, dano, ragdoll nos Dummies. Feito para treino e como base de combates futuros.

> A explicação do modelo (princípios, fluxo, ragdoll, armadilhas, próximos passos) está em [[06 - Código/Sistema de Combate - Arquitetura Base]]. Esta nota registra **a instalação neste projeto**.

## Objetivo e finalidade
Aprender e deixar pronta a base de um combate melee: selecionar uma Tool, socar, ver a hitbox, acertar alvos, causar dano e derrubar o alvo.

## Descrição do funcionamento
1. O jogador equipa a Tool `Punch` (hotbar) e clica/toca.
2. A cada ativação, o servidor valida cooldown e decide o soco do combo (1 → 2 → 1...). Passou 1,0 s sem socar, volta ao 1º.
3. Toca a animação do soco no personagem.
4. No marcador `Hit` da animação nasce uma caixa vermelha parada à frente do jogador. Durante 0,15 s ela detecta Humanoids; cada alvo é atingido uma vez por caixa. A caixa vira verde ao acertar e some depois de 2 s.
5. Cada acerto tira 10 de vida. Dummy com vida 0 vira ragdoll e fica no chão.

## Arquitetura e organização interna
Servidor autoritativo, sem RemoteEvent e sem script de cliente. Uma Tool com tag aciona `PunchService`, que usa `Hitbox` e lê o `CombatConfig`. `Ragdoll` é chamado quando um Dummy morre.

## Scripts, módulos e objetos
| Caminho exato no Studio | Tipo | Executa em | O que faz |
|---|---|---|---|
| `ReplicatedStorage/Combat/CombatConfig` | ModuleScript | Ambos | **Todas as configurações** |
| `ReplicatedStorage/Combat/Animations/Punch1` | KeyframeSequence | (fonte editável) | Soco direito, 0,5 s, marcador `Hit` em 0,22 s |
| `ReplicatedStorage/Combat/Animations/Punch2` | KeyframeSequence | (fonte editável) | Soco esquerdo, 0,58 s, marcador `Hit` em 0,26 s |
| `ServerScriptService/Combat/CombatServer` | Script | Servidor | Liga Tool (`CombatTool`) → `PunchService` e Dummy (`CombatDummy`) → `Ragdoll` |
| `ServerScriptService/Combat/PunchService` | ModuleScript | Servidor | Cooldown, combo, animação, cria hitbox |
| `ServerScriptService/Combat/Hitbox` | ModuleScript | Servidor | Caixa visível, detecção, cor, remoção |
| `ServerScriptService/Combat/Ragdoll` | ModuleScript | Servidor | Ragdoll R6 com `BallSocketConstraint` |
| `StarterPack/Punch` | Tool (`RequiresHandle=false`, tag `CombatTool`) | Ambos | Aparece na hotbar |
| `StarterPlayer/StarterCharacter` | Model R6 | Ambos | Força R6 para os jogadores |
| `Workspace/Dummy` (×2) | Model R6, tag `CombatDummy` | Servidor | Alvos; começam ancorados |
| `Workspace/Hitboxes` | Folder (criada em runtime) | Servidor | Caixas visíveis |

## Dependências
| Depende de | Tipo | Como usa |
|---|---|---|
| `StarterCharacter` R6 | dura | As animações são R6 |
| Animações publicadas | dura | Ids no `CombatConfig.Punch.Combo[n].AnimationId` |
| Nenhum outro sistema do jogo | | |

## Usado por
Nenhum.

## Variáveis, tags, eventos e funções relevantes
| Nome | Onde | Descrição |
|---|---|---|
| `CombatConfig.Tags.Tool = "CombatTool"` / `.Dummy = "CombatDummy"` | Config | Tags do CollectionService |
| `PunchService.tryPunch(player, tool)` | `PunchService` | Entrada do soco |
| `Hitbox.spawn(cframe, size, attacker, settings, onHit)` | `Hitbox` | Cria e detecta |
| `Ragdoll.apply(model)` | `Ragdoll` | Solta o corpo |
| Marcador `Hit` (`HitMarkerName`) | Animações | Momento de criar a hitbox |
| `Tool.Activated` | `CombatServer` | Evento do clique/toque no servidor |
| `Humanoid.Died` | `CombatServer` | Dispara o ragdoll do Dummy |

## Fluxo de execução
Ver diagrama em [[06 - Código/Sistema de Combate - Arquitetura Base]].

## Comunicação cliente x servidor
Nenhum RemoteEvent. `Tool.Activated` replica para o servidor. A animação é tocada pelo servidor no `Animator` do personagem.

## Configurações e parâmetros (`CombatConfig`)
| Parâmetro | Valor atual | O que faz |
|---|---|---|
| `Punch.Damage` | 10 | Vida removida por acerto |
| `Punch.Cooldown` | 0.45 | Tempo mínimo entre socos |
| `Punch.ComboResetTime` | 1.0 | Sem socar por esse tempo volta ao soco 1 |
| `Punch.HitMarkerName` | `Hit` | Marcador que libera a hitbox |
| `Punch.Hitbox.Size` | 6 × 5 × 6 | Tamanho da caixa |
| `Punch.Hitbox.Offset` | `CFrame.new(0,0,-4)` | Posição relativa ao `HumanoidRootPart` (frente = -Z) |
| `Punch.Hitbox.ActiveTime` | 0.15 | Tempo detectando |
| `Punch.Hitbox.VisibleTime` | 2 | Tempo visível |
| `Punch.Hitbox.Color / HitColor` | vermelho / verde | Cores |
| `Punch.Hitbox.Transparency / Material` | 0.55 / Neon | Visual |
| `Punch.Combo[n].AnimationName / AnimationId / HitTimeout / Hitbox` | ver Config | Passos do combo; `Hitbox` opcional sobrescreve campos por soco |
| `Debug.ShowHitbox` | true | Esconde a caixa sem desligar a detecção |
| `Ragdoll.DefaultJointAngle / JointAngles / TwistAngle` | 70 / `{Neck=40}` / 45 | Limites das juntas |
| `Punch1` AnimationId | `rbxassetid://79364952063810` | Animação publicada |
| `Punch2` AnimationId | `rbxassetid://126488486094646` | Animação publicada |

## PC e celular
`Tool.Activated` é tratado pela engine para clique e toque; arrastar a câmera no celular não ativa a Tool (relato do usuário; comportamento da engine, **não** testado por mim em dispositivo). Se houver botões de combate na tela no futuro, usar o esquema de [[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]].

## Limitações conhecidas
- Animações simples; a 2ª foi considerada "estranha" pelo usuário.
- Animação tocada pelo servidor: atraso igual ao ping.
- Ragdoll só para modelos com tag `CombatDummy` (jogadores respawnam normalmente).
- PvP (jogador batendo em jogador) **não foi testado**.
- Sem som, efeitos de acerto, knockback, stun, bloqueio.
- A hitbox fica parada onde nasceu (não acompanha o jogador).

## Problemas e soluções
| Problema | Causa | Solução |
|---|---|---|
| Animação não registrava no Play | `RegisterActiveAnimationClip` só funciona em Play Solo | Usar animação **publicada** (ids no Config) |
| `Keyframe:AddMarker("Hit")` falhava | Recebe instância, não texto | `KeyframeMarker` com `Name = "Hit"` |
| `PoseEasingStyle.Quad` inexistente | Estilos são `Linear, Constant, Elastic, Cubic, Bounce, CubicV2` | Usar `Cubic` |
| 2º soco não aparecia no teste | Intervalo entre socos > `ComboResetTime` (1 s) | Socar com menos de 1 s entre eles |
| `generate_animation` não serve | Gera R15 e publica na conta | Animações criadas como KeyframeSequence R6 e publicadas pelo usuário |

## Melhorias futuras
[[99 - Arquivo/Place2 (fase de testes)/Ideias/Ideias]] (I-001, I-002, I-007 a I-010).

## Testes realizados
Em Play (2026-12-10): 11 socos em um Dummy (vida 100→0, 10 por acerto), 5 `BallSocketConstraint` no ragdoll, corpo no chão (torso y ≈ 0,75), segundo Dummy intacto. Com os ids publicados: a animação do `Punch1` tocou (braço direito foi à frente). **Não** vi o `Punch2` tocando nem o resultado em celular. Não reconferido depois de 2026-12-10 (Studio fechado).

Relacionados: [[05 - Animação/Animações de Combate (KeyframeSequence, IDs e Marcadores)]], [[99 - Arquivo/Place2 (fase de testes)/02 - Arquitetura]]
