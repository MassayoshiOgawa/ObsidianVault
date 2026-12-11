---
tipo: decisões
status: ativo
verificacao: n/a
criado: 2026-12-11
atualizado: 2026-12-11
resumo: Texto completo das decisões D-041 a D-060 do Base Invaders (data, decisão, motivo, notas afetadas)
tags: [roblox, decisões, base-invaders]
---
# Decisões D-041 a D-060 · Base Invaders

Índice com todas as decisões: [[14 - Projetos/Base Invaders/03 - Decisões]]. **Não reabra uma decisão sem o usuário pedir.** Mais recente embaixo.

| ID | Data | Decisão | Motivo | Notas afetadas |
|---|---|---|---|---|
| D-041 | 2026-12-11 | **Câmera do jogo (usuário):** durante o **ataque a uma base** (o dono hospedou a base e há atacantes), **todos os jogadores, atacantes e defensor, ficam em primeira pessoa e não existe como sair dela** (câmera travada). A **terceira pessoa só pode ser usada no modo de construção da base, o modo de preparação**. Vale para PC e celular | Usuário | [[14 - Projetos/Base Invaders/04 - Design do Jogo]] |
| D-042 | 2026-12-11 | **Sem limite de blocos (resposta do usuário ao P-013):** **não há limite de blocos de construção e nenhum teto técnico escondido.** **Torreta, mina, porta e arame farpado terão limite por jogador**, com **números a decidir depois**. O código foi **preparado**: campo opcional `MaxPerPlayer` por item em `BuildConfig`, contagem por item no servidor; os limites globais 500 e 3000 foram removidos. Risco aceito pelo usuário: um programa de trapaça pode criar muitos blocos; fica só o intervalo entre colocações (0,08 s) | Usuário | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção]] |
| D-043 | 2026-12-11 | **Vault preparado para crescer (pedido do usuário):** regra de **buscar antes de ler**, **orçamento de tamanho** (nota comum até 16 KB, porta de entrada até 8 KB), notas que crescem viram **índice + partes** (decisões 20 por arquivo, ideias 15 por arquivo, histórico do Estado Atual só as 6 últimas linhas, sistemas grandes em partes), campo `resumo:` em toda nota nova e auditoria de tamanho. O texto das notas foi dividido **sem perder nada** (conferido por contagem de IDs e linhas) | O Vault vai ficar muito grande e não pode gastar tokens à toa; recomendação do Claude, a pedido do usuário | [[00 - Guias/10 - Escala e Economia de Tokens]] |
