---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-31
atualizado: 2026-12-31
resumo: Como o jogo aparece em português para contas brasileiras e como acrescentar frases
tags: [roblox, sistema, base-invaders]
---
# Sistema - Tradução para Português

## O que o usuário pediu
Tradução para brasileiros sem depender da automática do Roblox, só pelo idioma da conta (sem botão), mantendo em inglês LOADOUT, RANKED, PARTY e SHOP (D-324, D-326).

## Como funciona
- `ServerStorage/TranslationWords` (um em cada lugar): dicionário, uma linha por frase, `INGLÊS~PORTUGUÊS`. `{1}`, `{2}` são os pedaços que mudam; `\n` é quebra de linha.
- `build()` desse módulo grava `LocalizationService/PortugueseWords` (740 entradas na base, 101 no lobby). A tabela fica salva no lugar; nada roda em jogo.
- O Roblox troca só o que aparece (`LocalizedText`); o `.Text` continua em inglês, então nenhum script muda.
- Frase com letra minúscula também vale em maiúsculas sozinha. `{1:translate}` traduz o pedaço (nome de um bloco).
- Na parte `TUTORIAL`, `%s` vira TOQUE ou CLIQUE e as palavras de `COLORS` ganham cor. Texto com cor: a busca é pelo texto sem as marcas.
- Toda tela tem `AutoLocalize` ligado e `RootLocalizationTable` na nossa tabela (vence a tradução automática). Desligado só em nomes de jogadores e de saves.
- `UiFit`, `UiMotion` e `PromptClient` medem `LocalizedText`, para a caixa ter o tamanho do português.

## Texto novo no jogo (obrigatório)
1. Escrever em inglês no script ou na tela, como sempre.
2. Acrescentar a linha no `TranslationWords` do lugar certo.
3. Barra de comando: `require(game.ServerStorage.TranslationWords:Clone()).build()` e salvar o lugar.
4. Tela nova: apontar `RootLocalizationTable` para `PortugueseWords`.

## Armadilhas
- Mesmo parâmetro com tipos diferentes dos dois lados (`{1}` e `{1:translate}`) dá erro; o `build` iguala.
- O "Ç" em negrito pequeno parece "Q": usar "VAGA" em vez de "ESPAÇO" para lugar de save.
- No lobby, CONSTRUIR BASE não cabe no botão inclinado: ficou CRIAR BASE.
- Conta de Portugal também recebe esta tradução (chave `pt`).

## Testado e não testado
- Testado no Studio: telas de shop, saves, ajustes, construir, editar, configurar partida, prompt, tutorial (começo no A16), quadros de doação, lobby, loadout e busca; nenhum texto estourado.
- Não testado: conta de outro idioma num Play (o Studio não simulou; a tabela responde inglês para `en-us` e `es-es`), jogo publicado, partida completa em português.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas - Planejado]]
