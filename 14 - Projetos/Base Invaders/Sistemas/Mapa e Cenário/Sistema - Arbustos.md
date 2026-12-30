---
tipo: sistema
status: implementado
verificacao: parcial (espalhamento conferido por código e capturas; medidas, 0 faces sobrepostas por código e capturas por mim no Studio em edição; script de cor ainda não rodou no Play; o usuário vai avaliar)
criado: 2026-12-11
atualizado: 2026-12-23
dependências: []
resumo: Arbustos de blocos com flores de cor sorteada, espalhados pelo mapa; e a correção do z-fighting
tags: [roblox, sistema, arbustos, cenário, base-invaders]
---
# Sistema - Arbustos

## Resumo
**5 modelos de arbusto** feitos só de **blocos** (sem bolas), pedidos pelo usuário em 2026-12-11 com base em duas imagens de exemplo (um bloco grande, um pequeno no topo e peças pequenas coloridas em volta). Ele pediu algo **mais elaborado** que o exemplo e com **formatos diferentes**. Por enquanto são só **modelos para dar feedback**: ficam em `Workspace/Bushes`, **em cima da [[14 - Projetos/Base Invaders/Sistemas/Construção/Vitrine de Modelos|Vitrine de Modelos]]** (primeiro foram colocados ao redor do spawn; o usuário pediu a vitrine em 2026-12-11). **Espalhados no mapa em 2026-12-11** (ver abaixo), depois que o usuário aprovou os modelos ("eles estão bons").

## Regra de cor (pedido do usuário)
Cada arbusto sorteia uma cor de flor entre **vermelho, roxo, azul, amarelo, branco e laranja**. Chance igual para cada uma é **proposta minha** (o usuário disse só "chance aleatória"). O sorteio é feito por um `Script` dentro de cada modelo (`FlowerColor`) que pinta todas as peças chamadas `Flower` e grava o resultado no atributo `FlowerColorName`.
No modo de edição os 5 modelos mostram cores fixas diferentes (vermelho, roxo, azul, amarelo, branco) só para comparar; o sorteio acontece ao rodar o jogo.

## Os 5 modelos (`Workspace/Bushes`)
| Modelo | Formato | Peças | Tamanho (X, Y, Z) |
|---|---|---|---|
| Bush01 | cubo grande com cubo girado no topo e dois cubos menores ao lado | 60 | 10,2 x 6,7 x 10,0 |
| Bush02 | sebe larga e baixa em degraus, com blocos nas pontas | 72 | 15,8 x 7,2 x 6,7 |
| Bush03 | torre em andares, cada um girado, com ponta fina no topo | 50 | 8,7 x 11,0 x 6,6 |
| Bush04 | aglomerado de 4 blocos de alturas diferentes, girados | 57 | 10,5 x 6,9 x 9,7 |
| Bush05 | anel de 6 blocos com topo de 3 blocos e centro baixo | 86 | 11,6 x 4,9 x 11,0 |

Cada um tem: corpos em `LeafyGrass` com **tons de verde diferentes por bloco**, **saliências** (blocos pequenos para fora) para a silhueta ficar irregular, e **flores** (placa com miolo marrom escuro; 6 a 13 por arbusto depois da correção do piscar). Todas as peças são `Block`, ancoradas, sem colisão nas saliências e flores. Origem do modelo (`WorldPivot`) no chão, no centro.

## Posições
Em cima da vitrine (topo em y = 5), em fila no eixo X, centro z = -84: Bush01 x -136, Bush02 x -114, Bush03 x -92, Bush04 x -70, Bush05 x -48; giros em Y diferentes. Fundo do modelo exatamente em y = 5.

## Espalhados pela ilha (2026-12-11, D-035)
`Workspace/BushesAroundMap`: **90 arbustos** (cópias dos 5 modelos de `Workspace/Bushes`), giro aleatório só em Y (0 a 360°), assentados no chão (y = 1). Primeiro lote de **60** (pedido: espalhar como as árvores); depois o usuário achou o resultado muito bom e pediu **mais 30**, do mesmo jeito.
- **Distribuição:** tipos equilibrados (19 / 18 / 19 / 17 / 17) e cores de flor sorteadas entre as 6 (azul 13, laranja 21, roxo 14, vermelho 10, branco 20, amarelo 12; o script do modelo sorteia de novo ao rodar o jogo). Espalhados pela ilha principal toda (grade de 5x4 sem áreas vazias, exceto as bordas oeste e uma célula do meio, onde há menos), pelo método "melhor candidato" (cada arbusto vai para o ponto mais longe dos outros).
- **Fora do meio, como pediu:** **0 arbustos** dentro da área antiga do `Big` (x -266..-46, z -93..67); o mais próximo fica a **8,4 studs** da borda dessa área (folga de 8 studs é escolha minha).
- **Debaixo das árvores é permitido:** folhas e galhos não colidem, então 15 dos 90 ficam sob a copa de uma árvore. **Tronco não:** 0 arbustos encostando em tronco (conferido).
- **Fora do caminho do resto:** nada em cima do spawn, dos itens de teste, da plataforma `Small` ou da vitrine (qualquer peça que não seja chão ou folhagem rejeita o lugar).
- **Sem se sobrepor entre si:** 0 pares de arbustos com sobreposição (distância entre centros maior que 90% da soma dos raios).
- **Sem piscar (z-fighting):** cada arbusto, depois de posicionado, foi testado contra as peças vizinhas (árvores e outros arbustos); **0 conflitos** de faces coplanares sobrepostas, nenhum precisou ser descartado nos dois lotes.
- **Peças:** 5817 peças nos arbustos espalhados (todas blocos, ancoradas), além das ~2500 das árvores. **Desempenho no celular não testado**; se pesar, fundir ou reduzir peças.
- **Se faltar:** o usuário pede mais; o método aceita novo lote (`BushesAroundMap` guarda o raio de cada arbusto no atributo `Radius`).

> **Estado lido no Studio em 2026-12-11 (depois do espalhamento):** `Workspace/BushesAroundMap` tem **87** arbustos (coloquei 90; o usuário mexeu) e `Workspace/Bushes` (os 5 moldes) está **vazia**. Para espalhar mais, usar como molde um arbusto de `BushesAroundMap` (os 5 tipos aparecem no prefixo do nome: `Bush01_`, `Bush02_`, ...).

## Correção do piscar (z-fighting, 2026-12-11, D-011)
O usuário viu blocos piscando ao girar a câmera em volta dos arbustos. **Causa:** saliências e flores sorteadas caíam com a face **no mesmo plano** de outra peça (por exemplo, lado da saliência alinhado ao lado do corpo, ou duas flores na mesma altura sobre a mesma face).
**O que fiz:** refiz os 5 arbustos com uma regra de construção, e não um remendo:
- Todo corpo, saliência e flor é **testado contra todas as outras peças**: duas faces **com a mesma direção, a menos de 0,08 stud uma da outra e que se sobrepõem** contam como problema.
- Saliências e flores ficam **a pelo menos 0,15 stud das bordas** da face do corpo, com **profundidades sorteadas** diferentes; se uma posição sorteada causar problema, sorteia de novo (até 300 vezes) e, **se não achar lugar, a peça não é criada**. Por isso há **menos flores** que antes (6 a 13 por arbusto).
- Os corpos principais têm uma das faces deslocada de 0,15 a 0,4 stud quando duas faces coincidem.
- Faces voltadas para baixo são ignoradas (ninguém as vê, ficam no chão).
- **Conferido por código nos 5 modelos já posicionados: 0 faces coplanares sobrepostas.** Visual: capturas de 3 ângulos sem piscar (o piscar de verdade só aparece com a câmera se movendo, então a confirmação final é do usuário).
**Armadilha que me custou duas tentativas:** o `LookVector` de uma peça aponta para **-Z** local; ao mover uma face do eixo 3 pelo `+Z`, a face andava para o lado errado e o conserto nunca convergia.

## Testes
- **Por mim (Studio em edição, 2026-12-11):** medidas, 0 peças que não sejam bloco, **0 faces coplanares sobrepostas** nos 5 modelos, capturas de tela de 3 ângulos. Primeira versão ficou **escura demais e com flores pequenas**: clareei o verde (222 peças) e aumentei as flores em 1,5 vez.
- **Não testado:** o script de sorteio de cor no Play; desempenho no celular com muitos arbustos (cada um tem 62 a 93 peças, então espalhar dezenas vai pesar como as árvores).
- **Usuário:** ainda vai avaliar os formatos.

## Pendências
- Feedback do usuário (quais manter, tirar, mudar).
- Se o usuário quiser **mais arbustos**: pedir a quantidade (ele disse que avisa).
- Possível otimização (fundir peças) se pesar no celular.

## Árvores e arbustos viraram uniões (D-225)

Nos dois places, as pastas `Trees`, `TreesAroundBig` e `BushesAroundMap` deixaram de ter Models: cada árvore ou arbusto é uma Folder com uma UnionOperation por grupo (nome + material + colisão). Árvore: Leaf (LeafyGrass), Trunk (Wood, com colisão), Branch (Wood). Arbusto: Leaf (LeafyGrass, uma união com colisão e outra sem), Flower e FlowerCenter. Material e cor mantidos; Leaf da árvore e Flower usam `UsePartColor` para os scripts `LeafColor` e `FlowerColor` seguirem pintando. Partes em Trees: 1007 -> 54. Os modelos originais estão em `ServerStorage/TreesBushesBackup` (não apagar).

## Malhas divididas (D-249, 2026-12-23)

As uniões iguais de árvores e arbustos agora usam a mesma malha (`SubstituteGeometry`): 465 uniões, 149 malhas. O motor junta num desenho só as peças de mesma malha. Forma, cor, material e colisão não mudaram, e os scripts `LeafColor` e `FlowerColor` continuam pintando cada uma. **Planta nova:** duplicar uma que já existe em vez de refazer a união. As de antes estão em `ServerStorage/OldTemplates_Backup/Map_D249_before` (não apagar).

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Árvores]], [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Mapa Ilha Flutuante]]
