---
tipo: guia
status: ativo
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-14
resumo: Árvore de decisão: em que pasta e nota registrar cada tipo de informação
tags: [vault, guia, estrutura]
---
# 02 · Onde registrar cada coisa

> **Antes de criar qualquer pasta ou nota nova:** regras de tamanho, índice e `resumo:` em [[00 - Guias/10 - Escala e Economia de Tokens]].

Árvore de decisão oficial. Se houver conflito com outra nota, **esta vale**. `<P>` = pasta do projeto, hoje `14 - Projetos/Base Invaders`.

## Regra de ouro: geral ou projeto?
- **Serve para qualquer jogo** (técnica, padrão, regra de boa prática) → conhecimento geral (`01` a `13`).
- **Menciona scripts, caminhos, valores ou decisões deste jogo** → projeto (`<P>`).
- Os dois podem existir: a nota do projeto **linka** a geral e não copia o conteúdo.

## Tabela de decisão
| O que aconteceu | Onde registrar | Modelo | Atualizar também |
|---|---|---|---|
| Novo sistema implementado | `<P>/Sistemas/<Área>/Sistema - <Nome>.md` (área nova = pasta nova, guia 10 regra 3) | `_Templates/Sistema de Jogo` | `_Índice dos Sistemas`, `01 - Estado Atual`, `03 - Decisões` se houve decisão |
| Sistema existente foi alterado | A nota do sistema (seções afetadas + `atualizado`) | | `01 - Estado Atual`; notas que o listam em "Usado por" |
| Bug ou problema encontrado e resolvido | Na seção **Problemas e soluções** da nota do sistema | | Se for lição geral, nota técnica em `12 - Boas Práticas` linkada |
| Problema ainda aberto | Seção **Problemas conhecidos** em `01 - Estado Atual` e na nota do sistema | | |
| Decisão arquitetural ou de design | Linha completa no arquivo da faixa do ID em `<P>/Decisões/` (20 por arquivo) **e** uma linha no índice `<P>/03 - Decisões.md`; pergunta aberta: `<P>/Perguntas e Pendências.md` | | Nota afetada linka o ID |
| Ideia do usuário | Linha na tabela de `<P>/Ideias/Ideias.md` **e** bloco no arquivo da faixa em `<P>/Ideias/Detalhes/` (15 por arquivo) | [[00 - Guias/06 - Padrão de Ideias]] | Nada mais |
| Ideia concluída | Mesmo arquivo: mudar status e data, **nunca apagar** | | `01 - Estado Atual` se foi relevante |
| O usuário validou algo | `verificacao` e data na nota do sistema | | `01 - Estado Atual` |
| Concluiu (ou cancelou) um passo do mapa | `<P>/05 - Mapa do Projeto.md` (marcar `[x]` com a data e atualizar "Onde estamos") | | `01 - Estado Atual` |
| O usuário pede o **handoff** (resumo para o próximo chat; **um por jogo**) | `<P>/Handoff/Handoff.md` + `Handoff - Detalhes Técnicos.md` do jogo do chat (os dois reescritos por inteiro, só o AGORA; depois `vault handoff-guardar` grava a cópia de cada em `Handoff/Histórico/`, um arquivo por handoff) | `_Templates/Handoff` e `_Templates/Handoff - Detalhes Técnicos` | `_Índice dos Handoffs`; ver [[00 - Guias/09 - Protocolo de Handoff]] |
| Mudou o estado do desenvolvimento | `<P>/01 - Estado Atual.md` | `_Templates/Estado Atual do Projeto` | |
| Técnica reaproveitável | Seção temática `01` a `12` | `_Templates/Nota de Técnica` | Índice da seção |
| Regra transversal de boa prática | `12 - Boas Práticas` | `_Templates/Nota de Técnica` | Índice `12` |
| Código reutilizável já testado | `06 - Código/Snippets/` | | Índice de Snippets |
| Imagem de referência | `13 - Referências Visuais/Prints/<categoria>/` | `_Templates/Print de Referência` | Índice da categoria |
| Plano de ferramenta ou integração futura | Seção temática, com `status: planejado` | | `01 - Estado Atual` (próximos passos) |
| Estrutura dos scripts mudou | `<P>/02 - Arquitetura.md` e nota do sistema | | |
| Conteúdo obsoleto | Mover para `99 - Arquivo/` ou marcar `status: desatualizado` | | Remover do índice, registrar em Decisões |
| Novo jogo | Nova pasta em `14 - Projetos/` copiando a estrutura do projeto atual | `_Templates/Novo Projeto` | `README`, `14 - Projetos/_Índice` |
| Mudou a estrutura do Vault | `<P>/03 - Decisões.md` do projeto ativo ou nota em `00 - Guias` | | `README`, guias afetados |

## Em caso de dúvida
1. Procure no Vault (Ctrl+Shift+F) por termos da informação. Se já existir, **atualize** em vez de criar.
2. Se continuar em dúvida entre dois lugares, escolha o mais específico (projeto) e linke a partir do outro.
3. Nunca deixe a informação só na conversa. Se vale lembrar, escreva.
4. Nunca crie pasta nova fora das descritas aqui sem registrar a decisão.

## Estrutura de um projeto
```
<P>/
├─ 00 - Visão Geral.md
├─ 01 - Estado Atual.md
├─ 02 - Arquitetura.md
├─ 03 - Decisões.md (índice) · Decisões/ · Perguntas e Pendências.md · Histórico/
├─ Sistemas/   (_Índice dos Sistemas + Mapa de Código; uma subpasta por área com as notas e o Mapa de Código da área)
├─ Histórico/  (Estado Atual - Histórico, Mapa - Fases Concluídas, Perguntas Respondidas)
├─ Imagens/    (webp, pelo vault imagem)
└─ Ideias/     (Ideias.md + Detalhes/)
```
