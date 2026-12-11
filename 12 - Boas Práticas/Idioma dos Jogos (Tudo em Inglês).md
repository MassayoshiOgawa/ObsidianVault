---
tipo: técnica
status: ativo
verificacao: verificado-pelo-usuário
criado: 2026-12-10
atualizado: 2026-12-11
tags: [roblox, regra, idioma, boas-práticas, localização]
---
# Idioma dos jogos: tudo em inglês

> **Regra do usuário, sem exceção (2026-12-10):** todo jogo que o usuário criar é feito **inteiramente em inglês**. O português só entra como uma camada à parte, quando o usuário pedir.

## A regra
1. **Todo texto que o jogador vê é escrito em inglês**: interface (botões, títulos, painéis), nomes de Tools e itens, mensagens, avisos, notificações, tutoriais, diálogos, placas no mundo, nomes de poções, armas, áreas etc.
2. **Sem exceção e sem "versão provisória em português".** Se estiver testando um sistema novo, o texto de teste também é em inglês.
3. **Português só por pedido explícito.** Quando o usuário terminar um jogo e disser algo como "crie uma tradução completa do jogo de inglês para português", aí sim se faz a tradução. Antes disso, nunca.
4. A tradução é uma **camada separada**: o inglês continua sendo o texto original (fonte), e o português é adicionado ao lado, sem substituir nem reescrever o inglês.

## O que esta regra NÃO muda
- **O Vault e a conversa com a IA continuam em português.** A regra vale para o texto que o jogador vê dentro do jogo, não para a documentação.
- Não é um pedido para renomear o que já existe sem o usuário pedir (ver "Estado nos projetos").

## Armadilha: a tradução automática do Roblox (descoberta em 2026-12-11)
O Roblox pode **traduzir sozinho** o texto do jogo para o idioma de quem joga. Visto no teste do usuário: as Tools `Delete` e `Move` apareceram na barra como **"Excluir"** e **"Mover"** (as outras, `Build`, `Stretch` e `Shape`, não mudam por serem iguais em português). No Studio, o `Name` das Tools está em inglês e `LocalizationService.RobloxLocaleId` é `pt-br`: **o texto original está certo; é o Roblox traduzindo**.
- **Causa:** configurações de localização do jogo (Creator Hub, página de Localização do jogo): **Use Translated Content** ligado e/ou idioma português ligado na aba **Languages** (Experience Strings & Products), mais a captura automática de texto (**ATC**), que guarda os textos da interface e os traduz.
- **Para ficar tudo em inglês de verdade:** o usuário desliga **Use Translated Content** (ou o português na aba Languages) e a captura automática, nas configurações de localização do jogo. É configuração da conta dele; a IA **não** altera.
- **Mais tarde, a tradução pedida pelo usuário** (regra 3) usa esse mesmo mecanismo: aí liga-se de propósito.
- **Teste sem tradução:** no Studio, `LocalizationService.ForcePlayModeRobloxLocaleId = "en-us"` faz o teste rodar em inglês (não mexido; só se o usuário quiser).

## Como a IA deve aplicar
- **Varredura antes de entregar:** depois de implementar algo com texto, rodar no Studio uma busca por `Text` de interface, `Name` e `ToolTip` das Tools, mensagens e `Name` em `BuildConfig`, em Edit e em Play (cliente), e conferir que não há português.
- Ao criar qualquer sistema com texto visível, escreva o texto em inglês desde a primeira versão.
- Ao registrar um sistema no Vault, descreva o texto do jogo **em inglês entre aspas** quando citar (ex.: o título mostra `BLOCK: <name>`), para o Vault e o jogo não divergirem.
- Se o usuário pedir algo cujo texto vem em português (ex.: "coloque o aviso 'Sem moedas'"), escreva a versão em inglês no jogo ("Not enough coins") e avise em uma linha.

## Sugestão da IA (não pedida pelo usuário)
Para a tradução futura ficar fácil, deixar os textos do jogo concentrados em um ModuleScript (por exemplo `Strings`) em vez de espalhados nos scripts, na mesma lógica da regra de configurações em um módulo só ([[00 - Guias/07 - Convenções de Código]]). Se o usuário concordar, vira decisão do projeto. Se a Roblox tem um sistema próprio de localização que valha usar, **verificar na documentação antes** (não verificado).

## Estado nos projetos
| Projeto | Situação |
|---|---|
| [[14 - Projetos/Base Invaders/00 - Visão Geral]] | Regra adotada (D-016). O painel já está em inglês (ex.: "Wood Block - 4x4 grid"). **Varredura de 2026-12-11** (Studio, Edit e Play): nomes e dicas das 5 Tools, painel, categorias, itens e mensagens estão em inglês; **não achei texto do jogador em português**. Restam nomes só de Explorer/lugar em português (`Vitrine de Modelos`, nome do lugar `Invasores da Base`) e comentários do `IslandGenerator`. As dicas de `Shape` e `Move` eram só o nome e viraram frases em inglês. Usuário relatou ter visto português em nomes de Tools: aguardando qual texto era |

Relacionados: [[12 - Boas Práticas/_Índice]], [[00 - Guias/01 - Onboarding de IA]], [[_LEIA-PRIMEIRO - Regras do Cofre]]
