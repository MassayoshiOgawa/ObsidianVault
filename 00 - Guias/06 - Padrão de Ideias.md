---
tipo: guia
status: ativo
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-10
resumo: Como registrar, numerar e concluir ideias do usuário
tags: [vault, guia, ideias]
---
# 06 · Padrão de ideias

Cada projeto tem **uma tabela-resumo de ideias**: `14 - Projetos/<Jogo>/Ideias/Ideias.md`, e o **texto completo** de cada ideia em `Ideias/Detalhes/Ideias I-001 a I-015` (15 por arquivo; ao passar de I-030 criar `Ideias I-031 a I-045`, e assim por diante). Os blocos `### I-xxx · título` ficam **nos arquivos de detalhes**; a tabela-resumo tem uma linha para cada um. É o backlog do usuário e **a memória de tudo que já foi pensado**.

## Regras
1. **Nunca apague uma ideia.** Nem a feita, nem a descartada. Só mude o status.
2. Toda ideia dita pelo usuário vai para o arquivo, mesmo vaga. Escreva com as palavras dele; não "melhore" o conteúdo sem avisar. Dúvidas ou detalhes tirados por você vão em **Notas**.
3. IDs sequenciais por projeto: `I-001`, `I-002`... Nunca reutilize.
4. Ideias sugeridas pela IA são registradas com `Origem: IA`, para ficar claro quem teve a ideia.
5. Ao concluir, marque `✅ feita`, preencha **Concluída** e linke o sistema/nota resultante.
6. Atualize a tabela-resumo do topo sempre que criar uma ideia ou mudar um status.

## Status (com ícone fixo)
| Ícone | Status | Quando |
|---|---|---|
| 💡 | ideia | Registrada, sem plano |
| 📌 | planejada | O usuário decidiu fazer, ainda não começou |
| 🛠️ | em andamento | Sendo implementada |
| ✅ | feita | Implementada (e linkada) |
| ⏸️ | pausada | Adiada por um motivo (escrever na nota) |
| ❌ | descartada | Decidiu-se não fazer (escrever o motivo) |

## Formato de cada ideia
```markdown
### I-007 · Título curto
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-10 |
| Concluída | |
| Relacionada a | [[...]] |

**Descrição:** o que o usuário quer, nas palavras dele.

**Notas:** detalhes, dúvidas, decisões. Novas anotações entram no fim, com data.
```

E uma linha na tabela-resumo no topo:
```markdown
| I-007 | Título curto | 💡 ideia | 2026-12-10 | |
```

## Como registrar quando o usuário disser uma ideia
1. Abra o arquivo de ideias do projeto atual.
2. Procure se a ideia já existe (mesmo com outras palavras). Se existir, adicione uma nota nela; não duplique.
3. Crie o próximo ID: bloco completo no fim do arquivo + linha na tabela.
4. Confirme ao usuário em uma linha: ID e título.

## Como marcar como feita
1. Troque o status na tabela e no bloco para `✅ feita`.
2. Preencha **Concluída** com a data e linke o sistema (`Relacionada a`).
3. **Não mova nem apague** o bloco. A ideia permanece na ordem original.

## Quando o projeto tem ideias que dependem de outras
Escreva em **Notas**: "Depende de I-003" (texto simples com o ID; link só para notas de sistema). Mantenha tudo no mesmo arquivo.

Modelo: [[_Templates/Ideias do Projeto]]. Arquivo do projeto atual: [[14 - Projetos/Base Invaders/Ideias/Ideias]].
