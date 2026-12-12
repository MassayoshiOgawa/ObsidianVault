---
tipo: sistema-parte
status: ativo
verificacao: parcial
criado: 2026-12-11
atualizado: 2026-12-11
resumo: Construção: problemas encontrados e soluções, melhorias futuras e histórico de testes
tags: [roblox, sistema, construção, base-invaders]
---
# Construção · testes e problemas · Base Invaders

Parte da nota [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] (separada para não crescer demais). Registre aqui novos testes e problemas resolvidos.

## Problemas e soluções
| Problema | Causa | Solução |
|---|---|---|
| Botões de categoria e de item com tamanho 0 | `Size = (0, 1)` + `UIAspectRatioConstraint` não calcula a largura | `Size` com Scale nos dois eixos (0.3x1 e 0.25x1); a constraint só limita |
| Mina "deitada" na medida | O pivô do `Landmine` está girado 90° em Z | Medir em eixos do **mundo** e guardar `pivotOffset = CFrame(centro):ToObjectSpace(pivô)` |
| Porta medida com 2.54 de profundidade | Maçanetas saem de cada lado | `Footprint = 4x8x1` no `BuildConfig` |
| Clique no painel construía no mundo | O Input Action não sabe se o ponteiro está sobre a UI | `MouseEnter/MouseLeave` em `Panel` e `ToggleButton` -> `BuildState.setPointerOverUI` |

## Melhorias futuras
Remover bloco, formatos de bloco (I-017), gamepad, miniatura do item no botão, área de base e limite (P-008), salvar a base (Fase 5). Ideias: [[14 - Projetos/Base Invaders/Ideias/Ideias]] (I-002, I-008, I-019).

## Testes realizados
**Por mim, no Studio (PC):** botões de categoria e de item com tamanhos certos; troca de item e de categoria por clique real; clicar na UI **não** constrói; `BUILD: OFF` e tecla `B`; fantasma verde seguindo o mouse; **clique real** colocou bloco e mina (em cima de um bloco, grade 2); a porta virou para o jogador (giro de 90° quando o jogador está no lado +X); pelo RemoteEvent o servidor aceitou os 8 itens e **recusou**: duplicado (`Something is in the way`), flutuando (`Needs a surface...`), fora da grade, longe demais (`Too far away`), jogador no caminho, tipos inválidos, NaN e giro inválido; todas as peças colocadas ficam **ancoradas** (0 desancoradas); `BuildTapDetector` com 9 testes diretos (tap, arrasto, arrasto e volta, toque longo, pinça, cancelar). Console sem erros de script.
**Não testado:** celular em aparelho ou Device Emulator; vários jogadores ao mesmo tempo; z-fighting visual entre peças colocadas; o usuário ainda não validou.

**Ferramentas e base (2026-12-11), por mim no Play (PC, Studio):** mochila com Build, Delete e Stretch; equipar Build mostra o menu e guardar esconde; construir **na plataforma** funciona, **na grama** e **com metade para fora da borda** são recusados com `Build on a base platform`; esticar (Z+ até 7, X- até 30, Y reduzido a 3, Z até 32 chegando na borda da base), tamanho 33, comprimento 2.5 e eixo 4 recusados, crescer **por cima da borda** recusado, crescer **para dentro do vizinho** recusado (`Something is in the way`); item de **outro dono** não apaga nem estica (`That isn't yours`); item que não é bloco não estica; apagar o próprio funciona. **Com mouse de verdade** (entrada simulada): clicar no bloco mostrou o contorno e as 6 bolinhas, arrastar a bolinha mostrou a prévia verde de 4x4x7 e soltar fez o servidor aplicar 4x4x7; com Delete, o contorno vermelho marcou só o bloco e o clique apagou. Console sem erros. Corrigido no teste: um `Highlight` sem alvo marcava o mundo todo de vermelho.
**Não testado nesta rodada:** **celular** (toque, bolinhas sob o dedo, câmera parada durante o arrasto) em aparelho ou emulador; dois jogadores ao mesmo tempo; o usuário ainda não viu.

**Ajuste do menu (2026-12-11, segunda captura do usuário no celular): posição Y de 0,5 para 0,4 porque no meio ainda ficava baixo; não verificado visualmente em aparelho.**

**Rodada de 2026-12-11 (depois do teste do usuário no celular), por mim no Play com mouse simulado:** com o botão ainda apertado o bloco já estava com 13 studs, no cliente e no servidor, e **não existe mais peça de prévia**; arrastando muito além da borda da base o bloco parou em 60 studs (borda da base em x = -48) no cliente e no servidor; arrastar de volta encolheu para 7 com a face oposta parada em x = -108. Console sem erros.
**Não verificado:** o arrasto por **toque** (corrigido às cegas, ver acima) e o menu centralizado em aparelho ou emulador; parar no **primeiro obstáculo** (a mesma busca binária cobre, mas só testei a borda da base).
