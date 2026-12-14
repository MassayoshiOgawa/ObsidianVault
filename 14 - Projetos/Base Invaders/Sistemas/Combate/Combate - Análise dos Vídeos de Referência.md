---
tipo: referência
status: ativo
verificacao: n/a
criado: 2026-12-13
atualizado: 2026-12-13
resumo: Números medidos nos 17 vídeos de referência do combate em 1ª pessoa (bolinha roxa, balanço da arma, mira, recuo, passo, embalo, troca e recarga), em frações da altura da tela
tags: [roblox, referencia, base-invaders]
---
# Combate - Análise dos Vídeos de Referência

Medido por mim em 2026-12-13 com FFmpeg e OpenCV (scripts em [[14 - Projetos/Base Invaders/Sistemas/Combate/Ferramentas/_Índice das Ferramentas de Vídeo|Ferramentas de Vídeo]]; procedimento em [[14 - Projetos/Base Invaders/Sistemas/Combate/Combate - Como Fazer (Procedimento)]]). Sistema que usa estes números: [[14 - Projetos/Base Invaders/Sistemas/Combate/Sistema - Combate em Primeira Pessoa]].

## Os vídeos (o usuário mandou, 2026-12-13)
Em `C:\Medal\Clips\Roblox\` (o 05 e o 10 estão em `C:\Medal\Edits\`). Os de 01 a 14 têm 1144x720; os de 15 a 17 têm 1352x850. Taxa de quadros variável (36 a 42 quadros/s reais, com quadros repetidos).
| Nº | Arquivo | O que mostra |
|---|---|---|
| 01 | `01_camera_rifle` | rifle sem mirar, girando a câmera |
| 02 | `02_camera_rifle_mirando` | rifle, alternando mirar e não mirar |
| 03 | `03_camera_andando` | andando com o rifle num corredor |
| 04 | `04_dando_tiros_rifle` | tiros únicos do rifle sem mirar |
| 05 | `05_dando_tiros_rifle_rajada` | rajadas do rifle sem mirar |
| 06 | `06_dando_tiros_rifle_mirando` | tiros do rifle mirando |
| 07 | `07_camera_pistola` | pistola sem mirar, girando |
| 08 | `08_camera_pistola_mirando` | pistola, alternando mirar |
| 09 | `09_camera_atirando_pistola` | tiros únicos da pistola sem mirar |
| 10 | `10_camera_pistola_rajando` | cliques rápidos da pistola (**a recarga no fim NÃO vale**, o usuário disse) |
| 11 | `11_camera_pistola_mirando_atirando` | tiros da pistola mirando |
| 12 | `12_camera_andando_pistola` | andando com a pistola |
| 13 | `13_animacao_caminhar_camera` | olhando para baixo andando (pernas e pés aparecem) |
| 14 | `14_animacao_troca_de_arma` | troca entre rifle e pistola |
| 15 | `15_movimentacao_e_momentum` | andar e parar em todas as direções (embalo) |
| 16 | `16_recarga_pistola` | recarga da pistola |
| 17 | `17_recarregamento_rifle` | recarga do rifle |

**O que o usuário disse para NÃO copiar:** o capacete que aparece no canto esquerdo de todos os vídeos e a recarga do fim do vídeo 10.

## Unidade usada
Posições na tela em **fração da altura da tela** (H): 0,10 H = 10% da altura. Assim o número vale em qualquer resolução. O jogo converte para ângulo com o campo de visão atual. (Nos vídeos de 720 de altura: 72 px = 0,10 H.)

## A bolinha roxa (o ponto onde o tiro acerta)
- É o **ponto de impacto real do cano da arma** (raio saindo do cano). Prova: perto de uma superfície próxima (chão, mesa) ela desce, porque o cano fica **abaixo** do olho (paralaxe). Olhando uma parede distante, fica de 0,01 a 0,03 H abaixo do centro.
- O cano da arma **sempre aponta para a bolinha**.

## Mira sem apontar (quadril): "mira livre"
- Ao girar a câmera, a bolinha vai **para o mesmo lado do giro** (à frente), cerca de 1 px de bolinha para cada 1 px de giro, até uma **margem**, e **fica parada na margem** enquanto o giro continua. Ao parar de girar, ela **continua na margem** (não volta ao centro).
- Ao inverter o giro, a bolinha atravessa a tela até a outra margem (cerca de 0,5 s num giro normal), com a câmera ainda girando.
- Margens medidas (horizontal): **rifle +0,150 H (direita) e -0,160 H (esquerda)**; **pistola +0,129 H e -0,192 H** (a pistola vai mais para a esquerda).
- Vertical: quase toda a variação é paralaxe; a parte que segue o giro é pequena (cerca de 0,03 H).

## Mirar (ADS)
- Mirar **não é olhar pela mira**: a arma sobe e aponta para o centro da tela, vinda de baixo. Sem zoom visível.
- A bolinha vai ao centro **suavemente** em cerca de **0,3 s** (ida e volta parecidas).
- Mirando, a bolinha fica perto do centro mesmo girando: rifle em (-0,004 H, +0,028 H), pistola em (-0,028 H, +0,038 H) (a parte de baixo é paralaxe).
- Ao soltar a mira, a bolinha recomeça do centro e vai para a margem do lado do giro.

## Tiro e recuo (medido tiro a tiro, contra o quadro de antes do tiro)
| Caso | Bolinha no pico | Tempo do pico | Volta | Sobra no fim |
|---|---|---|---|---|
| Pistola sem mirar | **0,11 H para cima** e 0,03 H para o lado (direita), depois 0,02 H para a esquerda | 0,03 a 0,05 s | perto de 0 em 0,18 a 0,20 s; passa um pouco para baixo (0,02 H) em 0,22 s | quase 0 (até 0,014 H para o lado) em 0,35 s |
| Pistola mirando | 0,11 a 0,12 H para cima e 0,04 a 0,07 H para a **esquerda** | 0,03 a 0,05 s (segura até 0,12 s) | 0 em 0,20 a 0,22 s, passa 0,007 H | 0 |
| Rifle sem mirar | 0,02 a 0,05 H para **qualquer lado** (sorteado) | 0,02 a 0,05 s | cerca de 0,2 s | **fica deslocada** até 0,03 H para o lado (vira parte da mira livre) |
| Rifle mirando | 0,02 a 0,06 H **para cima** e até 0,04 H para o lado | 0,02 a 0,2 s | 0,2 a 0,3 s | 0 (volta ao centro) |
| Rifle em rajada sem mirar | a bolinha passeia: até 0,16 H para o lado e 0,07 H para cima durante a rajada | – | – | fica onde parou (lado); a parte de cima volta |
- **Câmera:** só um tremor rápido a cada tiro, que volta ao lugar (conferido olhando quadros do começo e do fim do vídeo 09: a vista não sobe tiro após tiro). A medida acumulada que parecia subir era erro da fumaça no meio da tela.
- **Cadência medida:** rifle de 8 a 10 tiros/s (rajada segurando); pistola de 4 a 6 tiros/s (cliques rápidos).

## Efeitos do tiro (vistos quadro a quadro)
- **Clarão** no cano por 1 ou 2 quadros (0,03 a 0,05 s).
- **Fumaça:** um bolo de fumaça grande na boca do cano a cada tiro, que se espalha e some em cerca de 1 s; depois um **fio fino de fumaça subindo** do cano por mais de 1 s.
- **Pistola:** o ferrolho (slide) vai para trás e volta; a cápsula sai voando para a direita e para cima; a arma sobe, as mãos vão junto e voltam.
- **Rifle:** a arma dá um tranco e volta; fumaça igual.

## Passo e balanço ao andar (vídeos 03 e 12)
- Um ciclo completo (passo esquerdo + direito) a cada **1,06 s** (0,94 por segundo) nos três eixos.
- **Inclinação lateral da câmera (roll): ±2,6°** com rifle, ±1,8° com pistola. Sobe devagar e cai mais rápido.
- Sobe e desce: cerca de ±0,010 H (rifle) e ±0,018 H (pistola), no mesmo ritmo do roll.
- Lado a lado: cerca de ±0,015 H.
- Olhando para baixo andando (vídeo 13) aparecem as pernas e um pé (tênis com 3 listras brancas no vídeo; no jogo será a perna do avatar).

## Embalo (vídeo 15)
- Do parado até a velocidade cheia: cerca de **0,35 s**. Da velocidade cheia até parar: cerca de **0,35 s**. Igual em todas as direções (frente, trás e lados).

## Troca de arma (vídeo 14)
- Rifle para pistola: a arma de antes **desce e sai** em cerca de 0,25 s; 0,15 s sem arma; a nova **sobe de baixo** em cerca de 0,4 s, passa um pouco do lugar e assenta. Total perto de 0,8 s.
- Pela descrição do usuário: a pistola sobe de baixo e fica pronta; o rifle aparece e o jogador **puxa a alavanca de manejo** (charging handle).

## Recargas (vídeos 16 e 17)
- **Pistola (cerca de 2,0 s):** a pistola gira para a direita (deitada, cerca de 60°) e vai para o meio; o pente vazio cai (0,4 s); a mão esquerda traz o pente novo por baixo e encaixa (0,4 s); a arma desce, volta de pé e assenta (cerca de 1 s).
- **Rifle (cerca de 1,9 s):** a arma inclina cerca de 20°, a mão esquerda desce ao pente, o pente sai e cai, o novo entra, a arma endireita e a mão volta ao guarda-mão.

## O que não deu para medir
- **Campo de visão (FOV):** a medição automática falhou (o vídeo tem granulado fixo e borrão de movimento). Parece bem aberto; escolhido a olho no Studio.
- A velocidade de andar do jogo de referência.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
