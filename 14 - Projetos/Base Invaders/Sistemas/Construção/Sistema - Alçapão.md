---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-17
atualizado: 2026-12-31
resumo: Item Trapdoor (alçapão 1 da Vitrine): E abre e fecha a tampa 90 graus, suave, sem trava ainda (D-209).
tags: [roblox, sistema, base-invaders]
---
# Sistema - Alçapão

## Pedido do usuário (2026-12-17)
O alçapão 1 da Vitrine (I-071) é o que será usado no jogo (item funcional); os outros ficam guardados em `ReplicatedStorage/SavedModels/Trapdoors` (3, 4, 6, 7, 10).

## Como é
- Molde `ReplicatedStorage/Build/Templates/Trapdoor` (tag `Trapdoor`): clone do `Trapdoor1` sem `Sign` e `SignFoot`, 64 peças visíveis, caixa 4,1 x 0,8 x 4,1 centrada na origem. `Pivot` (peça fixa, PrimaryPart, invisível), `Frame` (moldura), `Lid` (tampa) com `HingePivot` (invisível, eixo Z, na borda esquerda x = -1,75) e `PromptOpen` com `ProximityPrompt`.
- Item `Trapdoor` no `BuildConfig` (Utilities, Grid 1, Oriented, Footprint 4x1x4); limites Small 2, Medium 5, Big 6 (provisórios).
- `ServerScriptService/TrapdoorServer`: E abre e fecha (90 graus, 0,45 s, Quad InOut por Heartbeat). Recusa fechar com alguém em cima ou no vão. Atributo `IsOpen`. **Cuidado:** a dobradiça gira em torno de `Pivot.CFrame * hingeLocal` (a peça `HingePivot` anda junto com a tampa, não serve como referência viva: foi um bug achado no teste).
- O prompt usa o estilo padrão do Roblox (não o prompt personalizado da porta); texto Open / Close.

## Testado (Play, 2026-12-17)
Colocado em Small (y 2,5); E abre (tampa sobe a 6,06) e E fecha (2,84).

## Não dito (perguntas)
Se terá trava como a porta; footprint e limites finais; se o prompt deve ficar igual ao da porta (DoorClient).

## Ajuste 2026-12-17 (D-214)

- A tampa só colide fechada; aberta, nenhuma peça colide (testado: 45 sólidas fechada, 0 de 47 aberta).
- Prompt personalizado (Style Custom, escala 0,8) com o texto em cima do quadrado (`LabelAbove`); mesma estética nas minas.

## Teste da base (D-346, 2026-12-31)

O jogador abre e fecha o alçapão também no teste da base (`TrapdoorServer`, `BaseTestServer`). Testado.

Relacionados: [[Mapa de Código - Construção]], [[Sistema - Porta de Segurança Deslizante]], [[Sistema - Modelos Guardados (SavedModels)]]
