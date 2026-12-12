---
tipo: técnica
status: ativo
verificacao: testado no Studio (arbustos do Base Invaders, 2026-12-11: 0 faces sobrepostas nos 5 modelos)
criado: 2026-12-11
atualizado: 2026-12-11
seção: 12 - Boas Práticas
tags: [roblox, técnica, modelagem, z-fighting, geração-por-código]
---
# Gerar modelos por código sem z-fighting (receita pronta)

Aprendizado do usuário pedido em 2026-12-11: depois que os arbustos piscaram, ele pediu para eu **anotar como resolvi, para fazer certo e de forma automática da próxima vez**. Regra de fundo: [[12 - Boas Práticas/Peças Sem Sobreposição (Z-Fighting)]] (D-011: só importa quando **duas faces de mesma direção ficam no mesmo plano e se sobrepõem**).

## O que deu errado (não repetir)
1. Gerar tudo sorteado e **consertar depois** (empurrar faces, esticar peças): **não converge**. Cada conserto cria outro alinhamento; as peças chegaram a crescer até 40 studs numa das tentativas.
2. Saliências e flores sorteadas com a borda **colada** à borda do corpo, e várias peças com a **mesma profundidade** sobre a mesma face.
3. **Bug de eixo:** o `LookVector` de uma peça aponta para **-Z** local. Ao mover "a face do eixo 3" usei +Z e a face andava para o lado errado. Use sempre o vetor real do eixo (`{Right, Up, Look}`) ou `Vector3.new(0,0,-1)`.

## Receita (fazer sempre, sem o usuário pedir)
1. **Detector:** para cada peça, listar as faces (3 eixos x 2 sinais). **Ignorar faces voltadas para baixo** (`n.Y < -0.99`). Dois faces são problema se: `n1·n2 > 0.999` (mesma direção), `|n1·(centro2 - centro1)| < 0.08` (quase no mesmo plano) e os retângulos **se sobrepõem** nos dois eixos tangentes (usar a meia-extensão projetada: `h = t1*|e1·base| + t2*|e2·base|`; sobreposição se `|base·(c2-c1)| < h1+h2-0.01`).
2. **Corpos principais primeiro:** se duas faces coincidirem, deslocar **uma face** (a do corpo menor) por 0,15 a 0,4 stud, com sinal aleatório; repetir até zerar (poucos corpos, converge em 0 a 3 passadas).
3. **Detalhes depois, um por um, já testados:** sortear a posição, criar a peça **sem pai**, testar contra todas as faces já aceitas (e entre as partes do mesmo detalhe, ex.: flor e miolo); se houver problema, **sortear de novo** (até 300 vezes); se esgotar, **não criar o detalhe**. Nunca "aceitar e consertar depois".
4. **Folgas por construção:** detalhes a **pelo menos 0,15 stud** das bordas da face onde ficam (reduzir o tamanho do detalhe se a face for pequena, com fator sorteado 0,6 a 0,95 para sobrar espaço de deslizar); **profundidades sorteadas** (ex.: 0,7 a 1,5 nas saliências e 0,4 a 1,0 nas flores), assim dois detalhes na mesma face quase nunca ficam no mesmo plano.
5. **Conferir o modelo final já posicionado** (depois do `PivotTo`) com o mesmo detector e relatar o número. Meta: **0**.
6. Capturar a tela de 3 ângulos; lembrar o usuário de que o piscar real só se vê **com a câmera se mexendo**.

## Notas práticas
- Chamadas de `execute_luau` muito longas podem devolver "alvo inacessível" mesmo tendo executado: **conferir o estado** com uma chamada curta antes de repetir.
- O detector varre tudo em ordem quadrática; para ~100 peças leva centésimos de segundo.
- Ao **espalhar** modelos já prontos pelo mapa, repetir o teste do modelo contra as peças vizinhas (árvores, outras plantas) antes de aceitar a posição.

Relacionados: [[12 - Boas Práticas/Peças Sem Sobreposição (Z-Fighting)]], [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Arbustos]], [[14 - Projetos/Base Invaders/03 - Decisões]] (D-011)
