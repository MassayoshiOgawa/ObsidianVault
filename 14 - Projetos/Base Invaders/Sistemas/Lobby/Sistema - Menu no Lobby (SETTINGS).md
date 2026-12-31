---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-31
atualizado: 2026-12-31
resumo: Botão SETTINGS do lobby (era RANKED): menu da base com SHOP e AJUSTES, fundo escuro, o que é cópia da partida e o que muda
tags: [roblox, sistema, base-invaders]
---
# Sistema - Menu no Lobby (SETTINGS)

## O que o usuário pediu (D-342, 2026-12-31)
O botão RANKED vira SETTINGS e abre, no meio da tela, o mesmo menu da base. Tudo o que está atrás escurece (preto a 60% de transparência) e volta ao normal ao sair. Sem aba SAVES; abre em AJUSTES, não em SHOP; nada que só faça sentido na base. Loja completa. Com PERSONALIZAR BOTÕES do celular e testes do criador. Botão cinza claro com letra branca.

## Como é
- **Botão:** `LobbyGui/Canvas/SettingsButton`, engrenagem feita de `Frame` (`Content/Gear`). Não abre enquanto o tutorial trava o lobby.
- **AJUSTES:** otimização automática, construção no celular (só toque), personalizar teclas (PC) ou botões (celular), som de abate, resgatar código, testes do criador (só o criador). **Ficaram fora:** voltar ao lobby, hora do dia, sair da base, sliders da noite.
- **SHOP:** itens de moeda e de Robux, no mesmo registro da partida (`PlayerEconomy_v1`): o que se compra no lobby aparece na base.
- **Fundo:** `MenuDimGui` (ordem 55, tela inteira, `DIM = 0.6`, 0,25 s) fica entre o lobby (50) e o menu (56) e segura os cliques.
- **Salvar rápido:** teclas, botões e opções gravam 1 s depois da mudança (na partida 3 a 5 s), porque o jogador pode viajar logo em seguida.
- **Personalizar botões no lobby:** não há personagem, então `HudSamples` põe botões de exemplo invisíveis e calcula o lugar padrão. No A16 as posições são iguais às da partida.

## Manter igual nos dois lugares
`ShopConfig`, `RobuxConfig`, `KillSoundConfig`, `EconomyService`, `CodeServer` (**código novo entra nos dois**), `Settings/Keybinds`, `Settings/PlayerSettings`, `UI/HudLayout`, `UiSound`. **Item novo na loja:** linha no `ShopConfig` e modelo sem scripts em `ReplicatedStorage/Build/Templates` do lobby, mais a tradução.

## O que muda no lobby (não copiar por cima)
- `ShopServer` pergunta ao `TutorialGate` (não ao `TutorialRules`); `KillSoundServer` só guarda a escolha; `CreatorServer` não mexe em base.
- `RobuxServer` é o único com `ProcessReceipt`; a compra de PARTY MAIOR é tratada pelo `PartyServer`, que já fazia isso.
- `UI/MenuShell` é uma versão própria: sem botão MENU, com o fundo escuro.
- `TutorialGate.reset` (botão ZERAR TUTORIAL) volta o registro do criador para "nunca fez".

## Como passar coisas de um Studio para o outro
O Studio recusa pedidos HTTP para o próprio computador. O que funciona: juntar tudo numa pasta, selecionar, Ctrl+C num Studio e Ctrl+Shift+V (colar dentro) no outro; conferir a contagem de objetos e apagar a pasta no fim.

## Testado (Studio, 2026-12-31, registro só na memória, 1 jogador)
- **PC e Galaxy A16 simulado:** abre em AJUSTES, fundo escurece e volta, compra com moedas grava.
- **Só no PC:** botões de trás não respondem, trocar tecla grava, código dá a vaga na party, zerar loja, zerar passes e comprar em modo teste, abrir com a busca rodando.
- **Só no A16:** editor de botões abre nos mesmos lugares da partida e avisa quando não salvou, TESTAR do som de abate toca, zerar tutorial, usar passes reais, limpar meus Robux, tela de loading cobre o menu aberto.

## Não testado
Compra real com Robux; SALVAR do som de abate e dos botões do celular no lobby (gravariam nos registros de verdade ou mudariam o arranjo do usuário); guardar as opções (não grava no Studio); levar opções e compras do lobby para a base no jogo publicado; visão de quem não é o criador; celular de verdade.

## Mudanças da D-343 (2026-12-31)

- Botão SETTINGS sem a engrenagem, texto centrado como os outros.
- Fundo escurecido em **80%** (`DIM = 0.2` no `UI/MenuShell` e `MenuDimGui/Shade`), era 60%.
- Abas: **AJUSTES à esquerda, SHOP à direita**; continua abrindo em AJUSTES.
- **Testado** no PC e no Galaxy A16 simulado. Só no lobby: o menu da partida não mudou.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas - Planejado]]
