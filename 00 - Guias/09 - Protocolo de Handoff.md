---
tipo: guia
status: ativo
verificacao: n/a
criado: 2026-12-11
atualizado: 2026-12-14
resumo: Handoff por jogo: como ler ao abrir chat novo e como escrever quando o usuário pedir
tags: [vault, guia, handoff, continuidade, ia]
---
# 09 · Protocolo de Handoff

**Handoff** é um resumo curto das últimas conversas, escrito para o **próximo chat** continuar sem o usuário precisar explicar o contexto. Foi pedido pelo usuário em 2026-12-11, para gastar menos tokens: em vez de arrastar um chat enorme, abre-se um chat novo que lê o handoff.

## Cada jogo tem o seu handoff
O usuário pediu (2026-12-11) que **cada projeto de Roblox tenha o próprio handoff**, para não misturar jogos. Por isso o handoff **não fica na raiz**: fica **dentro da pasta de cada jogo**, em `14 - Projetos/<Jogo>/Handoff/`. Hoje existe um só jogo ativo ([[14 - Projetos/Base Invaders/Handoff/Handoff|Base Invaders]]). A lista de todos os jogos e do handoff de cada um está em [[14 - Projetos/_Índice]].

### Qual é o jogo deste chat? (descobrir sem perguntar, se der)
1. O usuário **disse o nome** do jogo: use esse.
2. Senão, olhe o **nome do lugar aberto no Studio** (`list_roblox_studios`) e compare com a coluna "Lugar no Studio" da tabela em [[14 - Projetos/_Índice]] (exemplo: o lugar "Invasores da Base" é o Base Invaders).
3. Senão, se só existe **um** jogo ativo, é ele.
4. Se ainda assim houver dúvida (dois jogos ativos ou nenhum casa), **pergunte ao usuário qual jogo**, em uma linha. Nunca leia nem escreva o handoff de outro jogo.
Quando o usuário pedir o handoff, ele é **sempre do jogo deste chat**; se o chat mexeu em dois jogos, faça **um handoff para cada**.

## Estrutura (decidida pelo usuário em 2026-12-14, D-175): UM atual + UMA PASTA de histórico, em todos os projetos
Em `14 - Projetos/<Jogo>/Handoff/` (exemplo: Base Invaders):
| O quê | Caminho | Regra |
|---|---|---|
| **Handoff atual, parte 1** | [[14 - Projetos/Base Invaders/Handoff/Handoff]] | **um só**; só o AGORA; reescrito por inteiro a cada handoff; ≤ 8 KB |
| **Handoff atual, parte 2 (técnica)** | [[14 - Projetos/Base Invaders/Handoff/Handoff - Detalhes Técnicos]] | **um só**; só o que vale agora; reescrito por inteiro; ≤ 6 KB; o que é permanente mora no Mapa de Código e nas dicas de teste, não aqui |
| **Pasta de histórico** | `Handoff/Histórico/` | **um arquivo por handoff**, nomes `Handoff NNN - AAAA-MM-DD HHMM.md` e `Handoff NNN - parte 2 - ....md`; só cresce; **nunca é lida num chat novo** |
| Lista de todos | [[14 - Projetos/Base Invaders/Handoff/_Índice dos Handoffs]] | uma linha por handoff, com o link do arquivo no histórico |
| Modelos | [[_Templates/Handoff]] e [[_Templates/Handoff - Detalhes Técnicos]] | |

**Vale para TODOS os projetos de `14 - Projetos/`** (o usuário pediu em 2026-12-14, D-175): cada projeto tem exatamente esta estrutura, e `vault novo-jogo` a cria; a auditoria dá achado se faltar a parte 2, a pasta `Histórico/` ou a cópia do handoff atual nela.
**Lido sempre: só os dois arquivos atuais.** `vault handoff-ler` imprime os dois de uma vez (ler assim evita abrir a pasta errada). Handoff antigo só quando o usuário pedir: `vault handoff-ler N`.
Para um **jogo novo**: `vault novo-jogo` já cria `Handoff/` (as duas partes, o índice e a pasta `Histórico/`); acrescente o jogo na tabela de [[14 - Projetos/_Índice]].

## Quando o usuário abre um chat novo (ler)
Se a primeira mensagem for um "oi", "vamos continuar", "próximo passo" ou qualquer pedido sobre o jogo, **antes de responder**:
1. Descobrir o jogo (seção acima) e ler o **handoff atual dele**: `vault handoff-ler` imprime a parte 1 e a parte 2 (são os **únicos** arquivos a ler). **Nunca abra a pasta `Histórico/`** num chat novo.
2. Ler só o que ele mandar ler (por exemplo o [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]] para o próximo passo). O restante do [[00 - Guias/01 - Onboarding de IA]] vale, mas **não** releia o Vault inteiro.
3. **Conferir a realidade:** `list_roblox_studios` (o id pode ter mudado), o `git status` e o último commit do Vault. O handoff é um resumo; **o Studio e o Git são a verdade**. Se divergir, corrigir o Vault.
4. Responder em **três ou quatro linhas**: onde estamos, o que falta o usuário fazer e o próximo passo. Perguntar o que ele quer fazer.

## Quando o usuário pedir "faça o handoff" (escrever)
A palavra é **handoff**; também vale "passagem", "resumo para o próximo chat" ou "vou abrir outro chat". Siga **todos** os passos, sem pedir explicação:
1. **Levantar os fatos** (não escrever de memória do chat): `vault inicio`, as decisões novas (`vault ultimas d`) desde o último handoff, `git log -3` e `git status` do Vault, `list_roblox_studios` e, se o Studio estiver aberto, o que mudou nele. O handoff anterior já está guardado em `Histórico/` (cada handoff é guardado ao ser escrito), então **nada se perde ao reescrever**.
2. **Reescrever `Handoff.md` INTEIRO** (modelo `_Templates/Handoff`): `numero` + 1, `atualizado` com a data, e **só o que aconteceu desde o handoff anterior e o que vale agora**. **Não acumular:** não copie seções do handoff velho; o que ainda vale é repetido em uma linha, o que acabou sai. Quem quiser o passado abre o Histórico.
3. **Reescrever a parte 2 (`Handoff - Detalhes Técnicos.md`) INTEIRA**, também só com o que vale agora (modelo `_Templates/Handoff - Detalhes Técnicos`). Nunca acrescentar seções "novidades do handoff nº N" por cima.
4. **Guardar no histórico:** `vault handoff-guardar "uma frase"`. Ele copia as duas partes novas para `Histórico/` (um arquivo por handoff e por parte) e atualiza a linha no `_Índice dos Handoffs`.
5. **Rodar a auditoria** (guia 08) e corrigir os achados.
6. **Avisar o usuário** em poucas linhas: o handoff está pronto, o que ele precisa fazer antes de trocar de chat (Ctrl+S, testes pendentes) e se o Vault tem mudanças sem commit. Se ele já pediu commit, `vault commit` (já faz o push).

## Como escrever bem (regras do conteúdo)
- **Curto:** cabe em uma tela e meia. Detalhe fica nas notas do Vault; o handoff **só aponta** com link (fonte única, [[00 - Guias/03 - Padrão de Documentação]]).
- **Só fatos verificados.** Se algo não foi testado, escrever "não testado". Não inventar.
- **Português** (regra do Vault, [[12 - Boas Práticas/Idioma do Vault (Somente Português)]]); nomes técnicos em inglês.
- **Sempre trazer:** uma frase de onde estamos; o que foi feito (mais recente primeiro); decisões novas com ID; estado do Studio e do Git; o que o usuário precisa fazer; perguntas abertas; **um** próximo passo; cuidados do momento.
- **Cuidados que quase sempre entram:** responder em português; o usuário dita por microfone; só ele salva o lugar (Ctrl+S); não parar o Play que ele iniciou; perguntar detalhes só na hora de implementar; criações novas vão na Vitrine de Modelos; commit do Vault sempre com push **quando ele pedir**.

## Por que há histórico
O Vault nunca apaga conteúdo. O **usuário pediu (2026-12-14)** que o handoff atual seja único e sem acúmulo, e que os antigos fiquem **numa pasta, um arquivo por handoff**. A pasta mostra a linha do tempo ("o que estávamos fazendo naquele dia") e **não gasta tokens**, porque só os dois arquivos atuais são lidos num chat novo.

## Verificação
A auditoria do Vault tem a seção **Handoff**: para **cada** jogo em `14 - Projetos/` mostra o número e a data do handoff atual e a data do Estado Atual (para ver se ficou para trás, informativo) e **dá achado se algum jogo não tiver `Handoff/Handoff.md`**.

Relacionados: [[00 - Guias/01 - Onboarding de IA]], [[00 - Guias/05 - Como Atualizar a Documentação]], [[00 - Guias/08 - Auditoria do Vault]]
