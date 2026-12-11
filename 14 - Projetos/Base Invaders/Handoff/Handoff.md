---
tipo: handoff
status: ativo
verificacao: não-verificado
projeto: Base Invaders
numero: 1
criado: 2026-12-11
atualizado: 2026-12-11
resumo: Resumo das últimas conversas do Base Invaders para o próximo chat
tags: [roblox, handoff, continuidade, base-invaders]
---
# Handoff atual · Base Invaders (nº 1)

> **Se você é uma IA abrindo um chat novo:** esta nota resume as últimas conversas. Siga o [[00 - Guias/09 - Protocolo de Handoff]]: leia esta nota inteira, depois só o que ela mandar ler, **confira o Studio e o Git** (o que está aqui pode ter mudado) e responda ao usuário com um resumo curto do que entendeu e do próximo passo. **Não reabra decisões.**

## Em uma frase
A **Fase 1 (construção)** está quase fechada: colocar, apagar, esticar, limite de altura e limite por item funcionam e foram testados no PC; o usuário testou a construção no celular e **manteve o mapa**. Faltam pequenas conversas (P-014, P-017) e fechar o passo 1.2.

## O que foi feito nas últimas conversas (mais recente primeiro)
- **Vault reestruturado para escalar** (D-043): decisões agora têm **índice** em `03 - Decisões` e texto em `Decisões/` (20 por arquivo); perguntas em `Perguntas e Pendências`; ideias com tabela-resumo e texto em `Ideias/Detalhes/` (15 por arquivo); histórico antigo em `Histórico/`; construção dividida em 3 notas. Regras: [[00 - Guias/10 - Escala e Economia de Tokens]] (**buscar antes de ler**).
- **Protocolo de handoff** criado (este arquivo e o [[00 - Guias/09 - Protocolo de Handoff]]).
- **Sem limite de blocos** e limite **por item** preparado no código (campo `MaxPerPlayer`; hoje sem valores): D-042. Ver [[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção]].
- **Regra da câmera:** ataque em primeira pessoa travada, terceira só na construção: D-041.
- **Limite de altura** implementado e testado no Play (PC): Small 24, Medium 44, Big 56, do topo da plataforma: D-038.
- **Fluxo do jogador** (lobby em tela, construir, salvar, teste de validação, hostear) e **quantidades dos itens** registrados: D-039, D-040; nova Fase 5B no mapa.
- **Idioma:** Vault 100% em português, com checagem automática na auditoria ([[12 - Boas Práticas/Idioma do Vault (Somente Português)]]).
- **Mapa de Código** (índice de todos os scripts, remotos, pastas e tags): [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]].
- Passo 1.1 respondido: tamanho por progressão, formato de dados da base: D-036, D-037.
- Antes disso: sistema de construção (colocar, apagar, esticar), ilha, árvores, arbustos (87) e Vitrine de Modelos.

## Decisões novas (desde o commit a9e7b2b)
| ID | Resumo |
|---|---|
| D-043 | Vault preparado para crescer: índice + partes, orçamento de tamanho, `resumo:` |
| D-038 | Alturas 24/44/56; começa na Small; progressão na Fase 9 (por ora todos liberados para teste) |
| D-039 | Lobby é só uma tela; construir, salvar, **teste de validação**, hostear |
| D-040 | Quantidade só em torreta, mina, porta e arame; `BreakableBlock` por dinheiro |
| D-041 | Ataque em primeira pessoa travada; terceira só na construção |
| D-042 | Sem limite de blocos nem teto escondido; limite por item a decidir |

## Estado do Studio e do Git
- **Studio** (lugar "Invasores da Base"): o usuário salvou **antes** de eu implementar altura e limite por item. **Confirmar que ele salvou de novo (Ctrl+S).** Não testado: altura e limite por item no **celular**; plataformas Medium e Big (só existe a Small no mapa).
- **Vault (Git):** último commit conhecido `a9e7b2b`. **Depois dele há mudanças sem commit** (D-038 a D-043, altura, limite por item, câmera, protocolo de handoff, reestruturação do Vault). Conferir com `git status`. Regra permanente: commit do Vault = `git add -A` + commit + `git push origin main`, **quando o usuário pedir**.

## O que o usuário precisa fazer
- Salvar o lugar no Studio (Ctrl+S).
- Olhar a altura máxima no Studio ou celular e dizer se está certa.
- Responder P-014, P-017 e (na hora de implementar) P-015 e P-016.

## Perguntas abertas
P-014 (apagar devolve algo?), P-015 (teste de validação da base), P-016 (câmera: detalhes), P-017 (números do limite por item). Tudo em [[14 - Projetos/Base Invaders/Perguntas e Pendências]] (as decisões estão no índice [[14 - Projetos/Base Invaders/03 - Decisões]]). Perguntar **só na hora de implementar** cada sistema.

## Próximo passo imediato
Seguir o [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]]: fechar os itens que sobram do **1.2** (a maioria depende do usuário validar no celular) e então o **1.3** (formatos de bloco e novos tipos). Para responder "qual o próximo passo?", leia **só** o Mapa.

## Cuidados deste momento
- Responder **em português**; o usuário **dita por microfone** (palavras podem vir trocadas; ele me chama de Claude, Cláudia ou Cláudio).
- Texto que o jogador vê: **inglês**. Vault: **português**.
- **Nunca salvar nem publicar o lugar**; só o usuário (Ctrl+S). Não parar o Play que ele iniciou.
- Edição de script só em modo **Edit**. O `studio_id` pode mudar: rodar `list_roblox_studios`.
- Criações novas vão **em cima da Vitrine de Modelos** ([[14 - Projetos/Base Invaders/Sistemas/Vitrine de Modelos]]).
- Toda arquitetura e mecânica nova entra no Vault **no mesmo dia** (nota do sistema + Mapa de Código).

## Leia depois (só se a tarefa pedir)
[[14 - Projetos/Base Invaders/01 - Estado Atual]] · [[14 - Projetos/Base Invaders/03 - Decisões]] · [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]] · [[00 - Guias/01 - Onboarding de IA]] · [[14 - Projetos/Base Invaders/Handoff/_Índice dos Handoffs]]
