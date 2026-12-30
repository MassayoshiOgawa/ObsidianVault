---
tipo: técnica
status: ativo
verificacao: n/a
criado: 2026-12-22
atualizado: 2026-12-25
resumo: Como medir desempenho de verdade no Studio e as lições da D-246 e da D-249: Plays novos, memória do Windows, placa de vídeo, ordem de desenho, peças escondidas, travadinhas e scripts por quadro.
tags: [roblox, tecnica]
---
# Medir FPS no Studio (Método e Lições)

Aprendido no Base Invaders (D-246, 2026-12-22, e D-249, 2026-12-23). Vale para qualquer jogo. Funções prontas: [[Kit de Medição de FPS (Luau)]].

## Método
1. **Comparar milissegundos do processador principal, não fps.** Com o quadro travado em 16,7 ms (60 Hz), o fps esconde a folga que sobra ou falta.
2. Usar o MicroProfiler por código no Play (`require("@rbx/LibMP")`, só dentro do `execute_luau`) e o `SceneAnalysisService` (triângulos e desenhos por categoria).
3. Mesma posição, mesma câmera, várias amostras, alternando com e sem a mudança. Descartar a primeira medida: o próprio leitor pesa nela.
4. Medir as situações reais: parado, girando a câmera, na partida, atirando, na frente do que o jogador reclamou.
5. Tirar um grupo de peças inteiro da cena (só no Play) mostra quanto ele custa. Confirmar que saiu o grupo todo, não uma peça de mesmo nome.
6. Descontar o que é só do Studio (`Loader`, React, `Prepare2dWindow`): não existe no jogo publicado.
7. **Olhar a memória do Windows antes de medir** (`Get-Process dwm` no PowerShell). Em 2026-12-23 o `dwm` (gerenciador de janelas) tinha vazado 10 GB em 11 dias sem reiniciar: o Studio caiu (`OutOfMemoryGraphics`) e as medidas daquela tarde não bateram com as de depois (causa não provada). Acima de 1 GB: reiniciar o PC. Se voltar sempre, atualizar o driver de vídeo da Intel.
8. **Placa de vídeo:** `Stats.RenderGPUFrameTime`, com a qualidade forçada em 10, 16 ou 21 (`settings().Rendering.QualityLevel`, só no Studio). Na qualidade 1 tudo fica em 60 fps e a placa baixa o relógio: o tempo dela não serve para comparar. Voltar para o nível 1 no fim.
9. **A prova que vale é em Plays novos,** antes e agora em ordem equilibrada (A B B A B A A B), sempre com as mesmas câmeras e dentro da partida. Trocar peças no meio do Play muda a ordem de desenho e engana, e o notebook quente fica mais lento.
10. **Achar o culpado por eliminação:** tirar uma coisa de cada vez da cena e ver o tempo da placa. O MicroProfiler não mostra tempos da placa neste PC.
11. **Travadinhas:** anotar os quadros acima de 24 ms em volta de cada acontecimento (começo, tiro, porta, diamante, morte, fim). A média de fps não mostra.
12. **Aparência:** comparar fotos em pares, ponto a ponto. Tirar antes duas fotos do mesmo estado: a diferença entre elas é o ruído. Folhas e flores sorteiam cor no começo do servidor e o motor sorteia o desenho do material de cada peça: só vale comparar no mesmo Play.

## Lições
- **Muitas peças escondidas custam caro duas vezes.** No processador, o motor testa peça por peça a cada quadro (`queryOcclusion`, `UpdatePrepare`). Na placa de vídeo, boa parte do que está atrás de uma parede ou embaixo do chão ainda é pintada (corrigido na D-249; ver "Placa de vídeo"). Terreno de blocos: fundir o que fica embaixo.
- **`LocalTransparencyModifier = 1` não economiza.** A peça invisível continua na fila das transparentes e o quadro fica mais lento.
- **O Roblox já descarta** o que está fora da tela. Não refazer isso em script.
- **`UIStroke` em muitas `SurfaceGui` multiplica os desenhos** (um por borda). Um `Frame` maior atrás tem a mesma aparência e é desenhado junto.
- **Fundir com `UnionAsync`:** pedaços pequenos (40 studs) para o descarte e o streaming continuarem funcionando; `UsePartColor = false`; `RenderFidelity` Precise; colisão `PreciseConvexDecomposition`. Conferir com raios contra o original.
- **Scripts por quadro:** contar as chamadas ao motor. Guardar listas em vez de `GetDescendants` a cada quadro e descartar com uma conta barata antes da conta cara.
- **Medir a própria otimização:** a técnica mais popular pode dar prejuízo.
- **Antes e depois só com a mesma câmera, no mesmo Play e alternando duas vezes:** com o Chrome aberto e o processador lento, a mesma vista variou de 16,8 a 21,8 ms sozinha.
- **Travada que também acontece no editor sem Play não é do jogo.** Testar isso antes de caçar no código.
- **Criar centenas de objetos num quadro só trava:** clonar um molde e espalhar por vários quadros.

## Placa de vídeo (D-249)

- **Ordem de desenho das peças opacas**, medida com paredes de teste (`P.order` do kit): 1º plástico liso e plástico; 2º grama, ardósia, terra, madeira lisa, gelo e concreto; 3º tábuas, metal, mármore e tijolo; 4º tecido e neon. Dentro de um grupo não há ordem de perto para longe, ela segue a ordem em que as peças entraram no Workspace (corrigido na D-271), por isso muda de um Play para outro.
- **Consequência:** uma parede de tábuas na frente não poupa o que está atrás. **Cura:** um bloco barato de plástico liso escondido dentro da parede (0,3 stud para dentro) ou dentro do chão. Ele entra primeiro e a placa recusa o resto.
- **Sombra do sol** só existe da qualidade 9 ou 10 para cima. O que está **embaixo** da superfície do chão projetar sombra custa caro e não aparece. A superfície deve continuar: o motor usa o chão como fundo para suavizar a beirada das sombras, e sem ele todas andam 1 pixel.
- **Cada malha diferente é um desenho.** Uniões iguais podem dividir a mesma malha com `SubstituteGeometry`. Fundir mais longe diminui os desenhos, mas aumenta os triângulos fora da tela.
- **Modelo que gira ou anda:** um corpo só, soldado, com uma peça ancorada. Sem isso, cada peça vai sozinha pela rede.
- **Apagar milhares de objetos num quadro trava,** igual a criar: esconder na hora e apagar aos poucos.
- **As peças somem de longe conforme a qualidade:** perto de 600 a 700 studs nas qualidades 1 e 2, 900 a 1.400 na 10. Uma placa escondida some depois da peça que a cobre e pode aparecer.

## Lições da D-271 (2026-12-25)

- **Saber em que qualidade o usuário joga antes de caçar fps** (`UserGameSettings.SavedQualityLevel` e `FramerateCap`). Quem já está no limite de 60 não ganha fps: ganha folga no processador.
- **A placa perde velocidade com o calor dentro do mesmo Play:** a mesma vista foi de 7,9 para 14,4 ms em 30 segundos. Uma vista sozinha comparada de um Play para outro é ruído. Para decidir, ligar e desligar no **mesmo** Play (`P.alterna`); os Plays novos servem para o conjunto das vistas.
- **Diferença de placa abaixo de ~3 ms num Play só não prova nada:** mudanças que não fazem nada "ganharam" até 2,1 ± 3,0 ms.
- **Usar a mediana dos Plays, não a média:** um Play com o PC ocupado estraga a média. Uma travada de 200 ms numa janela de 2,6 s tira 4 fps daquela linha.
- **Câmera parada esconde o custo das sombras:** o motor reaproveita o mapa de sombra. Balançar a câmera (`P.treme`).
- **Corrigir o tempo do processador pela velocidade dele:** um laço de referência no mesmo quadro (`P.norma`). O notebook varia até 2 vezes.
- **Contar é melhor que cronometrar:** `Stats.SceneDrawcallCount` e `SceneTriangleCount` são exatos (atrasam 2 quadros). `Transparency = 1` não tira os triângulos de uma união; `Parent = nil` tira.
- **Ordem de desenho dentro de um material = ordem de entrada no Workspace.** Trocar peças no meio do Play muda essa ordem: alternar cópias (clones), não a peça original.
- **Teste de "sumiu da tela":** olhar em `RunService.PreRender`. As remoções que vêm do servidor chegam depois do `BindToRenderStep` e antes do desenho. Só bloco opaco conta como parede.
- **Tirar o chão da cena derruba o personagem:** prender antes (`P.prende`). Cópia de peça com `Archivable = false` vem vazia.
- **Medir o limite antes de criar mais um sistema** (`P.limite`): quanto se ganharia se só o que aparece estivesse na cena. Se for pouco ou espalhado, parar.
- **Não consultar o Windows durante a medida** (WMI, dispositivos, contadores da placa): causa travadas. Minimizar o outro Studio.
- **O log do Studio corta linhas em 1.028 letras.** Fica em `%LOCALAPPDATA%\Roblox\logs`.

Relacionados: [[10 - Performance/_Índice]]
