---
tipo: estado
status: ativo
verificacao: parcial (Studio conferido em 2026-12-10: sistema de construção com scripts, testado no PC por mim)
criado: 2026-12-10
atualizado: 2026-12-15
resumo: Onde o Base Invaders está agora: o que funciona, o que falta, problemas e últimas mudanças
tags: [roblox, estado, continuidade, base-invaders]
---
# Estado atual · Base Invaders

> Nota de continuidade. Uma IA que perdeu o contexto deve ler **só esta nota** para retomar. Atualize ao fim de cada tarefa ([[00 - Guias/05 - Como Atualizar a Documentação]]).

## Em uma frase
Projeto novo, no começo: o conceito foi descrito (e mudou para **matchmaking** em 2026-12-10) e registrado ([[14 - Projetos/Base Invaders/04 - Design do Jogo]]); o lugar publicado no Roblox tinha só os modelos visuais. Em 2026-12-10 o **sistema de construção** (primeira versão) foi implementado e testado no PC por mim. O mapa virou uma **ilha flutuante** de blocos (I-020).

## Em desenvolvimento agora
- **Fase 1, sistema de construção:** primeira versão pronta ([[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]]). Falta: o usuário testar (PC e celular), remover bloco, formato de dados da base e área/limite da base (P-008).
- **Mapa:** ilha flutuante gerada ([[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Mapa Ilha Flutuante]]); falta o usuário ver e aprovar o visual (P-011).

## Funcionando (verificado)
| Sistema | Verificado como | Data |
|---|---|---|
| Modelo `Landmine` (só visual) | Conferida por captura de tela e medida (2.5x1x2.5); **usuário aprovou** e ajustou alguns blocos | 2026-12-10 |
| Modelo `TripodTurret` (só visual) | Conferido por captura de tela; **usuário aprovou** ("ficou muito boa") | 2026-12-10 |
| Sistema de construção ([[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]]) | **Por mim, no PC:** clique real, interface, servidor recusando casos inválidos, peças ancoradas. **Celular e usuário: pendentes** | 2026-12-10 |
| Mapa - Ilha Flutuante ([[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Mapa Ilha Flutuante]]) | **Por mim, no Play (PC):** spawn na ilha, chão em y = 1, construção no plano e na montanha, subida da montanha pulando, console sem erro. **Visual: o usuário ainda não viu; celular: não testado** | 2026-12-10 |

## O que falta (registrado ao fim da sessão de 2026-12-10)
> Lista única do que ficou aberto. A ordem oficial continua no [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]].

**Primeiro, o usuário (nada disso eu consigo fazer):**
1. **Salvar o lugar no Studio (Ctrl+S) e publicar.** Eu não salvei nada. Ficou só no Studio aberto: ilha sem montanhas, 10 árvores em `Workspace/Trees`, 23 em `Workspace/TreesAroundBig`, `ServerStorage/MapTools/IslandGenerator`, `Workspace/Big`. Se o Studio fechar sem salvar, perde. (Em 2026-12-10 o Studio chegou a desconectar; ao voltar, o conteúdo estava lá.)
2. **Testar a construção no PC e no celular** (ou Device Emulator) e dizer o que ajustar.
3. **Olhar o mapa e as árvores** e dizer o que manter/tirar (P-011). Árvores ruins: apagar a pasta ou a árvore avulsa.
4. ~~Responder: tamanho da base, três plataformas, limite de blocos~~ (respondido em 2026-12-11, D-036). **Ainda aberto, para lembrar o usuário:** P-012 (valores da altura máxima por tamanho e como liberar cada tamanho); P-009 e a pergunta de colocar item em cima ou ao lado de outro (P-010).

**Depois, comigo:**
- **Mapa:** o `Big` (220x98x160) ficou como **bloco sólido** no Workspace, e `Small` está dentro dele; decidir se `Big` é a plataforma de base (hoje bloqueia a construção) ou só volume. Colocar `Medium` e `Big` como as plataformas de verdade (medidas: Small 120x60, Medium 180x100, Big 220x160, borda leste x = -46).
- **Árvores:** proporção da maior é 57% nas 23 novas, mas 42% contando as 10 da margem norte; ajustar se o usuário quiser 50% no total. Rodar o Play de novo na versão 2 (o script de cor só foi testado na versão 1). Não testado no celular (cerca de 4.500 peças de árvore + 10.900 do mapa: **risco de desempenho**).
- **Construção:** (remover bloco, esticar e ferramentas: feitos em 2026-12-11, **não testados no celular**); formato de dados da base (passo 1.1); testar o toque no celular, em especial arrastar a bolinha do Stretch sem mover a câmera; menu com favoritos, quantidade e busca (vistos na referência, **não pedidos ainda como tarefa**); ver z-fighting de perto; limites provisórios (500/3000/alcance 60); formatos de bloco (I-017).
- **Cenário:** parede ou água embaixo da ilha (quem cai desce até y = -500); `Workspace/Big`, modelos originais e blocos de teste do usuário bloqueiam a construção e ficam fora da grade X/Z (2 studs).
- **Studio em 2026-12-11:** o `Workspace/Big` (bloco sólido) **não estava mais** no Workspace; só `Small` (topo y = 2). `Medium` e `Big` estão só em `ReplicatedStorage/BaseSizes`. O Studio vale; conferir com o usuário.
- **Fase 2 em diante** (porta, mina, arame, torreta com script) só depois da Fase 1.

## Incompleto
- O que os jogadores procuram nas bases e a recompensa: o usuário vai definir depois (P-004, I-007).
- Progressão, economia, regras de morte, tamanho do mapa e **detalhes do matchmaking** (P-005): não ditos.
- Salvar/carregar bases (I-009): só anotado, não é para implementar agora.
- Construção: **remover bloco** (P-009), **teste no celular**, formato de dados da base, área da base e limite de blocos (P-008), formatos de bloco (I-017).
- Mapa: lago, nuvens, céu/neblina da referência e parede ou água embaixo da ilha **não foram pedidos nem feitos** (P-011); `Medium` e `Big` ainda não colocadas na ilha.

## Problemas conhecidos
| Problema | Onde | Gravidade | Desde |
|---|---|---|---|
| ~~Sem backup~~ **Backup feito pelo usuário em 2026-12-10.** Continua sem controle de versão: o código vive só dentro do lugar do Studio | Infraestrutura | Baixa | 2026-12-10 |
| Os modelos originais no Workspace (porta, torreta, mina, arame e os blocos de teste) **bloqueiam** a construção onde estão; os blocos de teste e as plataformas `Small/Medium/Big` estão **fora da grade X/Z** (2 studs) | Studio | Baixa | 2026-12-10 |
| O mapa tem ~12.300 peças: **desempenho no celular não testado**. Quem cai da borda desce até y = -500 antes de renascer | Mapa | Média | 2026-12-10 |

## Próximas tarefas (em ordem)
> **A lista oficial agora é o [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]]** (fases e checklists). Quando o usuário perguntar "qual o próximo passo?", responda a partir dele. A lista abaixo é um resumo antigo.
1. ~~O usuário muda o rig para R6~~ (feito em 2026-12-10; conferido: o personagem no Play é R6).
2. ~~Implementar a grade de construção 4x4~~ (feito em 2026-12-10, primeira versão, com grade própria por item).
3. **O usuário testar a construção** (PC e celular) e dizer o que ajustar; depois, passo 1.1 do mapa: formato de dados da base e P-008.

**Regra de trabalho (pedido do usuário, 2026-12-10):** por enquanto tudo fica só como **conceito**. As perguntas sobre os pontos "não ditos" (em [[14 - Projetos/Base Invaders/Ideias/Ideias]] e [[14 - Projetos/Base Invaders/04 - Design do Jogo]]) serão feitas **antes de implementar** cada sistema, e o usuário responde na hora, para implementar sem erros. Não pergunte antes disso.

## Infraestrutura
- O usuário **salvou e publicou** o lugar e **fez backup** (2026-12-10, informado por ele). R6 ativado em Game Settings pelo usuário (não conferi). No Studio o lugar aparece com o nome **Invasores da Base** (placeId igual). Lugar publicado (**confirmado pelo usuário** como o do Base Invaders; conferido via Studio em 2026-12-10): placeId `78887852201083`, universeId `10784126123`, nome interno `Place2`, sem scripts. Um segundo Studio, `Place1` (local, sem publicação), apareceu antes e é só teste: não é o jogo.
- Ferramentas MCP do Studio disponíveis: `execute_luau`, `start_stop_play`, `get_console_output`, `screen_capture`, entre outras.

## Histórico
| Data | O que mudou |
|---|---|
| 2026-12-15 | 2026-12-15: ideias fechadas pelo usuário (I-003, 004, 006, 010, 011, 019, 020, 021, 031, 033, 040, 048 feitas; I-024, 047, 059 descartadas); feitos D-186 a D-189: teste da base à noite e mina reposta (I-041), filtro do atacante por defensores no Lobby (I-042), botão ROTATE no celular (I-081), estado da porta no save com recarga do save no Start Test e na partida (I-091). Falta Ctrl+S e publicar os dois lugares, e testar com 2 jogadores e no celular. |
| 2026-12-14 | Armas novas substituem as antigas: partida de mãos vazias, teclas 1/2, botões PISTOL e RIFLE do celular na construção (D-179); falta testar no celular e em partida real |
| 2026-12-14 | 2026-12-14: combate novo (D-161 a D-174): mira em círculo que atira sozinho e acompanha a mira livre, 60% menor na cintura, ponto vermelho só visual, bolinha roxa guardada (AimMode), recarga da pistola com as duas mãos. Handoff nº 6 escrito. Falta publicar e testar com 2 jogadores e no celular. |
| 2026-12-14 | 2026-12-14: mira em círculo que atira sozinho (D-171) no lugar da bolinha roxa (guardada, AimMode); recarga da pistola com a mão direita. Falta Ctrl+S, celular e 2 jogadores. |
| 2026-12-14 | Combate em 1ª pessoa (D-161 a D-164, 2026-12-14): torso visível ao olhar para baixo, tecla Y liga/desliga o teste sem partida, mão esquerda do rifle embaixo do guarda-mão em 1ª e 3ª pessoa (medido por profundidade das peças no braço, parado, girando, ADS, tiro, andando e recarga; só roça o guarda-mão e o encaixe do pente), zoom volta ao sair do combate. Testado no Play (PC, sozinho); celular e 2 jogadores não. Mapa de Código - Combate e Procedimento criados. Place não salvo: o usuário dá Ctrl+S. |
| 2026-12-13 | D-160: pulo desligado durante o teste de validação da base (testado no Play; falta conferir a devolução do pulo no fim e Ctrl+S) |

Linhas mais antigas: [[14 - Projetos/Base Invaders/Histórico/Estado Atual - Histórico]]. Regra: aqui ficam só as 6 últimas.
