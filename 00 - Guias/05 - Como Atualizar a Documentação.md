---
tipo: guia
status: ativo
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-12
resumo: Checklist de atualização do Vault ao terminar qualquer tarefa
tags: [vault, guia, manutenção]
---
# 05 · Como atualizar a documentação

## Ritual ao terminar qualquer tarefa
Registre pelos comandos `vault` ([[00 - Guias/11 - Ferramenta do Vault]]): eles atualizam índice, faixa, histórico e data sozinhos. No fim: `vault auditar`.
- [ ] Os scripts e objetos mudados estão descritos na nota do sistema (`vault anexar NOTA "seção" -`; a data entra sozinha)?
- [ ] **Script novo tem linha no Mapa de Código** da área (`vault script CAMINHO Tipo "Roda em" "O que faz" --area <Área> --nota "Sistema - X"`)? Script citado só em texto não conta: o `vault conferir-studio` lê a 1ª coluna das tabelas. Script mudado: `vault codigo Nome` mostra a linha atual; `--substituir` a troca.
- [ ] O [[14 - Projetos/Base Invaders/01 - Estado Atual]] reflete o novo estado? Uma linha nova em **Histórico** (o Estado Atual guarda só as 6 últimas; as antigas vão para `Histórico/Estado Atual - Histórico`).
- [ ] Decisão tomada? Linha completa no arquivo da faixa em `Decisões/` **e** uma linha no índice [[14 - Projetos/Base Invaders/03 - Decisões]] (nova pergunta: [[14 - Projetos/Base Invaders/Perguntas e Pendências]]).
- [ ] **Tamanho:** alguma nota que mexi passou de 12 KB? Dividir ([[00 - Guias/10 - Escala e Economia de Tokens]]). Nota nova tem `resumo:` e linha no `_Índice`?
- [ ] Problema encontrado/resolvido? Na seção **Problemas e soluções** do sistema.
- [ ] Algo ficou incompleto ou não testado? Está escrito (em **Estado Atual** e na nota).
- [ ] O passo concluído foi marcado `[x]` com a data no [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]], e a tabela "Onde estamos" foi atualizada?
- [ ] Índices atualizados e links criados? (Auditoria: [[00 - Guias/08 - Auditoria do Vault]])

## Qual evento atualiza o quê
| Evento | Atualize |
|---|---|
| Criou/alterou/removeu script | Nota do sistema: scripts, fluxo, configuração; linha no `Mapa de Código - <Área>` (`vault script`; removido: "(removido em DATA)" na linha, nunca apagar) |
| Mudou estrutura de pastas do Studio | [[14 - Projetos/Base Invaders/02 - Arquitetura]] + notas afetadas |
| Mudou dependência entre sistemas | "Dependências" e "Usado por" dos dois lados + índice dos sistemas |
| Usuário validou/reprovou | `verificacao` e `atualizado`; Estado Atual |
| Bug aberto | Problemas conhecidos (Estado Atual + sistema) |
| Bug resolvido | Move para Problemas e soluções, com a causa |
| Ideia nova / concluída | `Ideias.md` ([[00 - Guias/06 - Padrão de Ideias]]) |
| Ferramenta ou skill nova instalada | Nota técnica da área (ex.: animação) com como conectar, limites e o que testou |
| Lugar do Studio salvo/publicado | Estado Atual (seção "Infraestrutura") |

## Corrigir sem apagar
- Informação errada: corrija no lugar. Se o erro mudou um entendimento, registre em Decisões.
- Informação possivelmente velha: adicione no topo `> ⚠️ DESATUALIZADO (data): motivo` e troque `status: desatualizado` até conferir.
- Substituição de um sistema/nota: manter a antiga com `status: descontinuado` + link para a nova.
- Remoção só com pedido explícito do usuário, e mesmo assim prefira `99 - Arquivo`.

## Mantendo o estado real
- Antes de documentar um sistema, abra o Studio e leia os scripts reais. Não confie só em notas antigas.
- Se o Studio não estiver disponível, **escreva isso** (`verificacao` e Estado Atual) e marque o que não foi reconferido.
- Mudanças feitas pelo usuário diretamente no Studio: ao notar divergência, atualize o Vault e registre no Histórico.

## Datas
Use sempre `AAAA-MM-DD`. Se não sabe a data de hoje, pergunte ou confira no ambiente. Nunca invente.
