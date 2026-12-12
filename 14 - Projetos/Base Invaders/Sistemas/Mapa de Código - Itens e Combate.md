---
tipo: referência
status: ativo
verificacao: lido diretamente do Studio em 2026-12-11 (lista de scripts, pastas, tags e remotos conferida por código)
criado: 2026-12-11
atualizado: 2026-12-11
resumo: Mapa de código, área Itens e Combate: porta, mina, arame farpado, torreta, lâmpada, estilo do prompt e armas (caminho, tipo, onde roda, o que faz, nota)
tags: [roblox, arquitetura, mapa-de-código, consulta, base-invaders]
---
# Mapa de Código - Itens e Combate

Parte de [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]] (dividido por área em 2026-12-11 para cada nota ficar pequena). Área: porta, mina, arame farpado, torreta, lâmpada, estilo do prompt e armas.

## Scripts
| Caminho no Studio | Tipo | Roda em | O que faz | Detalhe |
|---|---|---|---|---|
| `ServerScriptService/WeaponServer` | Script | Servidor | Armas: arma na mão, munição, recarga, cadência, raio e dano (só em inimigos); equipa e solta | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Armas]] |
| `ReplicatedStorage/Weapons/WeaponConfig` | ModuleScript | Ambos | Números das armas (amostra), teclas J/K/L/R, raio do círculo | idem |
| `ReplicatedStorage/Weapons/WeaponModels` | ModuleScript | Ambos | Monta a pistola e o rifle com peças (cabo `Grip`, ponta `Muzzle`) | idem |
| `ReplicatedStorage/Weapons/Remotes` | Folder | Ambos | `Equip`, `Fire`, `Reload` (cliente pede), `Tracer`, `HitConfirm` (servidor avisa) | idem |
| `StarterPlayer/StarterPlayerScripts/WeaponClient` | LocalScript | Cliente | 1ª pessoa, braços e arma, animações, círculo e tiro automático, HUD, botões de toque | idem |
| `StarterPlayer/StarterCharacterScripts/Health` | Script | Servidor | Vazio de propósito: sem regeneração de vida | idem |
| `ServerScriptService/DoorServer` | Script | Servidor | Porta funcional: prompts, abrir/fechar, trancar por lado, luz da trava, bloqueia fechar com jogador no vão | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Porta]] |
| `ReplicatedStorage/Build/DoorConfig` | ModuleScript | Ambos | **Só valores** da porta: ângulo, tempo, teclas, distâncias, textos (inglês), cores da luz | idem |
| `StarterPlayer/StarterPlayerScripts/DoorClient` | LocalScript | Cliente | Troca só o texto do prompt de trancar para quem está do lado errado | idem |
| `ServerScriptService/MineServer` | Script | Servidor | Mina: detecta o toque de um jogador nas peças do modelo com a tag `Landmine` e dispara a explosão uma vez | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Mina]] |
| `ServerScriptService/MineBlast` | ModuleScript | Servidor | A explosão: quebra vidro, raycast por parte do corpo, dano linear (defensor x0,25), destrói a mina | idem |
| `ReplicatedStorage/Build/MineConfig` | ModuleScript | Ambos | **Só valores** da mina: raio 18, dano 50, multiplicador do defensor, ids de vidro | idem |
| `ServerScriptService/WireServer` | Script | Servidor | Arame farpado: a cada 0,1 s vê quem está dentro da caixa de cada `BarbedWireBlock`; lentidão, dano por tique, volta ao normal ao sair | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Arame Farpado]] |
| `ReplicatedStorage/Build/WireConfig` | ModuleScript | Ambos | **Só valores** do arame: fator de velocidade 0,3, dano 5, intervalo 1 s, multiplicador do defensor | idem |
| `ServerScriptService/TurretServer` | Script | Servidor | Torreta: gira, detecta atacante por cone e raycast, trava, espera 1,5 s e atira com raycast e traçador | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Torreta]] |
| `ReplicatedStorage/Build/TurretConfig` | ModuleScript | Ambos | **Só valores** da torreta: 7 s por volta, alcance 80, cone 10°, 10 tiros por segundo, 3,4 de dano | idem |
| `ReplicatedStorage/Build/LightConfig` | ModuleScript | Ambos | **Só valores** da noite (nada lê hoje; para I-040 e I-041) e da lâmpada (provisórios) | idem |
| `ReplicatedStorage/Build/Templates/Lamp` | Model | Ambos | Molde da lâmpada 2x1x2 (item `Lamp`); cópia de mostruário em `Workspace/LampShowcase` | idem |
| `StarterPlayer/StarterPlayerScripts/PromptClient` | LocalScript | Cliente | Desenha o **estilo principal** do `ProximityPrompt` ("Reticle", D-056) para todo prompt com `Style = Custom` | [[12 - Boas Práticas/Estilo do ProximityPrompt (Reticle)]] |
| `ReplicatedStorage/Prompt/PromptConfig` | ModuleScript | Cliente | **Só valores** do estilo (cor, tamanhos, tempos); ao lado, `PromptTemplate` (peça com prompt pronto para clonar) | idem |
| `ServerStorage/PromptStyleCandidates/PromptStyles_13Candidates` | LocalScript (desligado) | — | Arquivo dos 13 candidatos de estilo | idem |

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]]
