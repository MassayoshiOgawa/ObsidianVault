---
tipo: sistema
status: implementado
verificacao: parcial (criada e vista por captura no Studio em edição; o usuário vai avaliar o lugar e o tamanho)
criado: 2026-12-11
atualizado: 2026-12-31
dependências: []
resumo: Bloco no Workspace onde o Claude coloca tudo o que cria para o usuário avaliar
tags: [roblox, sistema, vitrine, organização, base-invaders]
---
# Vitrine de Modelos

## Resumo
Um bloco no `Workspace` chamado **`Vitrine de Modelos`**. É onde o Claude coloca **tudo o que cria a pedido do usuário** (arbusto, árvore, casa, bloco, construção, modelo), para o usuário não precisar procurar. Pedido do usuário em 2026-12-11; decisão D-034 em [[14 - Projetos/Base Invaders/03 - Decisões]].

## Regra (vale para as próximas sessões)
- **Novas criações pequenas** vão **em cima da vitrine**, em fila e sem encostar umas nas outras. **Não** colocar ao redor do spawn como antes.
- **Exceção:** coisas muito grandes (ex.: uma ilha inteira) não cabem; nesse caso o Claude avisa e escolhe o lugar.
- Depois que o usuário aprovar um modelo, ele pode ser movido para o lugar definitivo (decisão do usuário, não minha).
- A peça se chama exatamente `Vitrine de Modelos` (nome dado pelo usuário, em português, porque é ferramenta de desenvolvimento e não texto do jogo).

## Como está hoje (lido no Studio, 2026-12-11)
O usuário **mudou a posição e aumentou o tamanho** da vitrine depois que eu a criei (aprovou os arbustos em cima dela). Antes: 120 x 4 x 60 em (-92, 3, -84).
| Item | Valor |
|---|---|
| Peça | `Part` ancorada, `SmoothPlastic`, cinza-claro |
| Tamanho | **276 x 4 x 168** studs |
| Posição | centro em **x 249, y 3, z -28**; topo em y = 5 (a leste da ilha principal) |
| Conteúdo | os 5 modelos de arbusto (`Workspace/Bushes`), que servem de **moldes** para os 90 espalhados |

A **primeira** versão (tamanho, cor e lugar) foi escolha minha; **a atual é do usuário**.

## Para o Claude, ao colocar algo novo
1. **Ler a posição e o tamanho atuais da vitrine no Studio** (o usuário pode mexer) e usar o topo dela (y = 5) como chão do modelo e conferir que a peça fica a pelo menos alguns studs da borda.
2. Se a fila ficar cheia, **perguntar** ao usuário se amplia a vitrine ou cria outra (não ditado).
3. Registrar no Vault o que foi colocado ali (nota do sistema correspondente).

## Orientação e área útil (descoberto em 2026-12-11)
O bloco está **girado 90 graus**: a medida X da peça (276) corre no eixo **Z** do mundo e a Z (168) no eixo **X**. Posição (249, 3, -28). **Área útil no mundo:** x de 165 a 333 e z de -166 a 110; topo em y = 5. Antes de colocar algo, **conferir por raio** que há a Vitrine embaixo (a primeira leva de formatos ficou parte fora e foi movida).

**Conteúdo novo:** `Workspace/VitrineFormatos` (as 9 formas e a treliça do passo 1.3, em torno de x 175 a 251 e z -100 e -80), ver [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Formatos e Ferramenta Shape]].

## Não testado / pendências
- O usuário ainda vai ver o lugar e o tamanho.
- A vitrine é uma peça **visível no jogo**; antes de publicar, decidir se fica, se vira área de testes escondida ou se é retirada (não ditado).

## Vazia desde 2026-12-27 (D-287)

O usuário pediu para apagar tudo o que restava em cima dela (os 10 medkits e os 20 sons). Sobrou só o bloco, pronto para as próximas criações. As pastas `VitrineCameras`, `VitrineFormatos`, `VitrineCandidatos`, `VitrineNovas`, `VitrineUI`, `VitrineEstacoes`, `VitrineDispensers`, `VitrinePegadas`, `Vitrine - Armas do Combate` e `Bushes` continuam no Workspace, vazias. As tabelas acima descrevem 2026-12-11 e valem só como histórico.

## Esvaziada (D-343, 2026-12-31)

A pedido do usuário, tudo o que estava em cima do bloco foi para `ServerStorage/OldTemplates_Backup/Vitrine_antes_D343`. Ficaram o **Attacker Dummy** e o **Defender Dummy**. Os bonecos Dummy 1 a 6, que não ficam no bloco, continuam no lugar. Próximas criações: o bloco está livre.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Arbustos]], [[14 - Projetos/Base Invaders/Sistemas/Mapa e Cenário/Sistema - Árvores]]
