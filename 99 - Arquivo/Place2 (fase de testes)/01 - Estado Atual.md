---
tipo: estado
status: arquivado
verificacao: parcial (Studio estava fechado ao escrever; ver Infraestrutura)
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox, estado, continuidade, place2-testes]
---
> 📦 **ARQUIVADO (2026-12-10).** Este é o projeto de **testes** `Place2` (fase de estudo). **Não é o jogo Base Invaders**, que é um projeto novo e separado ([[14 - Projetos/Base Invaders/00 - Visão Geral]]). Mantido só como referência de técnicas e sistemas já testados; nada daqui vale para o Base Invaders sem o usuário pedir.

# Estado atual · Place2 (testes)

> Nota de continuidade. Uma IA que perdeu o contexto deve ler **só esta nota** para retomar. Atualize ao fim de cada tarefa ([[00 - Guias/05 - Como Atualizar a Documentação]]).

## Em uma frase
Place2 (testes) é o jogo principal, em fase de produção (saiu da fase de testes em 2026-12-10). Três sistemas de treino implementados (construção em grid, UI de blocos, combate simples), funcionando em PC e, segundo o usuário, em celular. O Vault foi reestruturado para servir de memória do projeto.

## Em desenvolvimento agora
- Nada: projeto arquivado em 2026-12-10.

## Funcionando
| Sistema | Verificado como | Data |
|---|---|---|
| [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Construção em Grid]] | Testado no Studio por mim (PC); usuário confirmou PC e celular | 2026-12-10 |
| [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Interface de Blocos]] | Testado no Studio; usuário aprovou | 2026-12-10 |
| [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Combate]] | Testado em Play (hit, dano, combo, ragdoll, animação do 1º soco); usuário disse que funcionava e relatou comportamento correto no celular | 2026-12-10 |

## Incompleto
- **Segunda animação de soco** (`Punch2`): o usuário achou "estranha"; as duas animações são simples. Ver [[99 - Arquivo/Place2 (fase de testes)/Ideias/Ideias]] (I-001, I-002).
- **Combate no celular:** o usuário relatou que funciona; eu não testei em dispositivo.
- Combate entre jogadores (PvP) não foi testado. Só os Dummies foram alvos.
- Nenhum sistema tem som, efeitos de acerto nem feedback de dano na tela.

## Problemas conhecidos
| Problema | Onde | Gravidade | Desde |
|---|---|---|---|
| O código só existe dentro do arquivo local do Studio (sem cópia no Vault, sem publicação, sem Git); perder o arquivo perde os 3 sistemas | Infraestrutura | Média | 2026-12-10 |
| Animação do soco é tocada pelo servidor (atraso igual ao ping) | [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Combate]] | Baixa | 2026-12-10 |
| Registro local de animação só funciona em Play Solo; teste real exige id publicado | [[05 - Animação/Animações de Combate (KeyframeSequence, IDs e Marcadores)]] | Baixa | 2026-12-10 |
| Título do painel de blocos está em português (`BLOCO: <nome>`); a regra é inglês (D-016) | [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Interface de Blocos]] | Baixa | 2026-12-10 |
| Valores do Grid ficam fixos nos scripts (sem módulo de Config) | [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Construção em Grid]] | Baixa | 2026-12-10 |

## Próximas tarefas (em ordem)
1. Nenhuma: projeto arquivado. O Place2 (testes) é um projeto novo.
2. Melhorar as animações com ferramentas externas ([[05 - Animação/Animação com Ferramentas Externas (Plano)]]).
3. Novos sistemas pedidos pelo usuário.

Pendências de decisão: nenhuma aberta (P-001 a P-003 resolvidas em 2026-12-10).

## Infraestrutura
- Lugar de testes `Place2`: salvo localmente (não publicado). O arquivo foi o único lugar com o código; o Place2 (testes) é outro lugar.
- O Vault não guarda cópia do código (D-013). Recomendação ao usuário: manter backup do arquivo do lugar.
- Ferramentas MCP do Studio usadas: `execute_luau`, `start_stop_play`, `get_console_output`, `screen_capture`, entre outras.
- Animações publicadas (ids no `CombatConfig`): `Punch1` = `79364952063810`, `Punch2` = `126488486094646`.

## Histórico
| Data | O que mudou |
|---|---|
| 2026-12-10 | Projeto **arquivado**: o usuário esclareceu que o Place2 (testes) é um jogo novo, em outro lugar, sem relação com estes sistemas (exceto a ideia da grade de construção). Pasta movida de `14 - Projetos` para `99 - Arquivo` |
| 2026-12-10 | Regra nova do usuário: todo jogo 100% em inglês (D-016); nota geral criada em 12 - Boas Práticas. O título `BLOCO:` da UI segue em português até o usuário pedir a troca |
| 2026-12-10 | Pendências P-001 a P-003 respondidas pelo usuário: sem cópia do código no Vault, nome `Place2` mantido por enquanto, lugar salvo local (D-013 a D-015) |
| 2026-12-10 | Vault reestruturado: `00 - Guias`, pasta do projeto, templates e script de auditoria; todas as notas ganharam cabeçalho YAML. Nenhuma nota foi apagada |
| 2026-12-10 | Combate: animações publicadas e ids configurados; testado em Play; notas de combate escritas |
| 2026-12-10 | Combate simples criado (soco com combo de 2, hitbox visível, dano, ragdoll) |
| 2026-12-10 | Construção em grid adaptada para celular (toque), validada pelo usuário em PC e celular |
| 2026-12-10 | Construção em grid e UI de blocos criadas e validadas |
