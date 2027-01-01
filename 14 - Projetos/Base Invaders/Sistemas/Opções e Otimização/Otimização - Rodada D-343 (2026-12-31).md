---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-31
atualizado: 2026-12-31
resumo: Quarta rodada de otimização (D-343): placares de doação viram uma imagem de longe, nuvens numa peça só, telas de amostra arquivadas; antes x agora, custo de cada script e o que não ajuda
tags: [roblox, sistema, base-invaders]
---
# Otimização - Rodada D-343 (2026-12-31)

Parte de [[Sistema - Otimização Automática]]. Rodada anterior: [[Otimização - Rodada D-271 (2026-12-25)]].

## Pedido do usuário
Já que o jogo ganhou muita coisa, estudar, melhorar e acrescentar ao sistema de otimização: mais fps, **nada diferente na gameplay**.

## O que pesava e o que foi feito
| O que pesava | Solução | Medido |
|---|---|---|
| **Placares de doação** (`DonationGive`, `DonationRanking`, `DonationGlobal`): cada rosto, texto e contorno é um pedido separado à placa de vídeo | Módulo novo **`FlatBoards`**: a mais de 45 studs o conteúdo (`Back`) entra num `CanvasGroup` (a tela vira **uma imagem só**); a menos de 35, ou olhando pela luneta, volta ao normal | Olhando para eles: 145 desenhos viram 60. Ligado e desligado no mesmo Play, qualidade 10: placa −0,81 ± 0,23 ms, processador −1,09 ± 0,22 ms; na qualidade 1, cerca de −0,3 ms de cada (perto da margem de erro) |
| **Nuvens**: 132 peças movidas uma a uma, 15 vezes por segundo | Todas soldadas a uma peça invisível (`Carrier`), e só ela anda; a que dá a volta troca a própria solda. A peça invisível **nunca volta ao começo**: se voltasse, as 132 soldas mudariam no mesmo quadro, um tranco de 17 ms a cada 8 minutos e meio (medido). Assim, no máximo 5 mudam juntas (8 juntas: 1,7 ms) | 9,8 → 4,3 ms por segundo |
| **Barra de vida dos 2 bonecos**: procurava tudo a cada quadro | Procura 5 vezes por segundo; a vida continua lida a cada quadro | 3,5 → 1,6 ms por segundo |
| **Telas de amostra antigas** (`UIShowcases`, 3.334 objetos mandados a todo jogador, de pedestais que já não existem) | Arquivadas em `ServerStorage/OldTemplates_Backup/UIShowcases_antes_D343`, com o `UIShowcaseClient` | Menos coisa para baixar e guardar na memória; não medi o tempo de entrada |
| **Vitrine cheia** | Esvaziada a pedido (`Vitrine_antes_D343`) | Entra na tabela abaixo |

## Antes x agora (partida com 54 itens, 1 jogador, PC do usuário, 8 vistas)
Antes = com a Vitrine cheia, no mesmo dia. As duas medidas são de Plays diferentes: diferença de até 1 ms pode ser do PC.

| | Qualidade 1, antes | Qualidade 1, agora | Qualidade 10, antes | Qualidade 10, agora |
|---|---|---|---|---|
| fps | 60,0 (limite) | 60,0 (limite) | 52,6 | 54,6 |
| Placa de vídeo | 4,59 ms | 3,78 ms | 13,49 ms | 12,73 ms |
| Processador | 6,62 ms | 5,88 ms | 11,26 ms | 10,26 ms |
| Desenhos por quadro | 175 | 136 | 222 | 182 |

**Na qualidade 1, que o usuário usa, o fps já estava no limite de 60:** o ganho é folga, não número maior na tela.

## Cuidados ao mexer
- **Placares:** o `FlatBoards` só começa depois do atributo `Ready` do `DonationGlobal`, posto no fim do `DonationClient`. Quem procurar `Back` pelo caminho depois disso deve usar `FindFirstChild("Back", true)`, porque de longe ele está dentro de `Flat`.
- **Som de botão:** trocar um botão de lugar dispara `DescendantAdded`, e o clique tocaria dobrado. O `UiSound.hook` agora lembra quem já foi ligado (Base e lobby).
- Cópias de antes: `*_D343_before` em `OldTemplates_Backup`, com o atributo `Alvo`.

## Medido, sem ganho (não refazer)
- **Arbustos** (54 desenhos por quadro): sem eles ou sem a sombra deles, diferença dentro do erro.
- **Bonecos de teste**, arma na mão (FAMAS) e arma de fora: dentro do erro.
- Agrupar os placares só por `ZIndex` global: 145 → 125, pouco perto da imagem única.
- **`CombatClient`**: 0,7 ms por quadro, espalhado; a maior parte isolada é a busca do alvo no círculo, 0,18 ms. Não mexi: é a mira.

## Testado (Play, 1 jogador)
Placares iguais na foto ampliada 3 vezes a 70 studs; rolagem da lista guardada na ida e volta; 1 clique = 1 som depois de várias trocas; nenhum tranco na troca; opção desligada devolve tudo; nuvens no lugar da fórmula antiga (até 0,25 stud de atraso, o passo do movimento) e a 3 studs por segundo; a conta das voltas comparada com a antiga em 7 momentos, até 10 horas depois, sem diferença; barra dos bonecos; tutorial no Galaxy A16 simulado; FAMAS na mão; lobby abre o menu; 0 erros no console.

**Não testado:** celular de verdade, jogo publicado, 2 jogadores, compra real e teste da base com as armas novas.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas - Planejado]]
