---
tipo: referência
status: ativo
verificacao: lido diretamente do Studio em 2026-12-11 (lista de scripts, pastas, tags e remotos conferida por código)
criado: 2026-12-11
atualizado: 2026-12-12
resumo: Mapa de código, área Construção: BuildServer, módulos `Build*`, ferramentas (Build, Delete, Stretch, Move), interface e a Vitrine (caminho, tipo, onde roda, o que faz, nota)
tags: [roblox, arquitetura, mapa-de-código, consulta, base-invaders]
---
# Mapa de Código - Construção

Parte de [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]] (dividido por área em 2026-12-11 para cada nota ficar pequena). Área: BuildServer, módulos `Build*`, ferramentas (Build, Delete, Stretch, Move), interface e a Vitrine.

## Scripts
| Caminho no Studio | Tipo | Roda em | O que faz | Detalhe |
|---|---|---|---|---|
| `ServerScriptService/BuildServer` | Script | Servidor | Recebe `PlaceItem`, `RemoveItem`, `StretchItem`, `MoveItem` e `RotateItem`; valida tudo (alcance, grade, base, altura, dono, espaço, apoio, limite por item, fichas de limite de taxa) e cria, apaga ou estica os itens em `Workspace/PlacedItems` | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildConfig` | ModuleScript | Ambos | **Só valores**: grade, alcance, limites provisórios (alcance, altura por plataforma, limite opcional por item), categorias, lista de itens, mensagens em inglês, parâmetros do esticar e do apagar | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildGrid` | ModuleScript | Ambos | Matemática da grade (centro, giro, pegada, altura `GridY`), `isOnBase`, **`isUnderHeightLimit` (altura máxima por plataforma)** e `validate` (regras de colocação) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildState` | ModuleScript | Cliente | Estado da construção: item escolhido, ferramenta equipada (`getTool`/`setTool`), se está ativo | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]]; **`categoryBelongsToTool`** e troca de categoria ao equipar `Shape` |
| `ReplicatedStorage/Build/BuildStretch` | ModuleScript | Ambos | Geometria e validação de esticar um bloco (eixo, sinal, comprimento, limites, obstáculos) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildMove` | ModuleScript | Ambos | Regras de mover e girar: caixa depois do giro, passos inteiros da grade, pivô girado | [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Ferramenta Mover e Girar]] |
| `ReplicatedStorage/Build/BuildPick` | ModuleScript | Cliente | "Qual item está sob este ponto da tela?" (para Delete e Stretch) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `ReplicatedStorage/Build/BuildTapDetector` | ModuleScript | Cliente | Distingue toque curto, arrasto e dois dedos | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `StarterPlayer/StarterPlayerScripts/BuildClient` | LocalScript | Cliente | Fantasma de colocação, entrada (mouse/toque), envio de `PlaceItem`, leitura da ferramenta equipada | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `StarterPlayer/StarterPlayerScripts/DeleteClient` | LocalScript | Cliente | Ferramenta Delete: contorno vermelho, clique (PC) ou dois toques (celular) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `StarterPlayer/StarterPlayerScripts/StretchClient` | LocalScript | Cliente | Ferramenta Stretch: seleção, 6 bolinhas, arrasto ao vivo (mouse e toque), previsão local e envio de `StretchItem` | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] |
| `StarterPlayer/StarterPlayerScripts/MoveClient` | LocalScript | Cliente | Ferramenta Move: seleção com contorno azul, setas (modo Move) e anéis (modo Rotate), arrasto com validação local | [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Ferramenta Mover e Girar]] |
| `StarterGui/BuildGui/BuildGuiController` | LocalScript | Cliente | **Interface das ferramentas (D-068; visual D-069: cantos quadrados, grafite e amarelo):** painel na borda esquerda com **tamanho fixo 290x426 para toda ferramenta (D-119)**, miniaturas 3D (ViewportFrame), abas de categoria numa linha em cima, etiqueta "2/5", barra de ferramentas própria (teclas 1 a 5, sem a mochila do Roblox), aviso; escala por `UIScale` | [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Interface]] |
| `ServerScriptService/SaveServer` | Script | Servidor | **Salvar e carregar bases (Fase 5, D-080/D-081):** DataStore `BaseSaves_v1`, autosave (60 s), salvar ao sair e ao fechar, ações da janela (Sync, New, Save, Load, Edit, Delete) com conferência e intervalo; modo memória só no Studio sem acesso às APIs | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ServerScriptService/BaseSerializer` | ModuleScript | Servidor | Itens do jogador para texto JSON (formato v1, 24 orientações) e de volta, em lotes; confere o formato ao carregar | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ReplicatedStorage/Build/SaveConfig` | ModuleScript | Ambos | **Só valores** do sistema de saves: 5 espaços, tempos, limite de tamanho, 8 cores, textos em inglês | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ReplicatedStorage/Save/Remotes` | Folder | Ambos | `SaveRequest` (cliente pede), `SaveState` (lista dos 5 saves) e `SaveMessage` (aviso curto) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ServerStorage/RefillWeapons` | BindableEvent | Servidor | O `SaveServer` avisa o `WeaponServer` para encher os carregadores depois de carregar | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ReplicatedStorage/UI/UIStyle` | ModuleScript | Cliente | Estilo de interface aprovado (D-069): cores, fontes, painel, slot, escala automática (da skill `roblox-ui-estilo-usuario`) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `StarterGui/SaveGui/SaveGuiController` | LocalScript | Cliente | Aba SAVES do menu (D-121; antes um botão no topo) com os 5 saves (nome, cor, LOAD, SAVE, EDIT, DEL com confirmação) | [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]] |
| `ServerStorage/OldBuildGui_Backup` (com `BuildGuiController_Old`, desligado) | Folder | (guardado) | A interface antiga (Panel, Toast, modelos de botão) e o script antigo desligado | idem |
| `Workspace/VitrineCandidatos` | Folder | (só visual) | 75 modelos candidatos numerados de 1 a 15 por item, sem scripts nem tags | [[14 - Projetos/Base Invaders/Sistemas/Construção/Vitrine - Modelos Candidatos]] |

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]]

- **Travas do teste (D-128):** `BuildServer` ignora colocar, apagar, esticar, mover e girar enquanto o jogador tem o atributo `InBaseTest`.
