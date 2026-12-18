---
tipo: índice
status: ativo
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-18
resumo: Lista dos sistemas do Base Invaders, seus status e dependências
tags: [roblox, sistemas, índice, base-invaders]
---
# Índice dos sistemas · Base Invaders

Registro de **todos** os sistemas do projeto. Regras para adicionar: [[00 - Guias/04 - Como Adicionar um Sistema]].

## Pastas por área (2026-12-12)
Cada área tem as notas dos seus sistemas, as partes e o seu Mapa de Código. Esta nota lista tudo (as áreas não têm índice próprio).
- `Construção/`: construção, ferramentas, interface, salvar e carregar, Vitrine · [[14 - Projetos/Base Invaders/Sistemas/Construção/Mapa de Código - Construção|Mapa de Código]]
- `Itens e Combate/`: armas, porta, mina, arame farpado, torreta, escuridão e luz · [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Mapa de Código - Itens e Combate|Mapa de Código]]
- `Mapa e Cenário/`: ilha flutuante, árvores, arbustos · [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Mapa de Código - Mapa e Cenário|Mapa de Código]]
- `Lobby/`: tela do lobby (outro place) · [[14 - Projetos/Base Invaders/Sistemas/Lobby/Mapa de Código - Lobby|Mapa de Código]]
- `HUD e Partida/`: organização da tela, Start Match, pareamento · [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida|Mapa de Código]]

Área nova: `vault nova-nota "Sistemas/<Área>" "Sistema - X" --tipo sistema ...` e uma linha acima.

## Sistemas
| Sistema | Status | Verificação | Resumo |
|---|---|---|---|
| [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção|Construção]] | implementado (2026-12-10) | parcial (PC testado por mim; celular e usuário pendentes) | Interface por categorias, fantasma, grade própria por item, validação no servidor |
| [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Porta|Porta]] | implementado (2026-12-11) | parcial (testado por mim no PC com teclado real; usuário e celular pendentes) | Abrir/fechar e trancar/destrancar por prompt, giro para um lado só, tranca por lado, luz da trava (D-055) |
| [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Mina|Mina]] | implementado (2026-12-11) | parcial (testado por mim no Play; usuário, visual e celular pendentes) | Explode ao pisar, raio 18, dano 50 linear com raycast, quebra vidro, defensor leva 25% (D-059) |
| [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Arame Farpado|Arame farpado]] | implementado (2026-12-11) | parcial (testado por mim no Play; usuário, visual e celular pendentes) | Atravessável; lentidão de 70% e 5 de dano por segundo dentro; defensor leva 25% (D-060) |
| [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Torreta|Torreta]] | implementado (2026-12-11) | parcial (testado por mim no Play; usuário, visual e celular pendentes) | Gira 360° em 7 s, trava no atacante, 1,5 s e rajada de 34 por segundo (D-061) |
| [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Escuridão e Luz|Escuridão e luz]] | implementado (2026-12-11) | parcial (testado por mim no Play; usuário, visual e celular pendentes) | Lâmpada 2x1x2 destruída por tiro e mina (D-062); botão Dia/Noite removido (D-065) |
| [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Interface|Interface das ferramentas]] | implementado (2026-12-11) | parcial (testado por mim no Play; visual e celular com o usuário) | Painel com miniaturas 3D, barra de ferramentas própria e aviso (D-068) |
| [[14 - Projetos/Base Invaders/Sistemas/Construção/Vitrine - Modelos Candidatos|Modelos candidatos]] | implementado (2026-12-11) | parcial (z-fighting 0; o usuário escolhe) | 75 modelos na Vitrine: 15 portas, torretas, minas, arames e lâmpadas |
| [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Armas|Armas e primeira pessoa]] | em desenvolvimento (2026-12-11) | parcial (testado no Play com boneco) | Pistola e rifle, tiro automático, 100 de vida sem regeneração |
| [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Espectador Espelhado\|Espectador Espelhado]] | em-desenvolvimento (2026-12-17) |  | Quem morre vê exatamente o que o companheiro vê (câmera, braços, arma, HUD, shake) com o mouse livre; ViewState do cliente do espectado, retransmitido pelo servidor (D-211). |
| [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Dispenser\|Dispenser]] | em-desenvolvimento (2026-12-18) |  | Item hostil da loja: bloco 2x2x2 escondido que atira 10% da vida em quem ficar 1 s na sua linha (D-232) |
| [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Mapa Ilha Flutuante|Mapa - Ilha Flutuante]] | implementado (2026-12-10) | parcial (testado por mim no PC; o usuário ainda não viu; celular não testado) | Cenário: ilha flutuante de blocos com montanhas e 13 ilhas menores, gerada por ferramenta de edição |
| [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Árvores|Árvores]] | implementado (2026-12-10) | parcial (medidas e captura por mim; usuário vai avaliar) | 10 árvores de blocos (15 a 45 studs, largura 20 a 60, sem raízes), na margem norte da ilha; cor das folhas sorteada por script |
| [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Arbustos|Arbustos]] | implementado (2026-12-11) | parcial (medidas e capturas por mim; usuário vai avaliar) | 5 modelos de arbusto de blocos (`Workspace/Bushes`, na vitrine) e 90 espalhados pela ilha (`Workspace/BushesAroundMap`); cor da flor sorteada por script (6 cores) |
| [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Modelos Guardados (SavedModels)\|Modelos Guardados (SavedModels)]] | ativo (2026-12-17) |  | Pasta ReplicatedStorage/SavedModels: modelos da Vitrine que o usuário achou interessantes, guardados para skin ou outro uso; como guardar e usar (D-209). |
| [[14 - Projetos/Base Invaders/Sistemas/Construção/Vitrine de Modelos|Vitrine de Modelos]] | implementado (2026-12-11) | parcial (vista por captura; usuário vai avaliar) | Bloco no Workspace onde o Claude coloca tudo o que cria a pedido do usuário (D-034) |
| [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código|Mapa de Código]] | ativo (2026-12-11) | lido do Studio | **Consulta:** todo script, remoto, pasta e tag do projeto, com a nota de cada um |
| [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases\|Salvar e Carregar Bases]] | implementado (2026-12-12) |  | Salvar e carregar bases (Fase 5): 5 saves por jogador com nome e cor, autosave, DataStore, janela SAVES, portas fechadas e armas recarregadas ao carregar |
| [[14 - Projetos/Base Invaders/Sistemas/Construção/Vitrine - Animações de Hold do Prompt\|Vitrine - Animações de Hold do Prompt]] | em-desenvolvimento (2026-12-12) |  | 15 candidatos de animação de segurar (hold) do Proximity Prompt Reticle, na Vitrine de Modelos, para o usuário escolher pelo número |
| [[14 - Projetos/Base Invaders/Sistemas/Construção/Vitrine - Portas de Fuga e Alçapões\|Vitrine - Portas de Fuga e Alçapões]] | em-desenvolvimento (2026-12-17) |  | Catálogo numerado de 10 portas de fuga (I-069) e 10 alçapões (I-071) na Vitrine; só visuais, para o usuário escolher |
| [[14 - Projetos/Base Invaders/Sistemas/Construção/Vitrine - Estágios dos Blocos Quebráveis\|Vitrine - Estágios dos Blocos Quebráveis]] | em-desenvolvimento (2026-12-17) |  | 9 modelos 4x4x4 (3 conjuntos x 3 estágios de quebra) na Vitrine para o usuário escolher |
| [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Porta de Segurança Deslizante\|Porta de Segurança Deslizante]] | em-desenvolvimento (2026-12-17) |  | Item SecurityDoor 8x8x2 (vidro, Static fixo e Slider que desliza): fecha sozinha em partida quando um defensor passa para o outro lado e se afasta; não reabre até o fim (D-208). |
| [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Alçapão\|Alçapão]] | em-desenvolvimento (2026-12-17) |  | Item Trapdoor (alçapão 1 da Vitrine): E abre e fecha a tampa 90 graus, suave, sem trava ainda (D-209). |
| [[14 - Projetos/Base Invaders/Sistemas/Construção/Vitrine - Dispensers\|Vitrine - Dispensers]] | em-desenvolvimento (2026-12-18) |  | Os 10 desenhos candidatos do Dispenser na Vitrine (D-232); o 1 é o molde oficial |
| [[14 - Projetos/Base Invaders/Sistemas/Lobby/Sistema - Lobby (Tela Inicial)\|Lobby (Tela Inicial)]] | implementado (2026-12-12) |  | Tela do lobby (só interface, sem funções): ATTACK, BUILD BASE, LOADOUT, RANKED, painel da party, lista de jogadores, barra de status; copiada da imagem de referência; hover, intro e layout de celular com abas |
| [[14 - Projetos/Base Invaders/Sistemas/Lobby/Mapa de Código - Lobby\|Mapa de Código - Lobby]] | ativo (2026-12-12) |  | Scripts e objetos do place do lobby (placeId 104096778273519): LobbyGui, LobbyBackground, LobbyUIConfig, LobbyUIController |
| [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Matchmaking (Pareamento)\|Matchmaking (Pareamento)]] | em-desenvolvimento (2026-12-12) |  | Pareamento de atacantes com bases na fila: Start Match, fila por tempo, mínimo e máximo de atacantes, contagem e viagem; o que o usuário disse, o desenho, o que falta decidir |
| [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Organização da Tela (HUD)\|Organização da Tela (HUD)]] | em-desenvolvimento (2026-12-12) |  | Mapa de regiões da tela no place das ilhas (construção e partida): onde fica cada botão e painel, quando aparece, tamanhos; referência só de organização: Build a Boat for Treasure |
| [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida\|Mapa de Código - HUD e Partida]] | ativo (2026-12-12) |  | Scripts da organização da tela (menu com abas, Start Match, configuração da partida) no place das ilhas |
| [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida (Ajustes de D-134 a D-137)\|Mapa de Código - HUD e Partida (Ajustes de D-134 a D-137)]] | em-desenvolvimento (2026-12-12) |  | Ajustes de tela, menu, janelas e botões feitos em D-134, D-136 e D-137 (continuação do Mapa de Código - HUD e Partida) |
| [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Partida (Papéis, Timer e Fim)\|Partida (Papéis, Timer e Fim)]] | em-desenvolvimento (2026-12-12) |  | A partida de ataque: papéis, timer, diamante (pegar, carregar, soltar), mortes, espectador, vitória e derrota e volta ao Lobby (Fase 7B) |
| [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Economia (Moedas)\|Economia (Moedas)]] | em-desenvolvimento (2026-12-16) |  | Moedas dos jogadores: recompensa por partida, armazenamento e exibição (D-200) |
| [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Migração da UI para Elementos\|Migração da UI para Elementos]] | em-desenvolvimento (2026-12-17) |  | Regra D-204: UI feita com elementos; método, ferramenta UISnapshot e checklist das telas |
| [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - UI em Elementos (Estrutura e Como Mexer)\|UI em Elementos (Estrutura e Como Mexer)]] | ativo (2026-12-17) |  | Mapa de todas as telas feitas de elementos (nomes, caminhos, moldes), regras de como mexer, armadilhas e roteiro para criar ou mudar uma tela (D-204) |
| [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Checklist de Validação - 2026-12-17\|Checklist de Validação - 2026-12-17]] | em-desenvolvimento (2026-12-17) |  | O que o usuário deve testar do pacote de 2026-12-17 (D-207 a D-212), item por item, com o que esperar e o que foi ou não testado por mim. |
| [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Showcases de UI\|Showcases de UI]] | em-desenvolvimento (2026-12-17) |  | Quatro estilos alternativos de Match Setup, Menu e Lobby na Vitrine, alternados por ProximityPrompt (só UI) |

## Planejado (ainda não implementado; vindo das ideias)
Os sistemas abaixo saem das ideias do usuário; nenhum foi pedido ainda. Criar a nota de sistema só quando for implementar ([[00 - Guias/04 - Como Adicionar um Sistema]]).
- Matchmaking e party (I-010, I-006), papéis de atacante e defensor (I-011), ~~construção e blocos (I-002)~~ (implementado, ver tabela acima; falta remover bloco e formatos I-017), armadilhas e armas defensivas (I-003), invasão e defesa (I-004), granadas e flashbang (I-005), party (I-006), saque (I-007), salvar e carregar bases entre servidores (I-009), bloco de luz (I-012), óculos de visão noturna (I-013), classes e habilidades (I-014 a I-016), formatos de bloco (I-017), porta (I-018; modelo pronto, sem script).
- ~~Grade de construção 4x4~~ (2026-12-10): feita dentro do sistema de construção, com grade própria por item (D-014, D-018). A nota antiga dos testes continua só como referência: [[99 - Arquivo/Place2 (fase de testes)/01 - Estado Atual|arquivo]].

## Dependências
| Sistema | Depende de (dura) | Depende de (opcional) | Usado por |
|---|---|---|---|
| Construção | Input Action System, modelos em `Templates` | (nenhuma) | (porta, mina, arame e torreta, quando tiverem script) |
| Mapa - Ilha Flutuante | (nenhuma) | (nenhuma) | Construção (o chão onde se constrói; topo em y = 1) |
| Árvores | (nenhuma) | (nenhuma) | Mapa - Ilha Flutuante (quando forem colocadas) |
| Arbustos | (nenhuma) | (nenhuma) | Mapa - Ilha Flutuante (quando forem espalhados) |
| Vitrine de Modelos | (nenhuma) | (nenhuma) | Arbustos e todo modelo novo (ficam em cima dela) |

- [[14 - Projetos/Base Invaders/Sistemas/Combate/Combate - Análise dos Vídeos de Referência]]: Números medidos nos 17 vídeos de referência do combate em 1ª pessoa (bolinha roxa, balanço da arma, mira, recuo, passo, embalo, troca e recarga), em frações da altura da tela
- [[14 - Projetos/Base Invaders/Sistemas/Combate/Sistema - Combate em Primeira Pessoa]]: Combate em 1ª pessoa da partida: viewmodel com os braços do jogador, mira livre, recuo, recarga, momentum, poses em 3ª pessoa
- [[14 - Projetos/Base Invaders/Sistemas/Combate/Mapa de Código - Combate]]: Mapa de código, área Combate: todos os scripts, remotos, modelos e atributos do combate em primeira pessoa (caminho, tipo, onde roda, o que faz)
- [[14 - Projetos/Base Invaders/Sistemas/Combate/Combate - Como Fazer (Procedimento)]]: Procedimento do combate: arma nova, números, chaves (sem recuo, mira no centro, tiro sozinho, corrida), sons e como testar e medir no Studio
- [[14 - Projetos/Base Invaders/Sistemas/Combate/Combate - Modo Bolinha Roxa (Guardado)]]: Onde está e como religar a mira da bolinha roxa (mira livre, clique para atirar), guardada sem uso desde D-171
- [[14 - Projetos/Base Invaders/Sistemas/Opções e Otimização/Mapa de Código - Opções e Otimização]]: Scripts da otimização automática (OptimizerClient e módulos) e das opções do jogador (PlayerSettings, PlayerSettingsServer), desde 2026-12-17.
- [[14 - Projetos/Base Invaders/Sistemas/Opções e Otimização/Sistema - Otimização Automática]]: Otimização transparente, ligada por padrão (Settings desliga): módulos em ReplicatedStorage/Optimization; guia de navegação e de como criar um módulo novo (D-210).
- [[14 - Projetos/Base Invaders/Sistemas/Opções e Otimização/Sistema - Opções do Jogador]]: Opções do jogador na aba Settings: Optimization e MobileBuild (Legacy/Default); PlayerSettings, PlayerSettingsServer, construção no celular com CONFIRM (D-212).