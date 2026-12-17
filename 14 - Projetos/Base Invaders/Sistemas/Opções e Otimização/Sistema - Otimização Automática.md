---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-17
atualizado: 2026-12-17
resumo: Otimização transparente, ligada por padrão (Settings desliga): módulos em ReplicatedStorage/Optimization; guia de navegação e de como criar um módulo novo (D-210).
tags: [roblox, sistema, base-invaders]
---
# Sistema - Otimização Automática

## Pedido do usuário (2026-12-17)
Sistema de otimização completo e escalável, **transparente** ao jogador (ex.: árvores e arbustos não renderizam se ele não olha). **Ligado por padrão**; opção nas Settings para desligar. Documentado aqui para não precisar ler o código.

## Mapa rápido (onde está cada coisa)
| O quê | Onde |
|---|---|
| Controlador (carrega módulos, nível adaptativo, liga/desliga) | `StarterPlayer/StarterPlayerScripts/OptimizerClient` (LocalScript) |
| Todos os números | `ReplicatedStorage/Optimization/OptimizerConfig` |
| Técnicas (um ModuleScript cada) | `ReplicatedStorage/Optimization/Modules/*` |
| Opção do jogador | Settings > AUTOMATIC OPTIMIZATION, atributo `SettingOptimization` (ver [[Sistema - Opções do Jogador]]) |
| Verificação à mão | atributo do jogador `OptimizerStats` (texto: nível, fps e o que cada módulo está fazendo) |

## O que cada módulo faz
- **DecorationCulling**: cenário fora da vista não é desenhado. Pastas em `OptimizerConfig.DecorationCulling.Folders` (Workspace: `Trees`, `TreesAroundBig`, `BushesAroundMap` com distância máx. 420, `VitrineCandidatos` e `VitrineNovas` com 600). Uma "unidade" é cada filho direto (pasta dentro de pasta é aberta). Fora do cone da câmera + margem de 32 graus (e raio da unidade) ou além da distância máxima: `LocalTransparencyModifier = 1` nas peças. Histerese de 6 graus para voltar. Tudo a menos de 40 studs sempre aparece. Orçamentos por quadro: 1500 unidades reavaliadas e 900 peças alteradas (celular 600 e 450); o que aparece tem prioridade sobre o que some. Nada é apagado nem movido; só nesta tela.
- **FarEffects**: partículas, feixes, rastros, fogo, fumaça, brilhos e luzes a mais de 160 studs da câmera ficam desligados nesta tela e voltam a 88% da distância. Nunca mexe em `Workspace/PlacedItems` (lâmpadas, minas: pertencem às regras do jogo) nem em personagens. Só religa o que ele mesmo desligou e que continua desligado.
- **Nível adaptativo** (no controlador): abaixo de 45 fps por 3 s sobe um nível (distâncias x 0,8, 0,62, 0,45); acima de 57 fps por 8 s desce. Celular começa no nível 2.

## Ligar e desligar
Atributo `SettingOptimization` (padrão true). Desligar: o controlador chama `stop` de cada módulo e tudo volta a ser desenhado na hora; `OptimizerStats` vira "off".

## Como criar um módulo novo (sem mexer no controlador)
1. ModuleScript em `ReplicatedStorage/Optimization/Modules` com `Name`, `start(ctx)`, `step(ctx, dt)`, `stop(ctx)` (desfaz tudo) e `stats() -> string`.
2. `ctx` = `{ config, camera, scale (multiplicador de distância do nível), level, fps, touch }`.
3. Números novos em `OptimizerConfig` e uma linha em `Modules` (false desliga o módulo).
4. Um módulo que dá erro é desligado sozinho com um aviso no console; os outros seguem.
5. Registrar o módulo com `vault script ... --area "Opções e Otimização"` e numa linha da tabela acima.
Ideias de próximos módulos (não feitos): reduzir distância de sombras, desligar `CanTouch` de decoração, cortar animações de NPC longe, qualidade de material por distância.

## Testado (Play, 2026-12-17)
Com a opção ligada: 88/157 unidades escondidas olhando para -Z, mais ao virar; desligar zera tudo na hora (0 peças escondidas) e religar volta; `OptimizerStats` mostra nível, fps e módulos. **Nota honesta:** o Roblox já descarta o que está fora da tela; o ganho de verdade vem da distância (arbustos), das luzes e partículas e do nível adaptativo. **Não medido:** ganho real de fps e memória; efeito em celular de verdade; `FarEffects` não achou nenhum emissor neste mundo (0/0).

No código o comentário diz D-207 (o pacote do dia); a decisão é a D-210.

Relacionados: [[Mapa de Código - Opções e Otimização]]
