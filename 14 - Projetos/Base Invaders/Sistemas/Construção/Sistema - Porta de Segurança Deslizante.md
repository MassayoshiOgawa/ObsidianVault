---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-17
atualizado: 2026-12-24
resumo: Item SecurityDoor 8x8x2 (vidro, Static fixo e Slider que desliza): fecha sozinha em partida quando um defensor passa para o outro lado e se afasta; não reabre até o fim (D-208).
tags: [roblox, sistema, base-invaders]
---
# Sistema - Porta de Segurança Deslizante

## Pedido do usuário (2026-12-17)
Porta de segurança deslizante, 8 blocos de largura por 2 de profundidade (altura 8), bordas laterais finas, no estilo do modelo 9 de porta de fuga (vidro com moldura metálica). Partes `Static` (janela de vidro parada, lado direito visto de frente) e `Slider` (a porta, atrás do Static, desliza para a esquerda). Animação suave. Só fecha **durante a partida**, quando o jogador **passa para o outro lado e se afasta** (ficar em cima ou perto não fecha). Depois de fechada **não abre** até o fim da partida. Referências no Workspace: `PortaDeslizante ` e `PortaDeslizante 2` (modelos do usuário, intactos).

## Como é
- Molde `ReplicatedStorage/Build/Templates/SecurityDoor` (tag `SecurityDoor`, 89 peças, caixa 8,1 x 8 x 2,2 contando parafusos): `Core` (invisível, PrimaryPart, meio do vão, +Z é a frente), `Frame` (jambas finas, cabeçalho, trilhos, soleira), `Static` (vidros 2x4 + montantes), `Slider` (a porta 9 com maçanetas e `StatusLight`).
- Item `SecurityDoor` no `BuildConfig` (Utilities, Grid 1, Oriented, Footprint 8x8x2). Limites por base (provisórios): Small 1, Medium 2, Big 3.
- Números em `ReplicatedStorage/Build/SecurityDoorConfig` (curso 3,76; 1,1 s; afastar 7 studs; zona do vão |z| ≤ 1,3; raio de rastreio 14).
- Servidor: `SecurityDoorServer`. Só age com `MatchPlaying` e sem `MatchOver`. Para cada defensor vivo guarda o lado (sinal de z local ao Core). Cruzar = estar nos dois lados com passagem pela zona do vão. Quando quem cruzou está a 7 studs (plano) do Core no lado de destino e ninguém está no caminho do Slider, o Slider desliza (Heartbeat, Quad InOut). Atributo `SecurityShut` no modelo; luzes ficam vermelhas.
- Fora de partida (ou ao acabar) a porta reabre na hora e esquece tudo. Não fecha no teste de base (por isso a validação da base não vê a porta fechada).

## Mostruário
Em cima da Vitrine, pasta `Workspace/VitrineNovas`: `SecurityDoor (open)` e `SecurityDoor (closed)`.

## Testado (2026-12-17, Play)
Colocar o item (limite 1 na Small), defensor andando: perto da frente não fecha; no vão não fecha; 6 studs do outro lado não fecha; a 9 studs fecha (o Slider vai de x +1,88 a -1,88 do Core: curso de 3,76, Quad InOut); ao zerar `MatchPlaying` reabre.

## Não testado
Dois jogadores (atacante parado junto à porta; vários defensores); o efeito na validação da base.

## Não dito (perguntas)
Se o atacante também fecha; se atacante parado na porta segura impede; limites finais; se a porta fechada deve contar para a validação da base.

No código o comentário diz D-207 (o pacote do dia); a decisão é a D-208.

## Ajuste 2026-12-17 (D-216)

- No teste de validação da base ela começa já fechada (`shutAtOnce`, com `BaseTestActive`).
- Fecha mesmo com atacante por perto; só precisa do defensor atravessando. Risco: fechar sobre um atacante no vão. Feito, não testado no Play.

## No teste da base (conferido em 2026-12-24)

Já começa fechada no teste da base (D-207). Confirmado no Play.

Relacionados: [[Mapa de Código - Construção]], [[Sistema - Alçapão]]
