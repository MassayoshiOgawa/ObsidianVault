---
tipo: handoff
status: ativo
verificacao: não-verificado
projeto: Base Invaders
numero: 2
criado: 2026-12-11
atualizado: 2026-12-11
resumo: Handoff nº 2 do Base Invaders: Move pronta, próximo passo são novos tipos de bloco; detalhes técnicos na parte 2
tags: [roblox, handoff, continuidade, base-invaders]
---
# Handoff atual · Base Invaders (nº 2)

> **Se você é uma IA abrindo um chat novo:** esta nota resume as últimas conversas. Siga o [[00 - Guias/09 - Protocolo de Handoff]]: leia esta nota inteira, depois **a parte 2** ([[14 - Projetos/Base Invaders/Handoff/Handoff - Detalhes Técnicos]]: mapa dos scripts do Studio, remotos, regras de validação e armadilhas de teste; leia **antes de mexer no Studio**), **confira o Studio e o Git** (o que está aqui pode ter mudado) e responda ao usuário com um resumo curto do que entendeu e do próximo passo. **Não reabra decisões.** Skills prontas para usar: `vault-roblox` (procedimentos do Vault) e `roblox-implementar-testar` (roteiro de implementar e testar no Studio).

## Em uma frase
**Fase 1 (construção)** quase fechada: colocar, apagar, esticar, limite de altura, limite por item, formatos (Shape), treliça e a ferramenta **Move** (mover e girar, com flutuar) funcionam. O usuário testou a Move no PC. **Próximo passo: 1.3, novos tipos de bloco** (depois bloco quebrável e bloco de luz).

## O que foi feito nesta rodada (mais recente primeiro)
- **Move pode flutuar** (D-051): sem exigir apoio; só base, altura, grade e espaço livre. **Usuário confirmou que funciona.** Colocar continua exigindo apoio.
- **Ferramenta Move** (D-049, D-050): modos Move e Rotate, contorno azul, setas e anéis, passo da grade do item, para no último válido, giro de 90° (horizontal e de cabeça para baixo), vale para itens esticados. Nota: [[14 - Projetos/Base Invaders/Sistemas/Construção - Ferramenta Mover e Girar]].
- **Idioma:** varredura no Studio: todo texto do jogador em inglês. O "Excluir" e o "Mover" da barra eram **tradução automática do Roblox**; o usuário **desligou** (2026-12-11), falta confirmar que a barra voltou ao inglês (P-019). Nota: [[12 - Boas Práticas/Idioma dos Jogos (Tudo em Inglês)]].
- **Treliça** (D-047, D-048): item `Truss` (`TrussPart` 2x4x2, grade 2, limite 10), escalável. **Formatos** (D-044 a D-046): ferramenta `Shape`, slab, rampa e escada em madeira, pedra e vidro. Nota: [[14 - Projetos/Base Invaders/Sistemas/Construção - Formatos e Ferramenta Shape]].
- **Vault para escalar** (D-043; guia 10: buscar antes de ler). **Skills** criadas no PC do usuário: `vault-roblox` e `roblox-implementar-testar`. Nota nova: [[12 - Boas Práticas/Testar no Studio (Dicas e Armadilhas)]].
- Antes: altura por plataforma (D-038), sistema de construção, ilha, árvores, arbustos, Vitrine de Modelos.

## Decisões novas deste handoff (D-049 a D-051; as anteriores estão no índice)
| ID | Resumo |
|---|---|
| D-051 | Move: o item pode flutuar (sem apoio); colocar continua exigindo apoio |
| D-050 | Move implementada: modos Move/Rotate, setas e anéis, passo da grade, para no último válido |
| D-049 | Giro horizontal e de cabeça para baixo; todos os itens do dono; esticados também |
Índice completo: [[14 - Projetos/Base Invaders/03 - Decisões]].

## Estado do Studio e do Git
- **Studio:** lugar "Invasores da Base" (placeId 78887852201083), modo Edit. O usuário **salvou em 2026-12-11** depois da Move com flutuar. `studio_id` na hora do handoff: `2f855ba6-2fc1-4b02-a0b9-c627974e692e` (pode mudar: rodar `list_roblox_studios`). Itens de teste de Play somem sozinhos; **nada de teste ficou no Workspace**.
- **Vault (Git):** commit e push feitos **depois** deste handoff (2026-12-11, a pedido do usuário). Conferir com `git log -3` e `git status`. Regra permanente: o usuário pede o commit; então `git add -A`, commit e `git push origin main` sem perguntar de novo.

## O que o usuário precisa fazer
- **Confirmar** que a barra de Tools voltou ao inglês (`Delete`, `Move`) depois de desligar a tradução (P-019).
- **Olhar o z-fighting das árvores** da ilha (corrigi: 0 pares; falta o olho dele). Fecha a caixa "ancorados e sem z-fighting" do 1.2.
- **Testar `Shape` e a treliça** no PC (escalar, empilhar, limite 10) e, quando tiver aparelho, **celular** (Shape, Stretch, Move, altura).
- Responder, **só na hora de implementar**: P-014 (apagar devolve algo?), P-015 (teste de validação da base), P-016 (câmera), P-017 (números do limite por item).

## Próximo passo imediato
**1.3 · Novos tipos de bloco** (tijolo, metal etc.; **a lista é a escolher com o usuário**). Antes de implementar, perguntar o que não foi dito: quais tipos, material e cor, se têm vidro/transparência, se entram em Blocks (esticáveis) e se ganham formatos (slab, rampa, escada). Seguir o roteiro da skill `roblox-implementar-testar` e registrar com `vault-roblox`. Fonte: [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]].

## Cuidados deste momento
- Responder **em português**; o usuário **dita por microfone** (palavras trocadas; ele chama a IA de Claude, Cláudia ou Cláudio).
- Texto que o jogador vê: **inglês**. Vault: **português**. Perguntas de detalhe só na hora de implementar.
- **Nunca salvar nem publicar o lugar** (só o usuário, Ctrl+S). Não parar o Play que ele iniciou. Edição de script só em modo **Edit**.
- Criações novas vão **em cima da Vitrine de Modelos** (ela é girada 90°; confirmar com raio). Conferir **z-fighting** em modelo novo.
- Toda mecânica nova entra no Vault **no mesmo dia** (nota do sistema, Mapa de Código, decisão, mapa, estado, handoff) e a auditoria deve dar só os 2 achados do `README`.
- Limites de tamanho de nota (guia 10): normal 16 KB, porta de entrada 8 KB. Em andamento: o Mapa do Projeto foi dividido para caber.

## Perguntas abertas
P-014, P-015, P-016, P-017, P-018 (Move: se o item que sustenta outros leva os de cima; celular), P-019 (barra em inglês). Tudo em [[14 - Projetos/Base Invaders/Perguntas e Pendências]].

## Leia depois (só se a tarefa pedir)
[[14 - Projetos/Base Invaders/01 - Estado Atual]] · [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]] · [[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção]] · [[00 - Guias/10 - Escala e Economia de Tokens]] · [[14 - Projetos/Base Invaders/Handoff/_Índice dos Handoffs]]
