---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-12
atualizado: 2026-12-24
resumo: Mapa de regiões da tela no place das ilhas (construção e partida): onde fica cada botão e painel, quando aparece, tamanhos; referência só de organização: Build a Boat for Treasure
tags: [roblox, sistema, base-invaders]
---
# Sistema - Organização da Tela (HUD)

> **Ponto de entrada** para qualquer mudança de interface no place das ilhas. Antes de criar ou mover um botão, painel ou contador, consulte o **mapa de regiões** abaixo e respeite-o. Se precisar de uma região nova, registre aqui (e uma decisão).
> **Visual:** o do usuário (D-069, skill `roblox-ui-estilo-usuario`). **Organização:** inspirada no Build a Boat for Treasure (D-118), **só a organização**, nunca o visual: [[13 - Referências Visuais/Prints/UI/UI - Organização da Tela (Build a Boat for Treasure)]].

## O que o usuário disse (2026-12-12)
- A UI está "meio bagunçada, os botões meio soltos"; quer dar uma organizada, inspirada na **organização** das prints do Build a Boat for Treasure (D-118). Ele jogava em **tela cheia no PC** (1920x1017), para dar noção de dimensão.
- Na referência: dinheiro no canto **inferior direito**; botão de **lançar na esquerda**, só **sem ferramenta na mão**; botão de **menu na direita**; o menu abre uma tela com **categorias em cima** (loja, salvos, times, configurações, torneios), bem organizada; segurando a ferramenta de construção, abre o **painel na esquerda**.
- **Painel de construção com o mesmo tamanho** em todas as categorias e ferramentas (construir, formas, girar...). Hoje o de Shapes é grande e o de Build é um retângulo pequeno. Usar o de **Shapes como tamanho e modelo principal**, uns **25% mais largo e 40% mais alto** (D-119).
- O botão de iniciar (Start Match, D-110) é o equivalente ao "lançar" na esquerda: abre um menu com as configurações da partida e, por último, **iniciar o teste** (D-120).
- O **botão de salvar vai dentro das configurações**; as configurações ficam num botão **no meio da tela, encostado à direita**, como o botão de menu da referência; ao apertar, aparece uma tela com as configurações e **categorias em cima** (D-121).

## Mapa de regiões (place das ilhas)
| Região | Elemento | Quando aparece | Estado |
|---|---|---|---|
| Esquerda, meio | **Start Match** (D-110, D-120, D-123) | Sempre (desde D-123) | feito (só a configuração; teste no próximo passo) |
| **Direita** (D-123), meio; no celular pendurado no topo, acima do botão de pular | **Painel de construção**, tamanho único (D-119) | Com ferramenta de construção | feito: 290x426 em todas |
| Direita, meio | **Botão de menu** (configurações e saves, D-121) | **Sem** ferramenta na mão (D-123: some com ferramenta e fecha o menu) | feito (a engrenagem e o SAVES do topo saíram) |
| Centro | **Menu aberto** com abas em cima (D-121) | Ao apertar o botão de menu | feito: abas SAVES e SETTINGS |
| Baixo, centro | Barra de ferramentas própria (teclas 1 a 5) | Sempre na construção | existe (D-068); no celular desceu 1,5 vez a própria altura (D-123) |
| Baixo, direita | Munição (ataque); no futuro o dinheiro (economia, Fase 9) | Com arma | existe (munição) |
| Topo direito | Lista de jogadores do Roblox | Sempre | do Roblox, não nossa |

## Respostas na implementação (2026-12-12, D-122)
- Menu: só as abas **SAVES** e **SETTINGS** (outras entram quando existirem); botão quadrado com **ícone desenhado + MENU**.
- **Start Match:** todos da party veem e podem apertar; se não for o dono, aparece um **pop-up na tela do dono** ("fulano quer começar"); só o dono configura, testa e inicia. Nesta etapa: só a **tela de configuração** (o teste vem depois).
- "Sem ferramenta" = nenhuma `Tool` equipada no personagem (as ferramentas de construção são `Tool` de verdade).
- Medida real (2026-12-12, Play, escala 1x): Shapes **232x304**, Build 324x228, Move 324x110, Resize 232x99, Remove 232x83. Alvo D-119: **290x426** para todas.

## Como ficou e testes (2026-12-12, Play no Studio, PC 1920x1022)
- Código: [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida]]. Para pôr algo novo no menu: `MenuShell.addTab(...)`; valores de tamanho e posição: `HudConfig`.
- **Testado por mim:** painel 290x426 nas 5 ferramentas (medido); Start Match aparece só sem ferramenta e some com ela; botão MENU no meio da direita; abas SAVES e SETTINGS com o conteúdo antigo; janela MATCH SETUP; servidor salva a configuração só do dono e troca mínimo e máximo invertidos; membro recebe "dono não está" e o aviso de espera; pop-up do dono com OPEN; aviso do servidor do BACK TO LOBBY abre o menu de verdade (MenuShell real) direto na aba SETTINGS, na confirmação. Sem erros no console.
- **Não testado:** cliques reais (a ferramenta de mouse não acerta a UI; a maioria das janelas eu abri forçando a visibilidade), arrastar o slider de verdade, celular de verdade (as contas de escala dizem que cabe em 749x323), dois jogadores reais.

## Mudanças de D-123 (2026-12-12)
- Painel de construção passou para a **direita** (no celular o joystick fica à esquerda). Com ferramenta na mão some o **MENU** (não mais o Start Match).
- **Celular:** a hotbar desceu (antes 96 px acima da borda; agora `96 - 1,5 x altura da hotbar`, mínimo 4); o painel fica pendurado no topo e diminui para o fundo ficar **acima do botão de pular** (lido do `TouchGui/JumpButton`). Os botões de arma de teste (PISTOL, RIFLE, RELOAD, DROP) **somem com ferramenta** e foram para a esquerda do MENU (sem sobrepor).
- Testado no Play com o emulador de celular do Studio (749x323): painel 148x217 acima do pulo, hotbar mais baixa, MENU sem sobrepor os botões de arma. PC: painel colado à direita.

## Mudanças de D-124 e D-125 (2026-12-12)
- **Prompt do diamante:** branco como o da porta (atributo `AccentColor` = branco no molde) e, no celular, mostra **HOLD** (segurar) em vez da letra E ou TAP (`PromptClient`: celular = `Touch` ou `PreferredInput` Touch; prompt com `HoldDuration` mostra HOLD). Testado no emulador: "HOLD / TAKE", cantos brancos.
- **Celular:** painel 25% mais alto, crescendo para cima a partir do mesmo fundo (acima do pulo), até o topo da tela (`HudConfig.TouchPanelGrow`); Start Match sobe meia altura, em Scale (`HudConfig.TouchStartLift`). No emulador 749x323 o painel já tocava o topo: cresceu só até a borda.
- **Textos +10%** em BuildGui, MenuGui (com as abas), MatchGui e WeaponGui pelo módulo `ReplicatedStorage/UI/TextScale` (`HudConfig.TextScale = 1.1`); textos do prompt 18 e 19.
- **Regra de Scale (D-017):** o HUD é desenhado em pixels a 1x e escalado pela tela com `UIScale` (D-069, skill de estilo); posições novas vão em Scale (ex.: o deslocamento do Start Match).

## Não dito
Imagem em cima do texto Start Match (provisório: um diamante desenhado); cargos na party (I-073).

## UI em elementos (D-204)

Desde 2026-12-17 toda a UI é feita de elementos salvos no lugar, não de código. Onde está cada tela, os moldes e como mexer: [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - UI em Elementos (Estrutura e Como Mexer)]].

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Interface]] · [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Matchmaking (Pareamento)]] · [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]]

## Z solta o mouse na partida e no fim (D-265, 2026-12-24)

- **Script:** `MouseUnlockClient`. Aviso no canto só com teclado e mouse; o texto troca entre soltar e prender.
- **Cursor:** o `CombatClient` esconde o cursor ao sacar a arma; com o mouse solto ele volta a aparecer.
- **Fim e revanche:** se o mouse já estava solto na partida, continua solto na tela final; a revanche começa com ele preso.
- **Testado no Play (PC, sozinho, tecla e clique simulados):** soltar e prender na partida, trocar de arma com ele solto, soltar na tela VICTORY e clicar em REMATCH, revanche presa, teste da base igual, sem aviso para o morto (estado simulado); 0 erros. **Não testado:** 2 jogadores, celular, jogo publicado.
- **Antes:** `OldTemplates_Backup/MatchSetupClient_D265_before`.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
