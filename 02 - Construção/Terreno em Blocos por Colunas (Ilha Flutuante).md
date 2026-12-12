---
tipo: técnica
seção: construção
tags: [roblox, construção, terreno, procedural, ilha-flutuante]
status: ativo
verificado-em: 2026-12-10
verificacao: verificado-no-studio
criado: 2026-12-10
atualizado: 2026-12-10
---
# Terreno em blocos por colunas (ilha flutuante)

Como gerar um terreno "de blocos" (estilo Minecraft) com `Part`s, sem usar o `Terrain` do Roblox, de forma **repetível** e com poucas peças. Exemplo real: [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Mapa Ilha Flutuante]].

## Por que Parts e não `Terrain`
- A grade de construção e as consultas do servidor (`GetPartBoundsInBox`, apoio) trabalham com **Parts**; Parts ancoradas funcionam sem surpresa.
- Os blocos alinham com a grade de 4 studs, e dá para ler cada peça no Explorer.

## Ideia em uma frase
O terreno é uma tabela de **colunas** (uma por célula de 4x4). Cada coluna tem **topo**, **profundidade** e **espessura de terra**; colunas vizinhas iguais viram **uma peça só**.

## Passo a passo
1. **Níveis.** Nível 0 = o bloco de cima do chão; a face de cima dele fica na altura do chão antigo (y = 1). Nível k tem a face de cima em `1 + 4k`. Alinhe X/Z à grade (origem 0,0).
2. **Forma da ilha.** Retângulo arredondado: `rho = (|dx/a|^n + |dz/b|^n)^(1/n)` (n = 3.2). Multiplique `rho` por `1 + 0.07 * ruido` para a borda irregular. Dentro se `rho < 1`. **Esqueça a raiz `1/n` e a conta engana** (foi o erro que o conferidor do gerador pegou).
3. **Zona reservada.** Defina o retângulo que precisa ficar plano (plataformas de base) e **confira por código** que os cantos têm `rho < 0.85`. Sem montanha dentro dele.
4. **Profundidade (parte de baixo).** `profundidade = min + (max - min) * (1 - rho^p)^q * f(ruido)`, arredondada para passos de 2 níveis. O ruído de baixa frequência dá pilares largos; passos grandes reduzem as peças.
5. **Montanhas.** Para cada uma: `t = 1 - distancia / (raio * (1 + 0.22 * ruido))`, altura `floor(H * t + 0.35)`. Depois **limite o degrau**: repita "a coluna não passa de (vizinho mais baixo + 1)" até estabilizar. Degrau de 1 bloco = 4 studs = dá para pular (R6 pula 7,2).
6. **Camadas por coluna.** Laje de **grama de 1 stud** no topo; terra (de 0 a 4 níveis, contando o nível de cima); pedra até o fundo. A laje fina é o truque que faz as faces dos degraus mostrarem terra e pedra.
7. **Fundir.** Para cada tipo (grama, terra, pedra), a chave da coluna é "nível de cima : nível de baixo : recuo". Varra a grade e junte retângulos de chaves iguais (até 8x8 blocos). Isso derrubou o número de peças a ~12 mil.
8. **Ilhas menores.** Posição sorteada (`Random.new(seed)`) sobre a forma da ilha principal com `rho` de 1.22 a 1.85, sem encostar nas outras (`distância > r1 + r2 + folga`) nem na principal; cada uma é um disco com borda ruidosa, profundidade que afunila e, as maiores, um morrinho.
9. **Cenário antigo.** Mova o chão velho para `ServerStorage` (não apague): o topo coplanar com a grama nova daria z-fighting (D-011).

## Armadilhas
- **`require` guarda em cache** o módulo: ao mudar o `Config`, clone o ModuleScript e dê `require` na cópia.
- **`math.noise` vai de uns -0.8 a 0.8** (média 0), e dá 0 em pontos inteiros: some 0.37 / 0.71 às coordenadas e normalize (`0.5 + n * 0.75`).
- **Use `Folder`, não `Model`**, para milhares de peças (com `StreamingEnabled`, `Model` Atomic carrega tudo junto).
- **Testar andar e pular no Play por script:** o `ControlModule` sobrescreve `Humanoid.Jump` todo frame; use `Humanoid:ChangeState(Enum.HumanoidStateType.Jumping)` e `Humanoid:MoveTo`.
- **Capturas com a câmera de edição** (`screen_capture` com `camera_position` e `look_at_position`) mostram as montanhas e a parte de baixo; a interface do jogo aparece por cima, é normal.

Relacionados: [[02 - Construção/Terreno]], [[02 - Construção/Grade por Item e Orientação para o Jogador]], [[02 - Construção/_Índice]]
