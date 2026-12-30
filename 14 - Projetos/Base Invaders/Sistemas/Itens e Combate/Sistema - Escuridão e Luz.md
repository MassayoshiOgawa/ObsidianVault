---
tipo: sistema
status: implementado
verificacao: parcial (testado por mim no Play, PC; visual da noite e da luz, celular e o usuário ainda não)
criado: 2026-12-11
atualizado: 2026-12-23
resumo: Lâmpada Lamp 2x1x2 destrutível por tiro da torreta e mina (D-062); botão Dia/Noite removido (D-065), volta nas configurações da base
tags: [roblox, sistema, luz, noite, lâmpada, base-invaders]
---
# Sistema · Escuridão e luz · Base Invaders

Passo da Fase 2 do [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]]. Decisão: D-062. Ideias: I-012 (lâmpada destrutível) e I-013 (visão noturna, **fica para depois**).

## O que o usuário pediu (2026-12-11)
- No **modo de edição da base**, o dono escolhe se é **dia ou noite**; vale quando ele for atacado. Um **botão simples Dia / Noite** na interface da construção.
- **Lâmpada:** bloco **2x2 com 1 de altura, grade 1x1**, colocado **onde quiser pela grade**, em **qualquer face de bloco** (regras normais de construção).
- A lâmpada **pode ser destruída** por **tiro da torreta** e por **explosão da mina**.
- O usuário **ajusta depois** a luz da lâmpada e **a escuridão da noite por teste**. Visão noturna só depois, com loja e itens.

## Como funciona
- **Botão Dia/Noite REMOVIDO (D-065, 2026-12-11):** `LightServer`, `DayNightClient` e o remoto `SetDayNight` foram apagados a pedido do usuário. O jogo fica **sempre de dia** por ora. A escolha do ataque voltará nas configurações da base (I-040) e o teste visual no painel de teste (I-041).
- `LightConfig` (`ReplicatedStorage/Build`): guarda o visual da **noite** (provisório: `ClockTime 0`, brilho 0,4, ambiente azul escuro, exposição -0,4) e os valores da lâmpada. **Nada lê** o visual da noite hoje; fica para reaproveitar.
- Item `Lamp` (`Templates/Lamp`, categoria Utilities, grade 1, `Oriented`): placa e aro escuros, lâmpada de Neon e um `PointLight`; caixa 2 x 1 x 2.
- **Destruição:** a mina destrói todo `Lamp` dentro do raio de 18 (`MineConfig.GlassItemIds` ganhou `Lamp`). A torreta **atravessa** a lâmpada (ela não bloqueia a visão nem o tiro) e **destrói** a que o tiro cruza; a vaga do limite volta.
- Uma lâmpada de mostruário está sobre a Vitrine de Modelos (`Workspace/LampShowcase`, x 170, z -160).

## Testes (por mim, Play)
Item colocado em (-125, 2,5, -14) com a grade 1 · remoto troca para a noite: `IsNight`, `ClockTime 0`, brilho 0,4 e texto do botão certos · explosão da mina perto da lâmpada: destruída · torreta atirando num atacante atrás de uma lâmpada: a lâmpada caiu no primeiro tiro e o atacante morreu · console sem erros.

## Regra futura do usuário (D-064)
No modo de construção é **sempre de dia**. O dia ou noite do **ataque** será escolhido nas **configurações globais da base antes de hostear** (I-040), e o teste visual da noite ficará num **painel de teste** (I-041). O botão Dia/Noite foi **removido** (D-065).

## Não dito (escolhas minhas, confirmar)
A lâmpada **some** ao ser atingida (sem versão quebrada); 1 tiro basta; sem som, sem faíscas ao quebrar; a escolha dia/noite é **global** por enquanto (um só jogo de teste; com várias bases vale para a invasão daquela base); **não** guarda a escolha ao sair; noite e luz sem teste visual do usuário; o botão fica fixo acima do painel (não testei no celular); a lâmpada não tem interruptor.

## Pendências
Ajustar a noite e a luz com o usuário; o que acontece com a escolha ao salvar a base (Fase 5); visão noturna (I-013); lâmpada quebrada visível; limite de lâmpadas por jogador (P-017); celular.

## Teste da base à noite (D-186, 2026-12-15)

Usuário disse: se o dono escolheu NOITE para o ataque, ao iniciar o Start Test a base fica de noite e, quando o teste acaba, volta a ficar de dia. Feito: BaseTestServer liga BaseTestNight (a partir do atributo MatchNight do dono) junto com BaseTestActive e desliga ao fim; o LocalScript TestNight faz a troca da iluminação com LightConfig.Night. Não aplicado ainda à partida de verdade (só ao teste). Testado no Play: noite e volta ao dia.

## Painel do criador da noite (D-236)

Usuário pediu: na aba Settings, um bloco visível só para o criador, com sliders de teste de quão escura fica a noite e quanta claridade/visão noturna tem, para ele achar as porcentagens; depois ele pede para tirar.
Como funciona: `StarterGui/MenuWindowGui/.../SettingsBody/Block5` (visível só se `player.UserId == game.CreatorId`) tem dois sliders: NIGHT DARKNESS (padrão 100%, 0% = visual do dia) e NIGHT VISION (padrão 0%). Os valores ficam nos atributos locais `CreatorNightDark` e `CreatorNightVision` do jogador; `LightConfig.nightLook(dia, escuridão, visão)` calcula o visual (mistura com `LightConfig.Night`; a visão levanta Ambient, Brightness e Exposure com um tom verde). `SettingsClient.setNight` e `TestNight` usam essa função; mexer no slider com a noite ligada atualiza na hora. É só tela local; nada vai ao servidor. Para tirar depois: apagar Block5, o trecho "CREATOR TESTS" do SettingsClient e voltar `nightLook` aos valores escolhidos em `LightConfig.Night`.
NÃO testado na tela (só a sintaxe e a conta); o usuário vai testar.

## Padrões e visão noturna de dia (D-248, 2026-12-23)

Vale no lugar dos padrões da D-236: **NIGHT DARKNESS 0%** e **NIGHT VISION 100%** (`LightConfig`). A visão noturna também vale de dia: `LightConfig.dayLook` levanta só o `Ambient` (sombras e lugares fechados). Todo visual sai de `LightConfig.rawDay()`, o dia do lugar lido antes de qualquer mudança. `SettingsClient` aplica o dia ao entrar; `TestNight` usa a mesma conta.
**Testado (Play, PC):** dia, prévia de noite, volta ao dia e teste noturno, sem somar duas vezes. O clareamento de dia num quarto fechado é discreto.
**Falta:** a partida real não aplica DAY/NIGHT.
