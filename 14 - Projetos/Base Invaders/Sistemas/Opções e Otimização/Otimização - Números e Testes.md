---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-23
atualizado: 2026-12-25
resumo: Medidas de fps, testes e o que não ajudou em cada rodada de otimização do Base Invaders (D-246 e D-249)
tags: [roblox, sistema, base-invaders]
---
# Otimização - Números e Testes

Parte de [[14 - Projetos/Base Invaders/Sistemas/Opções e Otimização/Sistema - Otimização Automática]] (separada em 2026-12-23 para a nota principal não passar de 16 KB).

## Números (PC do usuário: i5-8265U, Intel UHD 620, 1920x1080, Play no Studio, qualidade gráfica 1)
Partida com 131 itens e 194 pegadas, **mesma câmera e mesmo Play**, trocando mapa e pegadas antigos pelos novos. Milissegundos: mediana do quadro / processador principal. O quadro nunca fica abaixo de 16,7 (limite de 60 fps).
| Vista na partida | Antes | Depois | fps |
|---|---|---|---|
| Em frente à torreta, olhando para ela | 39,8 / 36,8 | 17,2 / 15,2 | 25 para 58 |
| Dentro da base | 24,8 / 20,7 | 16,7 / 13,7 | 40 para 60 |
| Do spawn, olhando a base | 26,7 / 23,3 | 17,7 / 15,3 | 37 para 56 |

- **Só o mapa** (alternado duas vezes): torreta 25,9 e 28,0 para 21,0 e 17,4; spawn 24,8 e 24,2 para 19,1 e 16,5; dentro da base 22,0 e 21,7 para 19,7 e 19,4. Teste de oclusão nos auxiliares: de 17 a 23 ms para 1,5 a 3,5.
- **Otimizador antigo** (ligado contra desligado, já com o mapa novo): processador principal 11,4 contra 8,8 no spawn, 11,2 contra 8,2 na torreta. Este custo não está na tabela.
- **Começo da partida:** o quadro em que as pegadas nasciam travava 199 ms; agora 48 ms (8 pegadas por quadro, prontas em meio segundo).
- **Qualidade gráfica 17, no editor parado:** o processador principal ficou igual com o mapa antigo e o novo (10,5 ms); só os auxiliares caíram (7,0 para 4,7). O ganho grande foi medido no Play com qualidade 1.
- **Travadas de ~200 ms, de tempos em tempos:** aparecem também no editor sem Play e sem o mapa em cena, então não vêm do jogo nem desta mudança (Studio ou computador; causa não achada). Conferir no jogo publicado.

**Não medido na D-246:** celular, qualidade gráfica alta dentro da partida (medida na D-249, abaixo), dois jogadores, memória e tempo de entrada.

## Testado (Play, 2026-12-22)
- **Mira:** 20.000 posições sorteadas, conta nova contra a antiga: 1.944 com alvo no círculo, 0 erradas. Tiro automático matou o boneco normalmente (18 por tiro). A arma do corpo continua escondida para o dono (47 peças, 0 visíveis).
- **Mapa:** 20.000 raios no mapa antigo e no fundido, 0 diferenças de acerto ou material; andar perto da borda e ver a ilha por baixo, normais.
- **Construção:** bloco colocado com o mouse na base; fora da base continua recusado. **Mina:** explode ao pisar e tira 12,5 do defensor, como manda a regra.
- **Pegadas:** aparência igual lado a lado; defensor vê as 194, atacante só as que estão a até 20 studs (0 erradas).
- **FarEffects:** luz de teste no cenário desliga longe, volta perto e volta na hora ao desligar a opção; efeito de luta longe continua ligado. Console sem erros.

No código antigo o comentário diz D-207 (o pacote do dia); a decisão é a D-210.

## Fusão das peças escondidas (D-246, 2026-12-22)

A pedra e a terra da ilha principal ficam embaixo da grama e quase nunca aparecem, mas eram ~9 mil peças que o motor testava uma a uma a cada quadro: a maior causa das quedas de fps ([[Sistema - Otimização Automática]]).
- **O que mudou:** 9.084 peças viraram 308 uniões (154 de pedra, 154 de terra), em quadrados de 40 studs; 9 peças ficaram sozinhas. A **grama (634 peças) e as ilhas menores (1.172) não mudaram**. `MapIsland` foi de 10.914 para 2.138 objetos.
- **Igual para o jogador:** 20.000 raios no mapa antigo e no novo, 0 diferenças de acerto ou de material; vista por baixo idêntica.
- **Ferramenta:** `ServerStorage/MapTools/IslandMerger`, `merge(pasta, { Into, Keep })`. O `IslandGenerator` já chama ela no fim do `generate`; `opts.Merge = false` gera as peças soltas.
- **Mapa original completo:** `ServerStorage/MapIsland_PartsBackup` (10.914 objetos). **Não apagar.** Para mexer na pedra ou na terra à mão, partir dele e fundir de novo.
- **Lobby: não precisa** (medido na D-271): o fundo da tela é opaco, não há personagem e o mapa não chega ao jogador; 60 fps em todas as qualidades. Ver [[Otimização - Rodada D-271 (2026-12-25)]].
- **Hoje são 43 uniões**, não 308: ver a D-249 em [[Sistema - Mapa Ilha Flutuante]].

## Rodada D-249 (2026-12-23): números

**Prova final:** oito Plays novos, quatro com o jogo de antes da D-249 e quatro com o de agora, em ordem equilibrada (A B B A B A A B), partida com 131 itens e 194 pegadas, mesmo PC. Cada número é a média de quatro Plays; o erro é de 2 a 4 fps na qualidade 21. O limite é 60 fps.

| Vista na partida | Qualidade máxima (21), fps | Placa de vídeo (ms) | Qualidade média (10), fps | Placa de vídeo (ms) |
|---|---|---|---|---|
| Dentro da base | 31 para **46** | 27,1 para 17,2 | 46 para **60** | 16,8 para 10,6 |
| Do spawn, olhando a base | 33 para **43** | 26,1 para 18,6 | 57 para **59** | 13,2 para 10,4 |
| Em frente à torreta | 33 para **52** | 26,5 para 15,4 | 51 para **60** | 14,6 para 7,5 |
| Mapa, do alto | 31 para **36** | 27,2 para 22,5 | 54 para **59** | 15,4 para 11,9 |
| Campo aberto | 37 para **43** | 22,4 para 18,6 | 60 para 60 | 9,5 para 8,2 |
| **Média** | **33,0 para 43,8 (+33%)** | 25,8 para 18,5 (-28%) | **53,6 para 59,4** | 13,9 para 9,7 (-30%) |

- **O que entrou no "antes":** plantas, uniões da ilha, pegadas, mira, mola e pose antigas, sem placas no chão e com a opção desligada. O script da torreta era o novo nos dois lados: o ganho dele não está na tabela.
- **Medidas abaixo de 55 fps na qualidade 10:** 26 de 55 antes, 2 de 40 agora.
- **Placas do chão** (tirando só elas do jogo de agora, qualidade 21): 46, 43, 52, 36 e 43 fps viram 42, 35, 48, 33 e 38. Varia de um Play para outro, porque a ordem de desenho muda: num deles o spawn foi de 34 para 50, noutro não fez diferença. Funcionam como um seguro.
- **Qualidade 1:** 60 fps antes e depois. Sobrou folga no processador principal: base 7,45 para 6,63 ms, spawn 8,23 para 6,61, mapa 8,67 para 7,31. Desenhos por quadro: base 536 para 193, spawn 761 para 230, torreta 308 para 121, mapa 809 para 290, campo aberto 611 para 445.
- **Rede e servidor** com 6 torretas girando: 226 para 65 KB/s; servidor de 1,4 a 2,0 para 0,6 a 0,8 ms por quadro.
- **Travadinhas:** pegar o diamante, de um quadro de 93 ms para 29; fim da partida, de 108 para 50 (45 são do renascimento do personagem); começo da partida, 32.
- **Quanto confiar, vista por vista (qualidade 21):** base (31±2 para 46±3) e torreta (33±4 para 52±3) ganharam muito mais que o erro, e o ganho delas apareceu em todas as medidas da rodada. No spawn (33±3 para 43±3) passa do erro. No mapa do alto (31±3 para 36±2) fica no limite. Em campo aberto (37±3 para 43±4) está **dentro do erro**: ali pode não haver ganho.
- **Sombra do chão, versão final:** a tabela foi medida com a primeira versão do `GroundShadows`, em que a grama também não projetava sombra. A final deixa a grama projetar. Medido em voltas curtas e sorteadas, isso custa zero dentro do erro: na base, +0,07 ± 0,31 ms (qualidade 21) e +0,1 ± 0,3 (10); em campo aberto, +0,3 ± 0,5 (21). O módulo poupa 1,6 ± 0,3 ms na base e 2,6 ± 0,5 em campo aberto na 21; na 10, 0,9 ± 0,3 na base e 0,7 ± 0,3 no mapa.
- **Medidas anuladas:** as da tarde de 2026-12-23, de 15h55 a 16h58, deram ganho de 9 a 24% na base e na torreta, mas de -18% a +4% no spawn, no mapa e em campo aberto. **Causa não provada:** o PC estava ficando sem memória (o Studio caiu logo depois), as peças eram trocadas no meio do Play e o notebook estava quente. Refeitas em Plays novos, são as da tabela.

## Rodada D-249 (2026-12-23): testes

Tudo em Plays meus, com o save protegido. **Aparência:** fotos em pares, com a otimização desligada e ligada (de dia, de noite, com lâmpada, qualidades 1 e 21) e pegadas antigas e novas: no máximo 0,23% dos pontos diferentes, quase todos do relógio.
- **Atacante:** bloco quebrável quebrou no 8º tiro com as 3 rachaduras e o miolo sumiu junto; mina explodiu com tiro e tirou 25 de vida; torreta caiu em 5 tiros e sumiu inteira; a torreta mata um atacante e atira certo; porta abriu e fechou 3 vezes. Nenhum desses momentos passou de 23 ms.
- **Pegadas:** andando 81 posições, 0 erradas (no máximo 35 das 194 visíveis). Diamante pego com a tecla E: o caminho trocou certo.
- **Opção AUTOMATIC OPTIMIZATION** desligada e ligada na partida: 0 miolos e 0 peças sem sombra, depois 87 e 686.
- **Fim da partida por tempo:** tudo voltou (686 peças com sombra, 0 miolos, construção liberada, 131 itens).
- **Morto:** câmera livre sem miolos e com a sombra do chão; assistindo a um colega, com miolos. **Câmeras de vigilância:** nunca veem um miolo (olho a 0,33 stud ou mais do bloco vizinho).
- **Versão final do `GroundShadows`** (a grama projeta sombra), numa partida nova: 634 gramas com sombra e 52 peças de terra e pedra sem; opção desligada, morte e fim da partida devolvem as 52. Fotos repetidas na qualidade 21, em campo aberto: 0,000% dos pontos diferentes do original. Com o chão inteiro sem sombra eram 0,39%, na beirada das sombras das árvores; por isso mudou.
- **Construção e teste da base:** mover e girar a torreta, desfazer e refazer, paredes, teste e CANCEL: tudo devolvido.
- **Ilha:** 24 mil raios contra as colunas originais, mesma fidelidade de antes. **Console:** 0 erros no servidor e no cliente.

**Não testado:** celular de verdade, vários jogadores reais e o jogo publicado.

Relacionados: [[Mapa de Código - Opções e Otimização]] · [[Sistema - Mapa Ilha Flutuante]] · [[Medir FPS no Studio (Método e Lições)]]
