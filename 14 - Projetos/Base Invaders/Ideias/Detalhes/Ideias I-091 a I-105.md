---
tipo: ideias-detalhes
status: ativo
verificacao: n/a
criado: 2026-12-14
atualizado: 2026-12-16
resumo: Texto completo das ideias I-091 a I-105 do Base Invaders (tabela de campos de cada uma)
tags: [roblox, ideias, base-invaders]
---
# Ideias I-091 a I-105 · detalhes · Base Invaders

Resumo de todas as ideias (ID, título, status): [[14 - Projetos/Base Invaders/Ideias/Ideias]]. **Nunca apague uma ideia**; mude o status na tabela-resumo **e** aqui.

### I-091 · Estado da porta (trancada/aberta) entra no save; Start Test e partida carregam o save
| Campo | Valor |
|---|---|
| Status | ✅ feita (D-189) |
| Origem | usuário |
| Registrada | 2026-12-14 |
| Concluída | 2026-12-15 |
| Relacionada a | D-184 |

**Descrição:** Data: 2026-12-14. **Usuário disse:** na construção, se ele posiciona uma porta e a **tranca**, ela fica trancada; ao **salvar**, o save guarda a porta trancada (ou aberta, vale também para porta aberta). Ao apertar **Start Test**, a base **volta ao padrão do save**: se ele salvou com a porta trancada, mexeu no mapa e destrancou, o Start Test a deixa trancada de novo. Ao **iniciar uma partida**, o save do mapa também é carregado, com o mesmo efeito.
**Só como ideia (o usuário disse "anote como ideia"):** não implementei. Hoje o campo `state` do formato do save é reservado (portas fechadas ao carregar).
**Junto com a ideia, o usuário mandou desligar o save automático** (feito agora, D-184: nenhuma gravação automática; o save só muda quando ele aperta SAVE). Isso é a base para a ideia funcionar: sem autosave, o save fica exatamente como o jogador deixou.
**Não dito (perguntar só na hora de implementar):** o Start Test e a partida carregam o save **de verdade** (DataStore, com o save em uso) ou um instantâneo da base tirado ao começar?; e se o jogador nunca criou um save (nada para carregar)?; o que acontece com mudanças feitas depois do último save quando começa o teste (são perdidas)?; quais itens além da porta guardam estado (mina armada, torreta, fio, lâmpada)?; a porta salva trancada vale "trancada do lado de quem"? (a regra de destrancar só do mesmo lado, da nota da porta).

**Notas:** 2026-12-14: Sistema - Salvar e Carregar Bases; Sistema - Porta

### I-092 · Mudar o estilo da UI de todo o jogo e de todos os lugares para um estilo mais retrô
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-15 |
| Concluída | |
| Relacionada a | D-069 |

**Descrição:** Usuário pediu (2026-12-15) para anotar como ideia: trocar o estilo da interface de todo o jogo e de todos os lugares (Lobby e Invasores da Base) por um estilo mais retrô.

**Notas:** 2026-12-15: Não dito: o que é retrô aqui (referências), paleta, fontes, quando fazer. Conflita com o estilo atual aprovado (D-069: cantos retos, grafite e amarelo); perguntar só ao implementar.

### I-093 · Estilo de UI Frutiger Aero para o jogo
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-15 |
| Concluída | |
| Relacionada a | D-069 |

**Descrição:** Usuário pediu (2026-12-15) para anotar como ideia: deixar o estilo da interface do jogo como Frutiger Aero.

**Notas:** 2026-12-15: Não dito: onde aplicar (tudo ou só partes), referências, relação com a ideia do estilo retrô (são estilos opostos, o usuário decide qual). Só anotar.

### I-094 · Base dividida por barreira invisível no teste, com duas entradas e diamante no meio
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-16 |
| Concluída | |
| Relacionada a | I-050, P-007 |

**Descrição:** Usuário disse (2026-12-16): quando houver modo ranqueado, ou em algum momento do jogo, a validação do teste vai precisar que a base seja dividida no meio por uma barreira invisível durante o teste, e a base terá que ter 2 entradas: o jogador entra pela frente, pega o diamante, e entra por trás e pega o diamante. O diamante fica no meio da base para poder ser pego pelos dois lados.

**Notas:** 2026-12-16: Não dito: se vale só no ranqueado ou em toda partida, onde fica a barreira, quantas vezes pegar o diamante, se a barreira some depois do teste. Só anotar.

### I-095 · Recarga e pose vistas pelos outros iguais às do próprio jogador
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-16 |
| Concluída | |
| Relacionada a | P-026, D-174 |

**Descrição:** Usuário disse (2026-12-16): a animação que o jogador faz (principalmente a recarga) deve ser a mesma, ou aproximada, que os outros jogadores veem. Hoje só a mão esquerda baixa para os outros.

**Notas:** 2026-12-16: Junto, o usuário notou que quem vê o jogador não enxerga a arma na mão dele (rifle ou pistola): a investigar com 2 jogadores.
