---
tipo: sistema
status: implementado
verificacao: parcial (versão 2 medida e vista por captura; o script de cor foi testado no Play na versão 1, e é o mesmo; o usuário vai analisar)
criado: 2026-12-10
atualizado: 2026-12-23
dependências: []
resumo: Árvores de blocos com folhas de cor sorteada, espalhadas pela ilha
tags: [roblox, sistema, árvores, cenário, base-invaders]
---
# Sistema - Árvores

## Resumo
10 árvores feitas só de **blocos** (cubos e paralelepípedos; sem bolas, sem cilindros), de **15 a 45 studs de altura**, com **galhos** que se espalham e **cor das folhas sorteada por um script** em cada árvore. **Versão 2 (2026-12-10)**: o usuário pediu para trocar as bolas por blocos, tirar as raízes e aumentar a largura (até 60 studs). Estão **colocadas na ilha principal** (`Workspace/Trees`) para o usuário analisar; ele decide se mantém ou tira.

## Árvores espalhadas na ilha (2026-12-10, D-030)
`Workspace/TreesAroundBig`: **23 árvores** (13 da maior, `Tree10`, e 10 variadas), por cima das 10 originais de `Workspace/Trees` (margem norte, mantidas). Giro aleatório só em Y (0 a 360°). Posição por "melhor candidato" (cada árvore vai para o ponto mais longe das outras), mínimo de 5 studs de folga do `Big` e 2 entre árvores, copas inteiras dentro de 93% do raio da ilha (chegam perto das bordas). Conferido por código: **0 peças a menos de 2 studs do `Big`**. Extensão: x -350..114, z -216..175. Proporção: das novas, 57% são `Tree10`; contando também as 10 originais, são 42%.

## Mudanças da versão 1 para a 2 (pedido do usuário, 2026-12-10)
- Folhas de bola -> **blocos** (cubos e paralelepípedos). Galhos também são barras retangulares.
- **Sem raízes**: só tronco, galhos e folhas.
- Largura (eixos X e Z): de 12x12 para **20 a 60 studs conforme a altura** (proposta do Claude para a escala: 15 de altura = 20 de largura, 45 = 60).
- Ficam **no Workspace**, não são apagadas ao final.

## Descrição do funcionamento
- Origem do modelo (`WorldPivot`) = centro do tronco no nível do chão (topo do chão da ilha = y = 1).
- **Cor das folhas:** ao entrar no jogo, o script `LeafColor` de cada árvore sorteia um número **inteiro de 1 a 100** (atributo `LeafNumber`) e pinta as peças `Leaf`: 1 = verde bem escuro (14,58,22), 100 = verde claro normal (112,178,64). Fora do jogo (Edit) elas aparecem em verde médio.
- Só o tronco colide; galhos e folhas não.

## Scripts, módulos e objetos
| Caminho exato no Studio | Tipo | O que faz |
|---|---|---|
| `Workspace/Trees/Tree01` ... `Tree10` | Model | As 10 árvores, na margem norte da ilha principal (2 fileiras, z = -150 e z = -208), fora da zona das plataformas |
| `Workspace/Trees/TreeNN/LeafColor` | Script | Sorteia o número e pinta as folhas |

## Medidas (no Studio, caixa conservadora)
| Árvore | Altura | Largura X | Largura Z | Limite pedido (proposto) | Peças |
|---|---|---|---|---|---|
| Tree01 | 15 | 12,3 | 14,0 | 20 | 47 |
| Tree02 | 18 | 17,0 | 16,7 | 24 | 48 |
| Tree03 | 21 | 19,4 | 24,6 | 28 | 53 |
| Tree04 | 25 | 21,1 | 28,0 | 33 | 59 |
| Tree05 | 28 | 32,4 | 24,5 | 37 | 59 |
| Tree06 | 32 | 34,2 | 31,3 | 43 | 65 |
| Tree07 | 35 | 39,2 | 40,8 | 47 | 70 |
| Tree08 | 39 | 45,3 | 40,7 | 52 | 71 |
| Tree09 | 42 | 45,1 | 46,9 | 56 | 77 |
| Tree10 | 45 | 54,4 | 56,5 | 60 | 82 |
Nenhuma peça é bola ou cilindro (conferido por código).

## Textos do jogo (em inglês)
Nenhum.

## PC e celular
Cenário estático (47 a 82 peças por árvore, cerca de 640 no total). Desempenho no celular não testado.

## Correção do z-fighting das árvores (2026-12-11)
- **Problema (apontado pelo usuário):** árvores ao redor da ilha principal piscavam (z-fighting). Medi: **372 pares de faces coplanares** em `TreesAroundBig` (21 árvores) e **300** em `Trees` (18 árvores), todos **dentro da mesma árvore** (folhas com folhas, folhas com tronco); **0** entre árvores e **0** contra o mapa.
- **Correção:** para cada par, a peça menor (folha primeiro) teve **uma face deslocada** (0,12 a 0,6 stud, para fora ou para dentro, mantendo a face oposta), escolhendo o primeiro deslocamento sem novo conflito, em até 12 passadas. Resultado: **0 conflitos** nas duas pastas; **0** entre árvores; **0** contra o mapa e outros objetos. Maior dimensão de peça: 24,5 studs (sem peças esticadas demais). Conferido por captura de tela: as árvores mantêm a forma.
- **Como detecta** (mesma regra da [[12 - Boas Práticas/Gerar Modelos por Código Sem Z-Fighting]] e da [[12 - Boas Práticas/Peças Sem Sobreposição (Z-Fighting)]]): faces de mesma direção (produto escalar acima de 0,999), diferença de plano menor que 0,08 e retângulos sobrepostos (teste de eixos separadores, serve para peças giradas); faces voltadas para baixo são ignoradas.
- **Desfazer:** a correção foi gravada como uma ação do Studio ("Fix tree z-fighting"); **Ctrl+Z** logo após desfaz (depois de salvar e reabrir não desfaz).
- **Lição:** árvores geradas por escala e giro aleatórios **também** têm faces coplanares; ao gerar modelos por código, rodar a checagem antes de entregar.
- **Não verificado:** o piscar de verdade só se vê movendo a câmera no jogo; o usuário confirma.

## Limitações conhecidas
- As árvores têm o mesmo estilo (copa larga em blocos); muda tamanho, número de galhos e posição.
- Ocupam a margem norte e **bloqueiam a construção ali** (cenário).
- Para mover: `modelo:PivotTo(CFrame.new(x, 1, z))`.

## Testes realizados
**Por mim:** medidas (tabela), captura de tela, verificação de formas (todas blocos). O script de cor foi testado no Play na versão 1 (10 números diferentes, de 14 a 99, cores do escuro ao claro); o código é o mesmo, **mas não rodei de novo o Play na versão 2**.
**Não testado:** o usuário ainda não viu; celular.

## Malhas divididas (D-249, 2026-12-23)

As árvores iguais dividem a mesma malha, para o motor desenhá-las juntas: ver [[Sistema - Arbustos]], seção com o mesmo título.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Mapa Ilha Flutuante]], [[00 - Guias/04 - Como Adicionar um Sistema]]
