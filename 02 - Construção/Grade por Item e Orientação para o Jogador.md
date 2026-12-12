---
tipo: técnica
seção: construção
tags: [roblox, construção, grade, orientação, servidor]
status: ativo
verificado-em: 2026-12-10
verificacao: verificado-no-studio (PC); celular não testado
criado: 2026-12-10
atualizado: 2026-12-10
---
# Grade por item e orientação para o jogador

Como colocar peças de tamanhos diferentes (cubo 4x4x4, mina 2x2, arame 1x1, porta 4x8x1) cada uma na **própria grade**, virando para o jogador. Complementa [[02 - Construção/Sistema de Construção em Grid]] (que só tinha uma grade de 4). Exemplo real: [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]].

## Ideia em uma frase
O cliente mira, calcula a **caixa** do item com uma função compartilhada e mostra o fantasma; o servidor **refaz a conta** com a mesma função e valida. O cliente nunca manda tamanho nem pivô.

## Passo a passo
1. **Medir o modelo uma vez, em eixos do mundo.** Cantos de todas as peças visíveis (ignore pivôs invisíveis: `Transparency >= 1` e `CanQuery = false`). Guarde o tamanho e `pivotOffset = CFrame.new(centroDaCaixa):ToObjectSpace(pivô)`. Assim funciona mesmo com pivô girado (a mina tem 90° em Z). Se o item tem partes que passam da pegada (maçanetas), use um `Footprint` fixo na config.
2. **Mirar.** Raio do mouse (ou do toque). Se acertou um item já colocado, use a **caixa** dele (atributos `BoxCenter` e `BoxSize`) e a face mais próxima do ponto, em vez da peça (pernas de tripé e fios têm normais tortas). Se acertou o cenário, a normal vira o eixo do mundo mais próximo.
3. **Altura da grade.** Mirando um piso (normal para cima), a grade vertical começa **naquele piso** (`gridY` = Y do ponto), então vale para qualquer altura. Mirando um item colocado, herda o `GridY` dele.
4. **Calcular o centro, eixo por eixo** (`g` = grade do item, `o` = origem, `s` = tamanho, `p` = ponto mirado):
   - eixo da normal para o lado `+`: `floor((p + 0.01 - o) / g) * g + o + s / 2` (encosta no começo da célula)
   - eixo da normal para o lado `-`: `(floor((p - 0.01 - o) / g) + 1) * g + o - s / 2`
   - eixos ao longo da superfície: a célula do ponto, com o item **centrado** nas células que ocupa (`região = ceil(s / g) * g`); no eixo vertical o item cresce para cima.
5. **Girar.** Item `Oriented`: escolha o eixo horizontal em que o jogador está mais longe do ponto e gire em passos de 90° para o lado **+Z do item** ficar virado para ele. Com giro ímpar, troque X e Z da pegada.
6. **Validar** (mesma função no cliente e no servidor): dentro do mundo; alinhado à grade (horizontal); alcance (o servidor soma uma folga); **espaço livre** (`GetPartBoundsInBox` com a caixa 0.2 menor, ignorando personagens); **jogador no caminho** (a mesma caixa, só personagens); **apoio** (a caixa 0.2 maior precisa tocar algo). O servidor ainda checa tipos, NaN, cooldown e limites.
7. **Criar no servidor:** clonar, `PivotTo(boxCFrame * pivotOffset)`, ancorar tudo, atributos, `Parent` por último.

## Armadilhas
- `UIAspectRatioConstraint` com `Size` de largura 0 dá botão de tamanho 0; use Scale e deixe a constraint só limitar.
- Dois fluxos de entrada (mouse e toque) precisam de estados separados ([[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]]).
- O fantasma não pode herdar tags (`Door`...): remova antes de mostrar.
- O fantasma tem `CanQuery = false`; para saber se o toque acertou nele, teste o raio contra a caixa (`rayBoxDistance`).

Relacionados: [[12 - Boas Práticas/Mobile - Input por Toque em Sistemas Interativos]]
