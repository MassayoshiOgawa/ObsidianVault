---
tipo: referência
status: ativo
verificacao: lido diretamente do Studio em 2026-12-11 (lista de scripts, pastas, tags e remotos conferida por código)
criado: 2026-12-11
atualizado: 2026-12-27
resumo: Mapa de código, área Itens e Combate: porta, mina, arame farpado, torreta, lâmpada, estilo do prompt e armas (caminho, tipo, onde roda, o que faz, nota)
tags: [roblox, arquitetura, mapa-de-código, consulta, base-invaders]
---
# Mapa de Código - Itens e Combate

Parte de [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]] (dividido por área em 2026-12-11 para cada nota ficar pequena). Área: porta, mina, arame farpado, torreta, lâmpada, estilo do prompt e o sistema antigo de armas. **As armas agora são o combate em primeira pessoa:** [[14 - Projetos/Base Invaders/Sistemas/Combate/Mapa de Código - Combate]] (desde 2026-12-13).

## Scripts
| Caminho no Studio | Tipo | Roda em | O que faz | Detalhe |
|---|---|---|---|---|
| ~~ServerScriptService/WeaponServer~~ (removido em 2026-12-13) | Script | Nenhum | Sistema antigo de armas: guardado desligado em `ServerStorage/CombatTools/OldWeaponSystem_Backup`; substituído pelo `CombatServer` | [[14 - Projetos/Base Invaders/Sistemas/Combate/Mapa de Código - Combate]] |
| `Workspace/TestDummies/DummyRespawn` | Script | Servidor | **Só para teste:** os 6 bonecos das armas (tag `WeaponDummy`) voltam 3 s depois de morrer; apagar a pasta `TestDummies` antes de lançar | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Armas]] |
| ~~ReplicatedStorage/Weapons/WeaponConfig~~ (movido em 2026-12-13) | ModuleScript | Ambos | Agora é a camada de compatibilidade do combate novo; a linha está em [[14 - Projetos/Base Invaders/Sistemas/Combate/Mapa de Código - Combate]] | [[14 - Projetos/Base Invaders/Sistemas/Combate/Mapa de Código - Combate]] |
| ~~ReplicatedStorage/Weapons/WeaponModels~~ (removido em 2026-12-13) | ModuleScript | Nenhum | Guardado no backup do sistema antigo; os modelos novos estão em `ReplicatedStorage/Combat/Models` | [[14 - Projetos/Base Invaders/Sistemas/Combate/Mapa de Código - Combate]] |
| ~~ReplicatedStorage/Weapons/Remotes~~ (removido em 2026-12-13) | Folder | Nenhum | Os remotos novos estão em `ReplicatedStorage/Combat/Remotes` | [[14 - Projetos/Base Invaders/Sistemas/Combate/Mapa de Código - Combate]] |
| ~~StarterPlayer/StarterPlayerScripts/WeaponClient~~ (removido em 2026-12-13) | LocalScript | Nenhum | Guardado desligado no backup do sistema antigo; substituído pelo `CombatClient` | [[14 - Projetos/Base Invaders/Sistemas/Combate/Mapa de Código - Combate]] |
| `StarterPlayer/StarterCharacterScripts/Health` | Script | Servidor | Vazio de propósito: sem regeneração de vida | idem |
| `ServerScriptService/DoorServer` | Script | Servidor | Porta funcional: prompts, abrir/fechar, trancar por lado, bloqueia fechar com jogador no vão; volta aberta ou trancada conforme SavedDoorState do save (D-189); D-237: ninguém usa porta durante o teste de validação, atacante que tenta abrir porta trancada na partida marca LockKnown (libera o tiro), destrancar limpa; sem a luz LockLight | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Partida (Papéis, Timer e Fim)]] |
| `ReplicatedStorage/Build/DoorConfig` | ModuleScript | Ambos | **Só valores** da porta: ângulo, tempo, teclas, distâncias, textos (inglês), cores da luz | idem |
| `StarterPlayer/StarterPlayerScripts/DoorClient` | LocalScript | Cliente | Troca só o texto do prompt de trancar para quem está do lado errado | idem |
| `ServerScriptService/MineServer` | Script | Servidor | Mina: detecta o toque de um jogador nas peças do modelo com a tag `Landmine` e dispara a explosão uma vez; toca o som ao desativar (D-252) | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Mina]] |
| `ServerScriptService/MineBlast` | ModuleScript | Servidor | A explosão: quebra vidro, raycast por parte do corpo, dano linear (defensor x0,25), avisa os clientes para o efeito (D-245), destrói a mina (no Start Test ela é reposta na hora, só com BaseTestActive; D-186) | idem |
| `ReplicatedStorage/Build/MineConfig` | ModuleScript | Ambos | **Só valores** da mina: raio 18, dano 50, multiplicador do defensor, ids de vidro | idem |
| `ServerScriptService/WireServer` | Script | Servidor | Arame farpado: a cada 0,1 s vê quem está dentro da caixa de cada `BarbedWireBlock`; lentidão, dano por tique, volta ao normal ao sair | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Arame Farpado]] |
| `ReplicatedStorage/Build/WireConfig` | ModuleScript | Ambos | **Só valores** do arame: fator de velocidade 0,3, dano 5, intervalo 1 s, multiplicador do defensor | idem |
| `ServerScriptService/TurretServer` | Script | Servidor | Torreta: gira, detecta atacante por cone e raycast, trava, espera 1,5 s e atira com raycast e traçador; D-242: grava os atributos AimUserId e Shots na torreta para os clientes tocarem os sons; D-249: a parte que gira é um corpo só (weldGun), então só uma peça se move e vai pela rede | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Torreta]] |
| `ReplicatedStorage/Build/TurretConfig` | ModuleScript | Servidor e cliente | Valores da torreta (giro, alcance, cadência, dano), nomes das peças fixas e da raiz da arma (GunRootName, D-249) e os sons (ids, volumes, distâncias; D-242) | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Torreta]] |
| `ReplicatedStorage/Build/LightConfig` | ModuleScript | Ambos | **Só valores** da noite (nada lê hoje; para I-040 e I-041) e da lâmpada (provisórios) | idem |
| `ReplicatedStorage/Build/Templates/Lamp` | Model | Ambos | Molde da lâmpada 2x1x2 (item `Lamp`); cópia de mostruário em `Workspace/LampShowcase` | idem |
| `StarterPlayer/StarterPlayerScripts/PromptClient` | LocalScript | Cliente | Desenha o **estilo principal** do `ProximityPrompt` ("Reticle", D-056) para todo prompt com `Style = Custom` | [[12 - Boas Práticas/Estilo do ProximityPrompt (Reticle)]] |
| `ReplicatedStorage/Prompt/PromptConfig` | ModuleScript | Cliente | **Só valores** do estilo (cor, tamanhos, tempos); ao lado, `PromptTemplate` (peça com prompt pronto para clonar) | idem |
| `ServerStorage/PromptStyleCandidates/PromptStyles_13Candidates` | LocalScript (desligado) | — | Arquivo dos 13 candidatos de estilo | idem |
| `ServerStorage/PromptStyleCandidates/PromptHoldCandidates_Archive` | LocalScript (desligado) | — | Arquivo das 15 animações de hold candidatas (D-137); o usuário escolheu a nº 14, CHARGE GLOW, que está no `PromptClient` (D-138). Antes era `StarterPlayerScripts/PromptHoldCandidates` | [[14 - Projetos/Base Invaders/Sistemas/Construção/Vitrine - Animações de Hold do Prompt]] |
| `ReplicatedStorage/Combat/Lib/ShotTargets` | ModuleScript | Servidor e cliente | Estruturas hostis que levam tiro (D-205): valores (mira, 1 tiro mina, 5 torreta, 2 tiros por estágio e 3 estágios do bloco), itemOf (mina, torreta, bloco e, D-237, porta trancada já descoberta com LockKnown), isDefender e canShoot (porta: só atacantes na partida) | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Torreta]] |
| `ServerScriptService/ShotTargetsServer` | ModuleScript | Servidor | Dano às estruturas: mina explode (ou só some se desativada), torreta 5 tiros, bloco quebrável com rachaduras por estágio e quebra, porta trancada descoberta quebra com os mesmos 8 tiros do bloco (D-237); no teste da base volta após 4 s. Chamado pelo CombatServer | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Torreta]] |
| `ServerScriptService/DispenserServer` | Script | Servidor | Dispenser (D-232): a cada 0,1 s vê a linha de 90 x 0,9 saindo do buraco; atacante com visão livre por 1 s leva 10% da vida máxima; recarga de 5 s; nunca machuca defensores nem o dono; só com TrapsLive | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Dispenser]] |
| `ReplicatedStorage/Build/DispenserConfig` | ModuleScript | Ambos | Só valores do Dispenser (D-232): alcance 90 (D-233), largura 0,9, trava 1 s, recarga 5 s, dano 10%, nomes das peças e do tiro | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Dispenser]] |
| `ServerStorage/_DispenserLib` | ModuleScript | Só no Studio (Edit) | Ferramenta que monta o modelo do Dispenser em 10 estilos (o 1 é o molde oficial); sem z-fighting (D-232) | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Dispenser]] |
| `StarterPlayer/StarterPlayerScripts/TurretSoundClient` | LocalScript | Cliente | Sons da torreta (D-242): giro em laço (só em teste e partida, sem alvo), aviso ao travar e um de 5 sons de tiro sem repetir o anterior; ids em Build/TurretConfig.Sounds | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Torreta]] |
| `ReplicatedStorage/Build/CameraMount` | ModuleScript | Ambos | Montagem da câmera (D-244): código chão/teto/parede + giro de 45°, molde por forma, pose do olho e ponto de vista | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Câmeras de Vigilância]] |
| `ServerScriptService/SurveillanceServer` | Script | Servidor | Estação de vigia (D-244): quem pode assistir e quais câmeras da base existem; aviso só com câmera colocada (D-245); remoto Surveillance | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Câmeras de Vigilância]] |
| `StarterPlayer/StarterPlayerScripts/SurveillanceClient` | LocalScript | Cliente | Tela das câmeras (D-244): câmera na lente, trocar (A/D) e sair (E), personagem parado, atalhos escondidos | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Câmeras de Vigilância]] |
| `StarterPlayer/StarterPlayerScripts/MineBlastClient` | LocalScript | Cliente | Efeito e som próprios da explosão da mina em cada tela (D-245) | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Mina]] |
| `ReplicatedStorage/GameSounds/SoundConfig` | ModuleScript | Cliente e Servidor | Ids, cortes, volumes e distâncias de todos os sons (D-251) | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Sons]] |
| `ReplicatedStorage/GameSounds/SoundKit` | ModuleScript | Cliente | Toca um conjunto sem repetir o anterior, com reaproveitamento de tocadores e emissores (API de áudio) | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Sons]] |
| `ServerScriptService/SoundEvents` | ModuleScript | Servidor | O servidor manda os clientes tocarem um conjunto num ponto, para todos ou para um jogador | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Sons]] |
| `StarterPlayer/StarterPlayerScripts/SoundClient` | LocalScript | Cliente | Passos por piso, pulo, pouso, escada, gemido, morte, fundo de dia e noite, e o que o servidor manda | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Sons]] |
| `ReplicatedStorage/FallConfig` | ModuleScript | Cliente e Servidor | Números do dano de queda (8 studs = 10%, +3,75% por stud) | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Sons]] |
| `ServerScriptService/FallDamageServer` | Script | Servidor | Dano de queda só na partida, com o som de osso; escada não conta | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Sons]] |
| `ServerScriptService/BreakableTestServer` | Script | Servidor | No teste da base deixa os blocos quebráveis quebrados (transparentes, sem colisão) e restaura no fim | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Armas]] |
| `ReplicatedStorage/KillSoundConfig` | ModuleScript | Ambos | Valores e textos do som de abate (D-269) | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Sons]] |
| `ServerScriptService/KillSoundServer` | Script | Servidor | Guarda o ID do som de abate e avisa os clientes quando uma arma elimina alguém (D-269) | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Sons]] |
| `StarterPlayerScripts/KillSoundClient` | LocalScript | Cliente | Toca o som de abate por até 2 s e controla o bloco KILL SOUND das configurações (D-269) | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Sons]] |
| `ReplicatedStorage/Build/MedkitConfig` | ModuleScript | Ambos | Valores do medkit (cura, zona, flutuação, giro, nome do som) (D-278) | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Medkit]] |
| `ServerScriptService/MedkitServer` | Script | Servidor | Coleta e cura do medkit na partida; a maleta volta no fim (D-278) | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Medkit]] |
| `StarterPlayer/StarterPlayerScripts/MedkitClient` | LocalScript | Cliente | Só a imagem: maleta do medkit flutuando e girando (D-278) | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Medkit]] |
| `Workspace/VitrineSonsMedkit/PlayOnPrompt` | Script | Servidor | Só na Vitrine e só no Studio: apertar E toca o candidato a som do medkit (D-278) | [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Medkit]] |

- **Armadilhas inertes (D-129):** `MineServer`, `WireServer` e `TurretServer` só agem quando `ReplicatedStorage:GetAttribute("TrapsLive")` é verdadeiro (teste da base e partida). Na construção a torreta só gira, a mina não explode e o arame não dá dano (a lentidão do arame continua). Durante o teste `MineBlast.isDefender` devolve falso para todos (`BaseTestActive`).

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]]
