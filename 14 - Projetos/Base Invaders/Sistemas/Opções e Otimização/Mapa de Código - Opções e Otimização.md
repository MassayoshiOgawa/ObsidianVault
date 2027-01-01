---
tipo: referência
status: ativo
verificacao: n/a
criado: 2026-12-17
atualizado: 2026-12-31
resumo: Scripts da otimização automática (OptimizerClient e módulos) e das opções do jogador (PlayerSettings, PlayerSettingsServer), desde 2026-12-17.
tags: [roblox, referencia, base-invaders]
---
# Mapa de Código - Opções e Otimização

Área criada em 2026-12-17 (D-210 e D-212). Notas do sistema: [[Sistema - Otimização Automática]] e [[Sistema - Opções do Jogador]].

| Caminho | Tipo | Onde roda | O que faz |
|---|---|---|---|
| `ReplicatedStorage/Settings/PlayerSettings` | ModuleScript |  | Definição das opções do jogador (Optimization, MobileBuild): padrões, valores permitidos, get, step e valid. |
| `StarterPlayer/StarterPlayerScripts/OptimizerClient` | LocalScript |  | Controlador da otimização automática: carrega os módulos e os roda 10 vezes por segundo (a cada quadro só conta o quadro, D-246), nível adaptativo por fps, liga e desliga pela opção, atributo OptimizerStats (D-210). O módulo DecorationCulling foi removido na D-246 (piorava o fps). |
| `ReplicatedStorage/Optimization/OptimizerConfig` | ModuleScript |  | Todos os números da otimização: módulos ligados, passos por segundo, nível adaptativo, efeitos distantes, miolos das paredes, sombra do chão (D-249), pedra escondida e pegadas tampadas (D-271). |
| `ReplicatedStorage/Optimization/Modules/FarEffects` | ModuleScript |  | Módulo: partículas, feixes, rastros, fogo e luzes do cenário (pastas em Folders) longe da câmera ficam desligados nesta tela; nunca efeito de luta (D-246). |
| `ServerScriptService/PlayerSettingsServer` | Script |  | Opções do jogador: valida SetSetting, grava os atributos Setting<Nome> e salva no DataStore PlayerSettings_v1 só fora do Studio (D-212). Separado do SettingsServer (BACK TO LOBBY). |
| `ReplicatedStorage/UI/HudLayout` | ModuleScript |  | Layouts dos botões do celular (D-245): dados, limites, conversão para pixels e aplicar num botão |
| `StarterPlayer/StarterPlayerScripts/HudEditorClient` | LocalScript |  | Editor dos botões do celular (D-245): arrastar, esticar, forma, 2 layouts, salvar e padrão |
| `ServerScriptService/HudLayoutServer` | Script |  | Lê, valida e salva os layouts dos botões (HudLayouts_v1, D-245) |
| `ServerScriptService/CreatorServer` | Script |  | Ferramentas só do criador: RESET SHOP ITEMS (CreatorResetShop, D-245), resetar Game Passes (CreatorPassTest, D-270), RESET TUTORIAL (CreatorResetTutorial, D-290), pular o tutorial (CreatorSkipTutorial, D-293) e CLEAR MY ROBUX (CreatorClearDonations, D-330) |
| `ReplicatedStorage/Optimization/Modules/WallCores` | ModuleScript |  | Módulo (D-249): um bloco de plástico liso escondido dentro de cada bloco sólido da base, para a placa de vídeo não pintar o que está atrás das paredes; só enquanto ninguém constrói; nunca na câmera livre de quem morreu; sai enquanto a câmera está dentro do bloco (D-271). |
| `ReplicatedStorage/Optimization/Modules/GroundShadows` | ModuleScript |  | Módulo (D-249): na partida, para quem está vivo, a terra e a pedra embaixo da grama (52 peças) deixam de projetar sombra nesta tela; a grama continua (Keep); volta tudo no fim, na morte ou ao desligar a opção. |
| `ReplicatedStorage/Optimization/Modules/HiddenGround` | ModuleScript |  | Módulo (D-271): as uniões de pedra e terra de dentro da ilha saem desta tela enquanto a câmera (e o personagem) não pode vê-las e voltam no mesmo quadro em que poderiam aparecer; mapa das células sem grama, sem raios; na dúvida a peça fica. |
| `ReplicatedStorage/Optimization/Modules/HiddenFootprints` | ModuleScript |  | Módulo (D-271): na partida, desliga a folha de pegadas que está atrás de um bloco sólido da base (as linhas da câmera aos 4 cantos cruzam o mesmo bloco); volta antes de aparecer e quando o bloco quebra, some ou anda. |
| `ReplicatedStorage/Optimization/Modules/FlatBoards` | ModuleScript |  | Módulo (D-343): de longe, cada placar de doação vira uma imagem só (CanvasGroup); de perto ou pela luneta volta ao normal. |

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
