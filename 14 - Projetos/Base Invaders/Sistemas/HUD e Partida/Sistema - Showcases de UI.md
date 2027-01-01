---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-17
atualizado: 2026-12-31
resumo: Quatro estilos alternativos de Match Setup, Menu e Lobby na Vitrine, alternados por ProximityPrompt (só UI)
tags: [roblox, sistema, base-invaders]
---
# Sistema - Showcases de UI

## O que o usuário pediu (2026-12-17)
- Showcases na Vitrine de Modelos; cada um recria Match Setup, Menu (abas Settings, Saves, Shop com itens fictícios) e Lobby com estilo totalmente diferente do atual (preto, cinza e amarelo), mudando também conceito, organização e posições.
- Querem paralelogramos e animações. O primeiro é pixelado; os outros livres.
- Só UI; funcionam apenas as abas Settings, Saves e Shop.
- Cada showcase é um ponto com ProximityPrompt: apertar mostra o Match Setup; de novo, o Menu; de novo, o Lobby; de novo fecha.
- Tamanhos iguais aos do jogo: o lobby cobre a tela; Match Setup e Menu têm o tamanho dos reais.

## Como está feito
- Os 4 temas (o usuário falou "quatro" e depois "três"; fiz 4): `Showcase1_Pixel` (Arcade, blocos com cantos em degrau, diamante pixelado), `Showcase2_Neon` (Michroma, paralelogramos magenta e ciano, sol synthwave), `Showcase3_Blueprint` (azul de planta, linhas brancas, radar girando), `Showcase4_Poster` (amarelo, bordas pretas com sombra, botões inclinados em escada).
- Telas em `ReplicatedStorage/UIShowcases/<Showcase>/{MatchSetup, Menu, Lobby}` (ScreenGuis com atributos `Kind`, `DesignW`, `DesignH`). Stands (pedestal, tela e prompt) em `Workspace/VitrineUI`, em cima da Vitrine.
- `StarterPlayerScripts/UIShowcaseClient` escuta só prompts com o atributo `Showcase`, clona a tela, escala (Lobby: palco 1280x720 com UIScale pela tela; Setup: regra do jogo; Menu: janela clonada da real) e liga hover, abas e animações.
- Animações por atributos do elemento: `Anim` = Bob, Blink, Pulse, Spin ou Scroll (com `AnimAmp`, `AnimPeriod`, `AnimPhase`, `AnimSpeed`, `AnimWrap`, `AnimAxis`).
- Paralelogramo em UI: frame com ClipsDescendants e uma faixa longa girada; os filhos precisam de ZIndex acima do preenchimento (correção feita em 2026-12-17: preenchimento em z menor).
- O gerador dos temas fica na memória do Studio (biblioteca `_G.UIB`), não no lugar; para mudar um tema é preciso reconstruir pelo código do tema.

## Testes
Play (2026-12-17): os 4 temas abrem Match Setup, Menu e Lobby; abas Settings, Saves e Shop trocam; animações rodam. Ajuste feito: nomes dos itens da loja do Neon e posição do "GRAB IT!" do Poster.

## Não dito
Qual estilo (se algum) será aplicado ao jogo real; manter ou apagar os showcases depois da escolha. Lembrar: a UI real segue o estilo D-069.

## Arquivado (D-343, 2026-12-31)

As telas e o script saíram do jogo para `ServerStorage/OldTemplates_Backup/UIShowcases_antes_D343`: eram 3.334 objetos mandados a todo jogador, e os pedestais já não existem. Nada foi apagado.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
