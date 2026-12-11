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
A **Fase 1 (construção)** está quase fechada: colocar, apagar, esticar, limite de altura e limite por item funcionam e foram testados no PC; o usuário testou a construção no celular e **manteve o mapa**. Falta o usuário olhar z-fighting e as pequenas conversas (P-014, P-017); o próximo passo é o 1.3 (formatos do bloco).

## O que foi feito nas últimas conversas (mais recente primeiro)
- **Ferramenta Move** (mover e girar) implementada: modos Move e Rotate, contorno azul, setas e anéis, passo da grade, para no último válido, giro horizontal e de cabeça para baixo: D-049, D-050. Ver [[14 - Projetos/Base Invaders/Sistemas/Construção - Ferramenta Mover e Girar]]. Testado por mim no Play (mouse real); o usuário ainda não testou. Dicas de teste: [[12 - Boas Práticas/Testar no Studio (Dicas e Armadilhas)]].
- **Treliça virou item separado e escalável** (D-047, D-048): `TrussPart` 2x2x4, grade 2, limite 10 (confirmado), categoria Utilities (ferramenta Build).
- **Formatos do bloco (1.3)** implementados: ferramenta `Shape`, slab, rampa e escada em madeira, pedra e vidro (visual aprovado pelo usuário); slab segue a mira; menu mostra só as categorias da ferramenta equipada: D-044, D-045, D-046. Ver [[14 - Projetos/Base Invaders/Sistemas/Construção - Formatos e Ferramenta Shape]]. Testado por mim no Play (PC), **não** pelo usuário.
- **Z-fighting das árvores** corrigido (0 pares coplanares medidos); o usuário ainda vai confirmar com os olhos.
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

## Decisões novas (desde o handoff anterior: este é o nº 1)
| ID | Resumo |
|---|---|
| D-050 | Ferramenta Move implementada (modos, setas e anéis, passo da grade, para no último válido) |
| D-049 | Mover e girar: giro horizontal e de cabeça para baixo; todos os itens do dono; esticados também |
| D-048 | Treliça escalável (`TrussPart`); limite 10 confirmado |
| D-047 | Treliça é item separado 2x2x4, grade 2, com limite |
| D-046 | Formatos implementados: `Shape`, categoria `Shapes`, slab/rampa/escada |
| D-045 | Shape coloca bloco novo; slab segue a mira; treliça escolhida entre modelos; mover/girar depois |
| D-044 | Quatro formatos por ferramenta Shape; outra ferramenta para mover e girar (I-025) |
| D-043 | Vault preparado para crescer: índice + partes, orçamento de tamanho, `resumo:` |
| D-038 | Alturas 24/44/56; começa na Small; progressão na Fase 9 (por ora todos liberados para teste) |
| D-039 | Lobby é só uma tela; construir, salvar, **teste de validação**, hostear |
| D-040 | Quantidade só em torreta, mina, porta e arame; `BreakableBlock` por dinheiro |
| D-041 | Ataque em primeira pessoa travada; terceira só na construção |
| D-042 | Sem limite de blocos nem teto escondido; limite por item a decidir |

## Estado do Studio e do Git
- **Studio** (lugar "Invasores da Base"): o usuário salvou **antes** de eu implementar altura e limite por item. **Confirmar que ele salvou de novo (Ctrl+S).** Não testado: altura e limite por item no **celular**; plataformas Medium e Big (só existe a Small no mapa).
- **Vault (Git):** enviado ao GitHub em 2026-12-11 até D-048 (formatos, treliça e árvores incluídos) no commit seguinte a `b323623`; conferir com `git log -3` e `git status`. Conferir com `git log -3` e `git status`. Regra permanente: commit do Vault = `git add -A` + commit + `git push origin main`, **quando o usuário pedir**.

## O que o usuário precisa fazer
- Salvar o lugar no Studio (Ctrl+S): **altura, limite por item, árvores corrigidas e formatos/Shape ainda não estão salvos**.
- **Testar as ferramentas Shape e Move e a treliça** (escalar, empilhar, limite 10; mover e girar com setas e anéis; ver o visual das setas).
- Confirmar no Studio que as árvores não piscam mais (corrigi o z-fighting delas em 2026-12-11); fecha a caixa "ancorados e sem z-fighting" do 1.2. Salvar o lugar (Ctrl+S) depois.
- Responder P-014 e P-017 e, na hora de implementar, P-015 e P-016.

## Perguntas abertas
P-014 (apagar devolve algo?), P-015 (teste de validação da base), P-016 (câmera: detalhes), P-017 (números do limite por item). Tudo em [[14 - Projetos/Base Invaders/Perguntas e Pendências]] (as decisões estão no índice [[14 - Projetos/Base Invaders/03 - Decisões]]). Perguntar **só na hora de implementar** cada sistema.

## Próximo passo imediato
**1.3 · restante:** o usuário testa `Shape`, `Move` e treliça; depois novos tipos de bloco, bloco quebrável e bloco de luz. O usuário já testou a construção no celular (sem problemas relatados), manteve o mapa e a altura está feita. Perguntas de implementação só na hora. Fonte: [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]].

## Cuidados deste momento
- Responder **em português**; o usuário **dita por microfone** (palavras podem vir trocadas; ele me chama de Claude, Cláudia ou Cláudio).
- Texto que o jogador vê: **inglês**. Vault: **português**.
- **Nunca salvar nem publicar o lugar**; só o usuário (Ctrl+S). Não parar o Play que ele iniciou.
- Edição de script só em modo **Edit**. O `studio_id` pode mudar: rodar `list_roblox_studios`.
- Criações novas vão **em cima da Vitrine de Modelos** ([[14 - Projetos/Base Invaders/Sistemas/Vitrine de Modelos]]).
- Toda arquitetura e mecânica nova entra no Vault **no mesmo dia** (nota do sistema + Mapa de Código).

## Leia depois (só se a tarefa pedir)
[[14 - Projetos/Base Invaders/01 - Estado Atual]] · [[14 - Projetos/Base Invaders/03 - Decisões]] · [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]] · [[00 - Guias/01 - Onboarding de IA]] · [[14 - Projetos/Base Invaders/Handoff/_Índice dos Handoffs]]
