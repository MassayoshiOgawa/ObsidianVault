---
tipo: técnica
status: ativo
verificacao: varredura do Vault em 2026-12-11 (nenhum texto fora do português) e teste da verificação automática com notas de exemplo
criado: 2026-12-11
atualizado: 2026-12-11
seção: 12 - Boas Práticas
tags: [roblox, boas-práticas, idioma, vault, qualidade]
---
# Idioma do Vault: somente português

## A regra (pedido do usuário, 2026-12-11)
- **Toda a documentação do Obsidian Vault é em português** (do Brasil). Isso vale para notas, tabelas, decisões, ideias, comentários de explicação e títulos.
- **Ficam em inglês só os nomes e termos que precisam ser em inglês:** nomes de scripts, objetos e pastas do Studio (`BuildServer`, `Workspace/Trees`), nomes de funções, propriedades e serviços do Roblox (`PlayerGui`, `ContextActionService`), identificadores de código, e **os textos que o jogador vê no jogo** ([[12 - Boas Práticas/Idioma dos Jogos (Tudo em Inglês)]]). Quando o texto do jogo aparece numa nota, vai entre aspas ou crase, com a explicação em português ao redor.
- **Nunca** deixar frases em espanhol, chinês, russo, árabe ou outro idioma. O usuário avisou que isso pode escapar quando há um problema de código ou de codificação.

## Como esse erro acontece (para evitar)
1. **Colar saída de ferramenta ou mensagem de erro** do Studio, do PowerShell ou de uma página sem traduzir. Resumir em português e citar só o trecho técnico necessário, entre crases.
2. **Texto quebrado por codificação:** um acento vira "A com til" ou o losango com interrogação. Acontece ao gravar arquivo sem UTF-8 (ver abaixo).
3. **Copiar um trecho de documentação em outro idioma** e esquecer de reescrever.
4. **Script de escrita com erro de aspas ou de escape**, que grava um trecho pela metade ou fora de lugar.
5. **Um agente ou ferramenta que responde em outro idioma** e eu colo a resposta na nota.

## Como escrever sem errar
- Gravar notas **sempre em UTF-8** (no Python: `open(caminho, "w", encoding="utf-8", newline="")`; no PowerShell: `-Encoding utf8`).
- Escrever o texto **primeiro em português na minha cabeça e só depois no arquivo**; nunca "colar e traduzir depois".
- Ao citar uma mensagem de erro, **traduzir o sentido** e manter só o nome técnico em crase.
- Depois de editar o Vault, **rodar a auditoria** (guia 08): a seção "Idioma" avisa na hora.

## Como o Vault se protege (automático)
A auditoria `00 - Guias/Auditoria-Vault.ps1` tem a seção **Idioma** e avisa de:
| O que acha | Como acha |
|---|---|
| Chinês, japonês, coreano, russo, árabe ou tailandês | caracteres desses alfabetos em qualquer lugar da nota (inclusive em blocos de código) |
| Espanhol | `ñ`, `¿` ou `¡` no texto (fora de código) |
| Frase em inglês | linha com 6 ou mais palavras em que as palavras comuns do inglês superam as do português (fora de código, links e crases) |
| Texto quebrado por codificação | sequências como "A com til" seguida de símbolo, ou o losango com interrogação |
Falsos avisos são raros; ao aparecer um, **ler a linha** e corrigir ou, se for um termo técnico legítimo, pôr entre crases (o teste ignora crases e blocos de código).

## Estado em 2026-12-11
Varredura completa das 119 notas e arquivos do Vault: **nenhum** texto em espanhol, chinês ou outro idioma; os únicos caracteres incomuns são emojis da legenda de ideias e a marca de ordem de bytes do script de auditoria. A verificação automática foi testada com notas de exemplo (uma com chinês, espanhol e inglês, outra com texto quebrado) e depois apagadas.

Relacionados: [[00 - Guias/08 - Auditoria do Vault]], [[00 - Guias/03 - Padrão de Documentação]], [[12 - Boas Práticas/Idioma dos Jogos (Tudo em Inglês)]]
