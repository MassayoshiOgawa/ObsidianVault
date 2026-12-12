---
tipo: guia
status: ativo
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-12
resumo: Passo a passo para documentar um sistema novo do jogo
tags: [vault, guia, sistemas]
---
# 04 · Como adicionar um sistema

Um "sistema" é uma funcionalidade com scripts e/ou objetos próprios (construção, combate, inventário, loja...). Cada um tem **uma nota própria** que o descreve de ponta a ponta.

## Antes de implementar
1. Leia [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]. O sistema (ou parte dele) já existe? Se sim, é alteração: ver [[00 - Guias/05 - Como Atualizar a Documentação]].
2. Leia [[14 - Projetos/Base Invaders/02 - Arquitetura]] e [[00 - Guias/07 - Convenções de Código]] para saber **onde** colocar scripts e como nomear.
3. Liste quais sistemas existentes você vai usar. Leia a nota de cada um (seção "Como outros sistemas usam").
4. Confirme as APIs (`get_best_practices`, docs). Planeje PC e celular desde o início. Todo texto visível ao jogador é em inglês ([[12 - Boas Práticas/Idioma dos Jogos (Tudo em Inglês)]]).

## Depois de implementar e testar
1. Crie `14 - Projetos/<Jogo>/Sistemas/<Área>/Sistema - <Nome>.md` (`vault nova-nota "Sistemas/<Área>" "Sistema - <Nome>" --tipo sistema ...`) a partir de [[_Templates/Sistema de Jogo]]. Preencha **todas** as seções que se aplicam; escreva "Não se aplica" ou "Desconhecido" quando for o caso. Dados vêm do **Studio real** (caminhos, nomes, valores), não da memória.
2. Registre no [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]: linha na tabela de sistemas (o `vault nova-nota` já põe) e, se houver dependências, na tabela de dependências.
2b. **Cada script novo ganha linha** no `Mapa de Código - <Área>`: `vault script CAMINHO Tipo "Roda em" "O que faz" --area <Área> --nota "Sistema - <Nome>"` (o `vault conferir-studio` confere por essas linhas).
3. Em **cada** sistema do qual o novo depende, adicione o novo em "Usado por".
4. Atualize [[14 - Projetos/Base Invaders/01 - Estado Atual]] com `vault estado "..."`: o que foi feito, o que ficou incompleto, próximos passos.
5. Se tomou decisão relevante (arquitetura, tecnologia, regra de design): `vault decisao "título" -` (faixa em `Decisões/` e índice [[14 - Projetos/Base Invaders/03 - Decisões]] de uma vez).
6. Se ao final aprendeu algo reaproveitável em outros jogos, escreva uma nota técnica geral (ver [[00 - Guias/02 - Onde Registrar Cada Coisa]]) e linke a partir do sistema. Não copie o conteúdo.
7. Se o sistema nasceu de uma ideia em `Ideias.md`, marque a ideia como ✅ feita e linke o sistema.
8. Rode `vault auditar` ([[00 - Guias/08 - Auditoria do Vault]]).

## Status inicial
- Sistema que só foi planejado: `status: planejado`. Nunca descreva o funcionamento como existente.
- Implementado mas não testado: `implementado` + `verificacao: não-verificado`.
- Testado por você: `verificacao: verificado` (com como e quando).
- Testado e confirmado pelo usuário: `verificado-pelo-usuário`.

## Sistema independente ou dependente
- Independente: deixe "Dependências: nenhuma" e ainda assim registre no índice.
- Dependências **duras** (o sistema quebra sem elas) vs **opcionais** (só melhora): separe as duas no índice.
- Nunca crie dependência circular. Se precisar, extraia o código comum para um módulo compartilhado e documente-o como infraestrutura em [[14 - Projetos/Base Invaders/02 - Arquitetura]].

## Arquivar um sistema
Não apague. Troque o `status` para `descontinuado`, escreva no topo por que e o que o substitui, registre em Decisões e, se estiver na pasta do projeto, mantenha a nota (o histórico é útil). Mova para `99 - Arquivo/` só se o usuário pedir.
