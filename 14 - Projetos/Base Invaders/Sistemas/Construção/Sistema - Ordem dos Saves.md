---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-30
atualizado: 2026-12-30
resumo: Setas que mudam o save de lugar na lista, sem copiar a base (D-313)
tags: [roblox, sistema, base-invaders]
---
# Sistema - Ordem dos Saves

## Como funciona (D-313, 2026-12-30)
- No EDIT de um save, na linha das 8 cores, à direita: `MoveDown` e `MoveUp` (em `SaveGui/Templates/Editor`). Cada clique troca o save com o vizinho, também com vaga vazia; na ponta da lista a seta fica apagada.
- Cada base fica no DataStore num arquivo `u<id>_s<número>`. Antes o número era a posição; agora cada entrada da lista guarda `f` = número do arquivo. Mudar a ordem troca só as entradas numa única gravação; a base nunca é copiada. Save antigo sem `f` vale `f` = posição.
- Save novo pega o menor arquivo livre; apagar e restaurar da lixeira usam o mesmo caminho.
- Servidor: ação `Move` do `SaveServer` (de, para), com as mesmas travas do EDIT; se a gravação falhar, volta como estava. O save em uso (`active`) acompanha.
- Cliente: animação de 0,34 s; cliques seguidos em até 0,7 s viram um pedido só; se o servidor recusar, a lista volta.
- Painel do criador (`RecoveryServer`): restaura saves 1 a 20 (antes parava no 5) e mostra o arquivo.

## Cuidado ao publicar
Servidor antigo não conhece `f`: depois de uma troca, ele carregaria ou gravaria a base errada. Reiniciar todos os servidores ao publicar.

## Testado (Studio, saves só na memória)
Trocar, salvar no save em uso depois da troca, carregar cada um, apagar o do meio, trocar para a vaga, criar na vaga, restaurar da lixeira, pedidos inválidos recusados, lista antiga sem `f`, sair e entrar de novo com a ordem trocada; cliques reais nas setas no PC e no celular simulado.

## Não testado
DataStore de verdade no jogo publicado.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas - Planejado]]
