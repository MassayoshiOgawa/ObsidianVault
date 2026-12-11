---
tipo: técnica
status: ativo
verificacao: testado no Studio (Base Invaders, 2026-12-10)
criado: 2026-12-10
atualizado: 2026-12-10
seção: 12 - Boas Práticas
tags: [roblox, técnica, modelagem, z-fighting]
---
# Z-fighting: faces alinhadas que piscam

## Esclarecimento do usuário (2026-12-10)
> O que o usuário chama de *overlap* é deixar duas partes **estritamente uma em cima da outra, a ponto de as faces se alinharem** e, quando a câmera se mexe, **ficarem piscando**. **Não é** o fato de uma peça estar em cima ou dentro de outra: isso **está tudo bem**. O problema é o **bug visual**.

(Antes disso eu tinha entendido que nenhuma peça podia se sobrepor. Isso estava errado e foi corrigido: D-011.)

## O que é o problema
**Z-fighting:** duas **faces no mesmo plano**, apontando para o **mesmo lado** e se **sobrepondo em área**, e as duas **visíveis**. A placa de vídeo não sabe qual desenhar e alterna. Exemplos:
- Duas peças com a **mesma face de cima na mesma altura** (uma peça em cima de outra com a mesma largura e o mesmo topo).
- Uma moldura colada por cima de um batente com a mesma largura e a mesma face externa.
- Um cabeçote que termina na mesma face dos montantes que ele atravessa.

## O que NÃO é problema
- Uma peça dentro de outra, ou atravessando outra, quando as **faces visíveis não coincidem** (uma sai para fora da outra, ou fica escondida).
- Peças que apenas **encostam** (faces viradas uma para a outra, sem área visível).
- Peças em animação que se atravessam (dobradiça).

## Como corrigir
1. **Descolar a face:** deslocar uma das faces por uma fração (0.01 a 0.05 stud) para que uma saia na frente da outra.
2. **Mudar o tamanho:** deixar a peça de cima levemente maior ou menor, para as faces não ficarem no mesmo plano.
3. **Esconder a face:** se a peça de baixo ficar totalmente dentro, diminua-a para que a face dela não fique no mesmo lugar.
4. Escolher **materiais ou cores** diferentes ajuda a ver o problema, mas **não o resolve**.

## Como conferir
- **Visualmente:** girar a câmera em volta do modelo e olhar as bordas (é o teste que o usuário usa).
- **Por script (auxiliar):** para cada par de peças, achar **faces no mesmo plano, com a mesma direção e com área de sobreposição**. É isso que pisca. A simples interseção de caixas **não serve**: ela aponta como problema peças que estão só uma dentro da outra.

> **Receita completa e automática para modelos gerados por código:** [[12 - Boas Práticas/Gerar Modelos por Código Sem Z-Fighting]].

## Método que funcionou em modelos gerados por código (2026-12-11, arbustos)
Remendar depois **não converge** (cada ajuste cria outro alinhamento). Funciona **construir já testando**: ao criar cada peça decorativa, testar contra todas as que já existem; se alguma face de mesma direção ficar a menos de **0,08 stud** de outra e se sobrepuser, **sortear de novo**; se não achar lugar, **não criar a peça**. Manter as peças pequenas **a pelo menos 0,15 stud das bordas** da face onde ficam e dar **profundidades diferentes**. Ignorar faces voltadas para baixo. Cuidado: o `LookVector` aponta para **-Z** local; ao mover uma face por um eixo, usar a direção real do eixo.

## Relacionados
- [[14 - Projetos/Base Invaders/03 - Decisões]] (D-010 e D-011)
- [[14 - Projetos/Base Invaders/02 - Arquitetura]]
- [[12 - Boas Práticas/Organização do Workspace]]
