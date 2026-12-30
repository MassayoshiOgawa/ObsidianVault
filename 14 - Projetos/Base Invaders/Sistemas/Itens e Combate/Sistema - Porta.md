---
tipo: sistema
status: implementado
verificacao: parcial (testado por mim no Play, PC, com teclado real; celular, visual e o usuário ainda não)
criado: 2026-12-11
atualizado: 2026-12-24
resumo: Porta funcional: abrir e fechar com prompt, trancar e destrancar pelo mesmo lado, giro para um lado só, luz da trava (D-055)
tags: [roblox, sistema, porta, proximity-prompt, base-invaders]
---
# Sistema · Porta funcional · Base Invaders

Passo da Fase 2 do [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]]. Decisão: D-055 (ideia I-028: arrombar). Item `Door` do sistema de [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]].

## O que o usuário pediu (2026-12-11)
- **Qualquer jogador** abre e fecha. Dois `ProximityPrompt`, um em cima do outro, no meio da porta: o **de cima abre/fecha**, o **de baixo tranca/destranca**.
- O texto muda com o estado: aberta mostra "Close"; destrancada mostra "Lock"; trancada mostra "Unlock".
- **Destrancar só do mesmo lado em que foi trancada.**
- A porta abre **para um lado só**: vista da **frente** ela abre **para dentro** (afasta-se de quem está na frente); vista de **trás** ela abre **para fora** (vem na direção de quem está atrás).
- As peças dos prompts ficam **invisíveis e sem colisão**, pequenas, e **acompanham a folha** quando ela abre.
- Fecha a visão quando fechada. Pode ser arrombada ou destruída no futuro (I-028).

## Como funciona
- O **servidor decide tudo** (`DoorServer`); o cliente só aperta o prompt. Porta = qualquer `Model` com a tag `Door` dentro do Workspace (itens colocados e a porta de exemplo; os moldes em `ReplicatedStorage` são ignorados).
- Peças do modelo: `Frame/DoorPivot` (o **+Z é a frente**), `Leaf` (a folha), `Leaf/HingePivot` (a dobradiça), `Leaf/PromptOpen` (tecla **E**, cima) e `Leaf/PromptLock` (tecla **F**, baixo). Ambas ficam **dentro da folha**, por isso giram junto.
- Giro: 90° em 0,5 s em torno da dobradiça, sempre afastando-se do lado da frente. Atributos no modelo: `IsOpen`, `IsLocked`, `LockedSide` (`Front` ou `Back`).
- Lado do jogador: produto escalar entre a posição dele e o +Z do `DoorPivot`. Trancou pela frente, só destranca pela frente.
- Luz da trava (`LockLight` nas duas maçanetas): verde destrancada, vermelha trancada.
- `DoorClient`: só troca o **texto** do prompt de baixo para "Locked from the other side" quando o jogador está do lado errado de uma porta trancada.
- Valores (ângulo, tempo, teclas, textos, cores, distâncias) em `ReplicatedStorage/Build/DoorConfig`.

## Testes (por mim, no Play, teclado real)
Abrir pela frente (gira para -Z, dentro) e por trás (gira na direção de quem está atrás) · fechar · trancar pela frente · destrancar por trás (**recusado**) · destrancar pela frente · trancar por trás · destrancar pela frente (**recusado**) · destrancar por trás · porta trancada mostra "Locked" no prompt de cima · luzes vermelhas ao trancar · peças dos prompts acompanham a folha · fechar com jogador no vão (**recusado**). Console sem erros (só o aviso da porta de exemplo, abaixo).
**Armadilha de teste:** o prompt só aparece se a posição dele estiver **na tela**; ao testar o lado de trás, aponte a câmera para a porta (câmera `Scriptable` por `BindToRenderStep`).

## Não dito (escolhas minhas, confirmar)
- Trancar só com a porta **fechada** (aberta, o prompt de baixo some). Porta trancada: o prompt de cima fica visível com o texto "Locked" e não faz nada.
- Teclas: **E** abre, **F** tranca (gamepad X e Y). Distância do prompt 7 studs; o servidor aceita até 10.
- Não fecha se alguém estiver onde a porta fecharia (evita prender o jogador).
- **Sem som** (não há áudio escolhido) e sem tranca "visual" além da luz.
- Prompts sem exigir linha de visão (ficam na espessura da porta); aparecem em qualquer lado dentro de 7 studs.
- A **porta de exemplo** no Workspace (`porta exemplo`) **não tem** as duas peças de prompt dentro da folha, então o script a ignora (aviso no Console). As peças gigantes dela continuam lá.

## Visual dos prompts
Desde 2026-12-11 os dois prompts usam o estilo principal **Reticle** (D-056, [[12 - Boas Práticas/Estilo do ProximityPrompt (Reticle)]]); `DoorServer` define `Style = Custom`. Ajuste pedido pelo usuário (2026-12-11, D-057): o prompt de **trancar** foi para **cima da maçaneta** (mesma altura e lado da maçaneta, no meio da espessura da porta) e ficou **30% menor** (atributo `PromptScale` = 0,7 no prompt); o de **abrir/fechar** desceu **10%** (de 5,71 para 5,14 acima do `DoorPivot`). Interpretação minha: "em cima" = sobre a maçaneta; os 10% são da altura do prompt acima do pivô. Falta o usuário ver.

**Cores (D-058):** abrir/fechar **branco**; trancar/destrancar **verde** quando este jogador pode trancar ou destrancar agora e **vermelho** quando a porta está trancada do outro lado; a mudança é uma **transição** (0,25 s) e o prompt já nasce vermelho se for o caso. O `DoorClient` calcula isso o tempo todo para todas as portas e grava o atributo `AccentColor` (só no cliente) nos prompts; o `PromptClient` pinta e faz a transição. Cores em `DoorConfig`. Tecla de uma cor clara ganha letra escura. Testado por mim: verde na frente (destrancada e trancada pela frente), vermelho atrás.

## Pendências
Celular (prompts por toque), visual (posição dos prompts), arrombar/destruir (I-028), quem pode usar a porta de quem na invasão (Fase 3).

## Ajuste 2026-12-17 (D-213)

- O prompt de trancar/destrancar não funciona através de parede (D-213): raio da cabeça do jogador até a peça do prompt, no servidor (`DoorServer.clearView`, recusa o pedido) e no cliente (`DoorClient.clearView`, esconde o prompt). Testado no Play: com parede no meio o prompt some.
- Não dito: o prompt de abrir continua sem checagem de parede.

## Abrir e fechar não atravessa parede (D-253)

Abrir exige visão livre até a maçaneta; fechar, até o meio do vão (a folha aberta pode encostar na parede do lado da dobradiça e travava o fechamento). Testado no Play com paredes dos dois lados.
