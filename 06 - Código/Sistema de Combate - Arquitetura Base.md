---
tipo: técnica
seção: 06 - Código
tags: [roblox, combate, hitbox, servidor, mobile]
status: ativo
verificacao: verificado-pelo-usuário (versão simples, 2026-12-10)
criado: 2026-12-10
atualizado: 2026-12-10
---
# Sistema de Combate: arquitetura base

Modelo para todo combate melee dos próximos jogos. Primeira versão: soco com combo de 2 animações, hitbox visível (estilo Forsaken), dano e ragdoll. É **simples de propósito**: serve de base para evoluir (mais golpes, bloqueio, knockback, efeitos).

## Princípios
1. **Servidor decide tudo:** cooldown, combo, hitbox, dano. O cliente só dá a intenção (clicar/tocar).
2. **Uma Tool por golpe/arma, com a tag `CombatTool`.** `Tool.Activated` também dispara no servidor, então **não precisa de RemoteEvent nem LocalScript** para o ataque básico.
3. **Um ModuleScript de configuração** com tudo ajustável (dano, cooldown, tamanho e posição da hitbox, cores, tempos, ids de animação). Scripts só leem.
4. **Hitbox é uma caixa 3D parada no mundo**, criada no instante do golpe, que detecta Humanoids dentro dela e some depois de um tempo.
5. **Hitbox nasce no marcador da animação** (`KeyframeMarker "Hit"`), com um tempo de segurança (`HitTimeout`) caso o marcador falhe.
6. **Funciona em PC e celular** desde o início (ver abaixo).

## Estrutura de pastas (modelo)
| Local | Conteúdo |
|---|---|
| `ReplicatedStorage/Combat/CombatConfig` | **Todas** as configurações |
| `ReplicatedStorage/Combat/Animations/` | KeyframeSequences (fonte editável das animações) |
| `ServerScriptService/Combat/CombatServer` | Script de entrada: liga Tool→soco e Dummy→ragdoll por tags |
| `ServerScriptService/Combat/PunchService` | Cooldown, combo, toca animação, cria hitbox |
| `ServerScriptService/Combat/Hitbox` | Cria/detecta/remove a caixa |
| `ServerScriptService/Combat/Ragdoll` | Ragdoll R6 |
| `StarterPack/<Tool>` | Tool com tag `CombatTool`, `RequiresHandle=false` |
| `StarterPlayer/StarterCharacter` | Rig R6 que força R6 para todos |
| `Workspace/Hitboxes` | Pasta de runtime com as caixas visíveis |
| Dummies | Tag `CombatDummy` |

Novo golpe ou arma = novo módulo ao lado de `PunchService` + nova seção no `CombatConfig`. `Hitbox` e `Ragdoll` são reaproveitados.

## Fluxo de um soco
```
Clique/toque → Tool.Activated (servidor) → PunchService.tryPunch
  ├─ valida: Tool equipada, vivo, cooldown
  ├─ combo: índice 1→2→1…; zera se passar ComboResetTime sem socar
  ├─ toca animação (Animator do personagem, servidor)
  └─ no marcador "Hit" (ou HitTimeout): Hitbox.spawn(root.CFrame * Offset)
        ├─ GetPartBoundsInBox durante ActiveTime (Exclude: atacante + pasta Hitboxes)
        ├─ cada Humanoid vivo é atingido 1x por caixa → TakeDamage
        ├─ caixa vermelha → verde ao acertar
        └─ some após VisibleTime
Humanoid.Died (Dummy) → Ragdoll.apply
```

## Detalhes que importam
- **Detecção:** `Workspace:GetPartBoundsInBox(cframe, size, OverlapParams)`. Achar o alvo com `part:FindFirstAncestorOfClass("Model")` + `FindFirstChildOfClass("Humanoid")` (acessórios também resolvem para o personagem).
- **Caixa visual:** `Anchored=true`, `CanCollide/CanQuery/CanTouch=false`, `Neon`, transparência ~0.55. A caixa **não** pode atrapalhar raycasts nem a própria detecção.
- **Janela curta:** detectar só ~0.15 s (`ActiveTime`); a caixa pode ficar visível mais tempo (`VisibleTime`). São coisas diferentes.
- **Hitbox parada ou seguindo?** Foi escolhida *parada* no mundo (nasce na frente do jogador). Para seguir o jogador, atualizar o CFrame a cada Heartbeat.
- **Ragdoll R6 simples:** desancorar tudo, trocar cada `Motor6D` (menos `RootJoint`) por `BallSocketConstraint` com `Attachment`s em `C0`/`C1`, `Motor6D.Enabled=false`, `Humanoid.BreakJointsOnDeath=false` antes da morte. Dummies de teste começam **Anchored**.
- **Dano:** `Humanoid:TakeDamage(n)`.
- **R6 para todos:** o Game Settings não é alterável por script; usar `StarterPlayer/StarterCharacter` (R6) e também marcar R6 nas configurações do jogo.
- **Animação tocada pelo servidor** tem atraso igual ao ping. Padrão mais responsivo (futuro): cliente toca a animação na hora e o servidor só cria a hitbox.

## Mobile e PC
- `Tool.Activated` é tratado pela engine para **todos os dispositivos**: clique no PC, toque no celular. Arrastar a tela para mexer a câmera no celular **não** ativa a Tool (confirmado pelo usuário em teste). Isso vem da engine, não de código nosso.
- Sempre que o combate ganhar algo que dependa de dispositivo (mira, botão na tela, bloquear, esquivar), seguir [[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]]: núcleo no servidor sem saber o dispositivo + fluxos de entrada separados com guarda de modo.
- Botões de combate na tela (celular): seguir [[03 - Interface (UI)/Regra de Ouro - Responsividade Mobile]]; não colocar sobre os controles de movimento/pulo.
- Regra do usuário: **todo sistema deve funcionar em computador e celular**. Teste os dois.

## Como testar sem tocar a tela
- Play + `execute_luau` no Client: teleportar o personagem na frente do alvo, `humanoid:EquipTool(tool)`, `tool:Activate()`, ler `Humanoid.Health` do alvo e `Workspace.Hitboxes`.
- Ler as posições dos braços (`Torso.CFrame:ToObjectSpace(Arm.CFrame)`) para confirmar que a animação realmente moveu o corpo.

## Armadilhas
| Armadilha | Consequência |
|---|---|
| Confiar no cliente para dano/hit | Exploit |
| Hitbox sempre ativa durante toda a vida visível | Dano múltiplo/irreal |
| Esquecer `CanQuery=false` na caixa visual | Atrapalha raycasts |
| `ComboResetTime` curto demais no teste | O 2º golpe nunca aparece (testei com 1.05 s de intervalo e o combo voltou ao 1º) |
| Joint com `BreakJointsOnDeath=true` | O corpo se desmonta em vez de cair em ragdoll |
| Esquecer de tocar a animação no Animator do rig certo | Soco sem movimento |

## Próximos passos possíveis
Knockback, stun/hit-reaction, bloqueio, esquiva, efeitos e som no acerto, feedback de dano na tela, cliente tocando a animação (predição), hitbox seguindo o jogador, alvos de vários tipos, dano por golpe do combo.

Relacionados: [[05 - Animação/Animações de Combate (KeyframeSequence, IDs e Marcadores)]], [[06 - Código/Arquitetura de Scripts]], [[06 - Código/Server Authority]], [[12 - Boas Práticas/Segurança e Anti-Exploit]]
