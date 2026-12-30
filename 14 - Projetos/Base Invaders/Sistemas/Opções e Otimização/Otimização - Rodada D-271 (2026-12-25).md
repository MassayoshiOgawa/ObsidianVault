---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-25
atualizado: 2026-12-25
resumo: Terceira rodada de otimização (D-271): pedra e pegadas escondidas saem da tela, arma em corpos soldados, mira mais leve; prova antes x agora, limite do que ainda dá para ganhar, travadas do PC e o que não ajuda
tags: [roblox, sistema, base-invaders]
---
# Otimização - Rodada D-271 (2026-12-25)

Parte de [[Sistema - Otimização Automática]]. Rodadas anteriores: [[Otimização - Números e Testes]]. Como medir: [[Medir FPS no Studio (Método e Lições)]].

## Pedido do usuário (2026-12-25)
Otimizar mais o jogo: aumentar o fps e melhorar o desempenho **sem alterar nada na gameplay**; a única diferença que o jogador pode perceber é o ganho. Medir como está e comparar com depois. A intenção é aumentar bastante o fps.

## Resultado
- **Qualidade gráfica 1 (a que o usuário usa): o jogo já estava no limite de 60 fps e continua nele.** O ganho ali é folga no processador e na placa, não fps. "Aumentar bastante" **não aconteceu** nessa qualidade.
- **Qualidade máxima (21): 29,1 para 32,8 fps (+12%, com erro de ± 2,1 fps)**, quase tudo dentro da base e na entrada dela.
- **Qualidade 10:** igual dentro do erro.
- Nada na aparência nem na gameplay mudou (ver "Testes").

## O que pesava e o que foi feito
| Causa medida | Solução | Onde |
|---|---|---|
| 43 uniões grandes de pedra e terra (110 mil triângulos) embaixo da grama: ninguém vê, mas a placa passava por todos os triângulos, uma vez para a imagem e uma ou duas para as sombras | Saem **desta tela** (`Parent = nil`) enquanto a câmera não pode vê-las e voltam no mesmo quadro em que poderiam aparecer. Como sabe: um mapa das células sem grama, sem raios; na dúvida a peça fica. O personagem conta como segunda câmera, então a parede que ele pode tocar está sempre lá. Hoje saem 18 das 43 para quem está em cima da ilha, 6 no spawn azul, 0 no poço | módulo `HiddenGround` |
| Pegadas atrás de uma parede: o motor monta de novo cada quadradinho em todo quadro, mesmo tampado (0,7 a 0,9 ms do processador) | A folha é desligada quando as linhas da câmera aos 4 cantos dela cruzam o **mesmo** bloco sólido; volta antes de a parede descobri-la, e no mesmo quadro se a parede quebra | módulo `HiddenFootprints`; `FootprintLook.apply` junta "quem pode ver" com "está tampada" |
| Arma na mão: todas as peças movidas uma a uma por quadro (arma de 47 peças: 176 a 207 µs) | Um corpo por grupo que se mexe (corpo, ferrolho, alavanca, pente), o resto soldado: 29 µs. Medida, escala e solda feitas uma vez por arma (`makeReady`) | `Combat/Lib/ViewModel` |
| `CombatClient`: refazia a lista de inimigos e projetava pontos pelo motor em todo quadro | Lista refeita só quando alguém entra, sai ou troca de corpo (`foesNow`); `mayTouchCircle` em conta pura; `canShoot` por último. De 1,2 para cerca de 0,7 ms por quadro (Plays diferentes, sem corrigir a velocidade do processador) | `CombatClient` |
| Aparência: câmera dentro de um bloco via o miolo dele | O miolo sai enquanto a câmera está dentro do bloco | `WallCores` |

## Números: prova final
Oito Plays novos, quatro "antes" e quatro "agora" (ordem A B B A A B B A), partida com 131 itens, 7 vistas, câmera balançando. **Mediana dos 4 Plays** (passei da média para a mediana depois de ver um Play lento por causa do PC).

| Situação | fps antes | fps agora | Leitura |
|---|---|---|---|
| Qualidade 1, só este Studio | 59,6 | 59,3 | no limite de 60 nos dois |
| Qualidade 1, os dois Studios abertos | 58,9 | 59,5 (± 1,2) | dentro do erro |
| Qualidade 10 | 48,6 | 49,3 (± 2,2) | dentro do erro |
| Qualidade 21 | 29,1 | 32,8 (+3,6 ± 2,1) | ganho provável |

| Vista | Qualidade 21 | Qualidade 10 | Desenhos na 1 | Mil triângulos na 1 |
|---|---|---|---|---|
| Dentro da base | 26,6 para **32,4** | 38,2 para 46,7 | 193 para 137 | 186 para 114 |
| Entrada da base | 26,4 para **32,5** | 42,4 para 48,0 | 198 para 162 | 217 para 144 |
| Base olhando para fora | 31,2 para 33,5 | 54,2 para 55,2 | 77 para 77 | 66 para 65 |
| Spawn azul | 28,5 para 28,2 | 50,4 para 49,4 | 237 para 195 | 235 para 216 |
| Torreta | 33,1 para 35,2 | 55,1 para 44,0 | 122 para 111 | 132 para 101 |
| Mapa, do alto | 25,6 para 25,9 | 51,4 para 45,0 | 287 para 215 | 239 para 176 |
| Campo aberto | 29,9 para 32,9 | 54,8 para 59,2 | 103 para 98 | 96 para 74 |

- **Torreta e mapa na qualidade 10 saíram piores na tabela, e não são:** medindo ligado e desligado no **mesmo** Play, o `HiddenGround` poupa 2,8 ± 0,7 ms na torreta e 0,2 ± 0,4 no mapa. A placa perde velocidade com o calor: a mesma vista foi de 7,9 para 14,4 ms em 30 segundos.
- **Placa poupada pelo `HiddenGround`, no mesmo Play (ms):** base 0,8 ± 0,3 na qualidade 1, 1,3 ± 0,5 na 10, 1,8 ± 0,7 na 21; entrada 0,6 ± 0,2 na 1 e 3,1 ± 0,7 na 10.
- **Linha principal do processador na qualidade 1 (ms, corrigida pela velocidade do relógio):** base 4,48 para 3,93; mapa 5,17 para 4,75; spawn 4,80 para 4,50; entrada 4,50 para 4,27; defesa 3,83 para 3,91.
- A primeira medida do dia (48, 42, 42, 39 e 51 fps na qualidade 1) **não serve de "antes"**: a versão antiga, medida de novo no mesmo cenário, deu 58,9.

## Quanto ainda dá para ganhar (limite medido)
Tirando da cena **tudo** o que não aparece na tela: 1,4 a 2,7 ms na qualidade 1, 6,4 a 8,8 na 10 e 8,0 a 8,5 na 21. Está espalhado: plantas, ilhinhas, grama, blocos, terra e miolos valem 1,4 ms cada ou menos. Cada um pediria um sistema próprio por um ganho dentro do erro.

**As sombras são o maior custo que sobrou**, e só diminuem mudando a imagem:
- `Lighting.GlobalShadows = false`: 4,1 a 4,4 ms na 10 e 4,6 a 6,4 na 21. Um script pode mudar só na tela de um jogador (ideia I-116).
- `Lighting.PrioritizeLightingQuality = false`: 5,3 ms na 10 e **11,4 na 21** (dentro da base). A sombra definida some e a luz de dentro da base muda de cor. Só muda no Studio, para todos. **Não usado.**
- Na qualidade 1 não há sombra do sol: nenhuma das duas faz diferença.

## O que NÃO ajuda (medido nesta rodada, não refazer)
- Placas do `HiddenFloor` saindo junto com a pedra (libera 0 de 173); fundir árvores e arbustos (sem **nenhuma** planta: 0,4 a 0,5 ms); esconder plantas atrás das paredes; aparar sombras por grupo; fundir, esconder ou ordenar os miolos de perto para longe; guardar o HUD; manter as duas armas prontas (5 ms uma vez por troca).
- Miolos (`WallCores`) na qualidade 1: neutros. Ficam por causa da 10 e da 21.
- `Highlight` e `ViewportFrame`: nenhum aparece na partida. Grama do terreno (`Terrain.Decoration`): 0 células, nada a ganhar. Nuvens: 0,4 a 1,2 ms, mas aparecem.
- **Lobby: não precisa.** O fundo da tela é opaco, não há personagem e o streaming não envia o mapa: 1 peça no cliente, 60 fps nas qualidades 1, 10 e 21, placa em 1,4 a 1,6 ms na 1 e na 10 e 6,5 na 21.

## Travadas de ~200 ms: não são do jogo
O quadro para 180 a 220 ms esperando a placa (`Present > waitOnGpu`), de 0 a 9 vezes por minuto. Aparece com o otimizador ligado (1 em 56 s) e desligado (1 e 0 em 56 s) e **também no editor, sem Play** (227 ms); no céu vazio, nenhuma. O driver Intel do PC é o 27.20.100.9664, de 2021; a Intel já publica o 31.0.101.2145 para esta família (**não testado** se resolve; o da Dell é o mais seguro).

## Testes
- **`HiddenGround`:** 10.525 câmeras e 1.787.760 raios contra o mapa inteiro, 0 buracos. Pulo da base para o poço: os triângulos voltam no mesmo quadro.
- **`HiddenFootprints`:** 6 mil quadros com a câmera andando e pulando, 846 mil linhas, 0 folhas apagadas que deveriam aparecer, também com o servidor quebrando 60 blocos ao vivo.
- **`ViewModel` novo contra o antigo:** 52 mil comparações de posição; maior diferença 0,00002 stud.
- **Mira:** 60 mil situações sorteadas, mesma resposta em todas; lista de inimigos com 2.284 mudanças, no máximo 1 quadro de atraso.
- **Partida sozinho:** atacante no poço, torreta destruída em 5 tiros, bloco quebrável (mira, rachaduras, recarga no meio, quebra no 8º), 4 bonecos seguidos, fim e volta dos 131 itens; 0 avisos e erros no console dos dois lados.
- **Aparência:** fotos com o otimizador desligado e ligado, ponto a ponto, construção e partida, dia e noite, qualidades 1, 10 e 21: iguais (sobram nuvens andando, estrelas piscando e o cano da torreta girando).
- **Travadinhas na qualidade 1:** andar, pular, recarregar e trocar de arma em 22 s: 1 quadro acima de 40 ms. Trocar de arma ficou ~1,4 ms mais caro, uma vez por troca.
- Um teste de fim de partida deu 20 moedas à conta do criador (a que tem 5 milhões para testes).
- **Não testado:** segundo jogador de verdade e espectador espelhado (mesmo `ViewModel`, conferido só por números) e celular.

## Cuidados ao mexer
- **Buraco novo na grama da ilha:** o `HiddenGround` refaz o mapa sozinho. Peça nova embaixo da grama só entra se for união em `MapIsland/MainIsland`.
- **Mudar uma pegada (`gui.Enabled`):** nunca direto; mudar `sheet.on` e chamar `FootprintLook.apply(sheet)`.
- **Arma nova com peça que se mexe sozinha:** ela precisa ter o próprio grupo no `ViewModel`, senão fica soldada ao corpo.
- **Cópias de antes:** `ServerStorage/OldTemplates_Backup`, `*_D271_before`, com o atributo `Alvo` (o caminho do script). Não apagar.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
