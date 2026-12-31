---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-31
atualizado: 2026-12-31
resumo: Padrão obrigatório de modelo de arma: o nível de detalhe das duas FAMAS (lisa, redonda, polida) e a técnica passo a passo com peças do Roblox
tags: [roblox, sistema, base-invaders]
---
# Combate - Modelar Arma Detalhada (Guia)

## Regra do usuário (D-343, 2026-12-31)
**Toda arma que ele pedir nasce no nível de detalhe das duas FAMAS.** Palavras dele: "é quase difícil perceber que ela foi feita somente usando parts quadradas", "muito polido e bem lisinho, bem redondo". Não perguntar o nível: é sempre este. O roteiro com ele (pedestal, ajuste, sons, LOADOUT) está em [[Combate - Como Fazer (Procedimento)]].

**Exemplo pronto para copiar:** `ServerStorage/CombatTools/FamasModels` (360 linhas; `build(1 ou 2, nome)`, só em Edit). Copiar os ajudantes (`cut`, `pair`, `box`, `round`, `tube`, `line`) e trocar os contornos.

## Por que ficou liso
1. **Contorno tirado da foto, não do olho.** Cada peça é uma lista de pontos em **pixels da foto de lado**. Um número converte pixel em milímetro (`PX`; na FAMAS, 0,529): medida real da arma dividida pelos pixels dela na foto.
2. **União em vez de blocos empilhados.** O contorno vira triângulos (corte de orelhas), cada triângulo vira duas cunhas (`WedgePart`) e tudo vira **uma** `UnionOperation`. A lateral fica uma face só, sem degrau nem emenda.
3. **Construir 25 vezes maior e encolher depois** (`BIG = 0,1` stud por mm; no jogo 0,004). A união perde precisão em peça pequena: feita grande, sai limpa.
4. **Chanfro:** `edge = { recuo, largura a mais }` repete o contorno encolhido e um pouco mais largo. A borda fica em dois níveis, a luz pega diferente em cada um e parece arredondada.
5. **Curva com muitos pontos:** arco com 6 a 10 pontos no contorno, nunca um canto só.
6. **Redondo de verdade é cilindro:** cano, quebra-chama, parafusos e pinos. Vários cilindros de diâmetros diferentes em sequência (anéis) dão o detalhe do cano.
7. **Frisos finos** (`line`): ranhuras escuras dos dois lados marcam as junções das peças.
8. **Dois ou três tons por material:** corpo, parte de baixo e tampa com 8 a 12 pontos de diferença; metal claro no cano, no pente e no guarda-mato. `Metal` para metal, `SmoothPlastic` para plástico.
9. **Peças de verdade separadas:** alça de transporte, guarda-mato, soleira, pente com nervuras, gancho do ferrolho, botões. A FAMAS 2 tem 117 peças: 28 uniões e 89 blocos ou cilindros.

## Passo a passo
1. Abrir as fotos que ele mandou; a de lado manda no contorno, as outras dizem a largura de cada peça.
2. Achar o eixo do cano na foto e o comprimento real da arma; calcular `PX`.
3. Anotar os contornos de trás para a frente: corpo, tampa, alça, cabo, guarda-mato, pente, cano.
4. Montar com `cut`/`pair` (largura em mm, posição lateral, `edge`), depois `tube`/`round`, `line` e `box`.
5. Peças que se mexem em Models próprios: `Slide` (ferrolho) e `Mag` (pente).
6. Fotografar no mesmo ângulo da foto dele e comparar lado a lado; depois de cima, por trás e de perto.
7. Rodar o teste de encosto de peças (z-fighting): meta 0.

## Para funcionar no jogo (custou erros na D-343)
- **Peça principal reta:** a união nasce com o eixo girado. A `PrimaryPart` tem de ser um bloco alinhado (na FAMAS, `Port`), e é ela que guarda os pontos `Muzzle`, `RightGrip`, `LeftGrip`, `MagWell`, `Eject`. No pente, um bloco invisível `Root`.
- **Caixa da arma:** `GetBoundingBox` aumenta com união (deu 1,71 de altura; o certo é 1,08). O modelo leva os atributos `BoxCentre` e `BoxSize` (studs, escala 1) e o `LoadoutClient` do lobby usa os dois quando existem.
- **Ajuste do usuário manda:** depois que ele mexer no modelo do Workspace, nunca reconstruir.
- Peças sem colisão, toque, raio nem sombra, `Massless`.
- `UsePartColor = true` na união, senão a cor não muda.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas - Planejado]]
