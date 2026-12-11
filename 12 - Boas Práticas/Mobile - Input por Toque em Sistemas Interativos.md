---
tipo: boa-prática
seção: boas-práticas
tags: [roblox, mobile, toque, input]
status: ativo
verificado-em: 2026-12-10
verificacao: verificado-pelo-usuário
criado: 2026-12-10
atualizado: 2026-12-10
---
# Mobile: input por toque em sistemas interativos

> Para manter mobile e PC isolados no mesmo sistema, siga também [[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]].

> **Regra:** todo sistema em que o jogador aponta para o mundo (construir, selecionar, mirar, interagir) precisa de um fluxo de toque próprio, feito junto com o fluxo de mouse. Nunca "depois".

## Por que o mouse não serve no celular
- No celular não existe "passar o mouse". O ponteiro só existe enquanto o dedo está na tela.
- O mesmo dedo **arrasta a câmera**. Se arrastar também age no sistema, o jogador coloca coisas sem querer ou perde a seleção.
- O dedo cobre o ponto que o jogador quer ver.
- Erro real que aconteceu: o fantasma de construção aparecia longe de onde o jogador tocava.

## Padrão: tocar escolhe, tocar de novo confirma
1. **Tap** (toque curto, sem mover): escolhe o alvo e mostra a prévia (fantasma).
2. **Tap no mesmo alvo ou na própria prévia**: confirma a ação.
3. **Arrastar** (câmera, mais de ~12 px) ou **2 dedos** (pinça/zoom): não faz nada e **não perde a prévia**.
4. **Tap em outro lugar**: move a prévia.
5. **Tap em lugar inválido**: cancela a prévia.
6. A prévia some sozinha se o alvo deixar de ser válido (ocupado, longe).

## Regras de implementação
- **Escolha o fluxo por `UserInputService.PreferredInput`** (`Touch` ou não), e não por `TouchEnabled`. Ao mudar, zere todo o estado pendente.
- **Separe a lógica de tap/arrasto em um módulo puro** (sem `UserInputService`). Dá para testar com chamadas diretas. Exemplo: `BuildTapDetector`.
  - Tap = dedo não se afastou mais que o limite, durou pouco (≈0,6 s) e foi o único dedo.
  - Se o dedo se afastou e voltou ao ponto inicial, continua sendo arrasto.
  - Um segundo dedo cancela todos os toques em andamento.
- **Ignore toques com `gameProcessed = true`**: caíram em botão, joystick ou botão de pulo.
- **Coordenadas:** `InputObject.Position` está no sistema de coordenadas com o inset da GUI. Use **`Camera:ScreenPointToRay`**. `ViewportPointToRay` é para coordenadas de viewport (ex.: `InputAction` do tipo `ViewportPosition`). Misturar os dois desloca o alvo, principalmente com topbar e notch.
- **Prévia sem `CanQuery`** não é atingida por raycast. Para saber se o toque "acertou a prévia", teste o raio contra a caixa da célula (`BuildGrid.rayCellDistance`) e confirme que nada está na frente.
- Não use hover, clique direito, teclado nem `MouseEnter` no fluxo de toque.
- Botões de UI continuam com `Activated`. Eles já funcionam com mouse, toque e gamepad.

## Checklist antes de dar um sistema por pronto
- [ ] Existe fluxo de toque, e ele foi pensado junto com o de mouse?
- [ ] Arrastar a câmera nunca dispara a ação?
- [ ] Pinça/zoom nunca dispara a ação?
- [ ] Tocar em botão da UI não dispara a ação no mundo?
- [ ] A prévia não "pula" ou some ao mexer a câmera?
- [ ] Coordenadas corretas (`ScreenPointToRay` para toque)?
- [ ] Testado no Device Simulator em celular (retrato e paisagem) e com o mouse (desktop)?

## O que foi e o que não foi verificado
- **Verificado no Studio:** a lógica de tap x arrasto x pinça x toque longo, o teste de raio contra a célula, e que o fluxo de mouse continua funcionando.
- **Confirmado pelo usuário (2026-12-10):** o fluxo completo funciona no mobile e não afeta o PC.

Exemplo completo: [[02 - Construção/Sistema de Construção em Grid]]
Relacionados: [[03 - Interface (UI)/Controle, Gamepad e Mobile]], [[11 - Teste e Publicação/Teste em Dispositivos]]