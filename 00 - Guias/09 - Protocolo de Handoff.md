---
tipo: guia
status: ativo
verificacao: n/a
criado: 2026-12-11
atualizado: 2026-12-11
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

## Onde fica (exemplo: Base Invaders; troque pela pasta do jogo)
| O quê | Caminho |
|---|---|
| **Handoff atual** (sempre um só) | [[14 - Projetos/Base Invaders/Handoff/Handoff]] |
| **Histórico** (cópias dos anteriores) | `14 - Projetos/Base Invaders/Handoff/Histórico/` |
| Lista de todos | [[14 - Projetos/Base Invaders/Handoff/_Índice dos Handoffs]] |
| Modelo | `_Templates/Handoff` |
Para um **jogo novo**: criar `14 - Projetos/<Jogo>/Handoff/` com `Handoff.md` (a partir do modelo, `numero: 1`), `_Índice dos Handoffs.md` e a pasta `Histórico/`; e acrescentar o jogo na tabela de [[14 - Projetos/_Índice]] ([[_Templates/Novo Projeto]] já lista isso).

## Quando o usuário abre um chat novo (ler)
Se a primeira mensagem for um "oi", "vamos continuar", "próximo passo" ou qualquer pedido sobre o jogo, **antes de responder**:
1. Descobrir o jogo (seção acima) e ler o **Handoff atual dele** inteiro.
2. Ler só o que ele mandar ler (por exemplo o [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]] para o próximo passo). O restante do [[00 - Guias/01 - Onboarding de IA]] vale, mas **não** releia o Vault inteiro.
3. **Conferir a realidade:** `list_roblox_studios` (o id pode ter mudado), o `git status` e o último commit do Vault. O handoff é um resumo; **o Studio e o Git são a verdade**. Se divergir, corrigir o Vault.
4. Responder em **três ou quatro linhas**: onde estamos, o que falta o usuário fazer e o próximo passo. Perguntar o que ele quer fazer.

## Quando o usuário pedir "faça o handoff" (escrever)
A palavra é **handoff**; também vale "passagem", "resumo para o próximo chat" ou "vou abrir outro chat". Siga **todos** os passos, sem pedir explicação:
1. **Arquivar o atual.** Copiar `Handoff.md` para `Histórico/Handoff NNN - AAAA-MM-DD HHMM.md` (NNN = o `numero` dele, com três dígitos), mudando no cabeçalho `status: arquivado`. Nunca apagar nem sobrescrever o histórico.
2. **Levantar os fatos** (não escrever de memória do chat): ler `01 - Estado Atual`, `05 - Mapa do Projeto` (próximo passo), as linhas novas de `03 - Decisões` desde o último handoff, `git log -3` e `git status` do Vault, e `list_roblox_studios`. Se o Studio estiver aberto, conferir o que mudou.
3. **Reescrever** `Handoff.md` por inteiro, a partir do modelo (`_Templates/Handoff`): `numero` + 1, `atualizado` com a data. **Não acumular:** o handoff novo substitui o velho; o que ainda vale é repetido de forma curta, o que acabou sai.
4. **Registrar** a linha nova em `_Índice dos Handoffs` (número, data, uma frase).
5. **Rodar a auditoria** (guia 08) e corrigir os achados.
6. **Avisar o usuário** em poucas linhas: o handoff está pronto, o que ele precisa fazer antes de trocar de chat (salvar o lugar com Ctrl+S, testes pendentes) e se o Vault tem mudanças sem commit. Se ele já pediu commit, fazer commit e push do Vault (regra permanente).

## Como escrever bem (regras do conteúdo)
- **Curto:** cabe em uma tela e meia. Detalhe fica nas notas do Vault; o handoff **só aponta** com link (fonte única, [[00 - Guias/03 - Padrão de Documentação]]).
- **Só fatos verificados.** Se algo não foi testado, escrever "não testado". Não inventar.
- **Português** (regra do Vault, [[12 - Boas Práticas/Idioma do Vault (Somente Português)]]); nomes técnicos em inglês.
- **Sempre trazer:** uma frase de onde estamos; o que foi feito (mais recente primeiro); decisões novas com ID; estado do Studio e do Git; o que o usuário precisa fazer; perguntas abertas; **um** próximo passo; cuidados do momento.
- **Cuidados que quase sempre entram:** responder em português; o usuário dita por microfone; só ele salva o lugar (Ctrl+S); não parar o Play que ele iniciou; perguntar detalhes só na hora de implementar; criações novas vão na Vitrine de Modelos; commit do Vault sempre com push **quando ele pedir**.

## Por que há histórico
O usuário deixou a escolha comigo. Escolhi **guardar cada handoff antigo** porque o Vault nunca apaga conteúdo, um handoff pequeno custa quase nada e o histórico mostra a linha do tempo se alguém precisar saber "o que estávamos fazendo naquele dia". **Só o atual é lido** num chat novo, então o histórico não gasta tokens.

## Verificação
A auditoria do Vault tem a seção **Handoff**: para **cada** jogo em `14 - Projetos/` mostra o número e a data do handoff atual e a data do Estado Atual (para ver se ficou para trás, informativo) e **dá achado se algum jogo não tiver `Handoff/Handoff.md`**.

Relacionados: [[00 - Guias/01 - Onboarding de IA]], [[00 - Guias/05 - Como Atualizar a Documentação]], [[00 - Guias/08 - Auditoria do Vault]]
