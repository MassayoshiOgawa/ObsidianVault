---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-30
atualizado: 2026-12-31
resumo: Como todas as telas e botões se animam nos dois lugares: módulo UiMotion, atributos Motion, busca do lobby com trapézio e estimativa (D-299 a D-301)
tags: [roblox, sistema, base-invaders]
---
# Sistema - Animações da Interface

## O que o usuário pediu (2026-12-30)
- Animação em tudo, nos dois lugares: apertar botão, tela que surge ou some, troca de aba, troca de modo no EDIT. Depois ele diz o que muda e o que fica; em seguida vêm os sons (passar o mouse e clicar).
- Lobby: contador do ATTACK sem fundo (lupa e número; a bolinha verde saiu na D-341), barra de baixo pulsando em amarelo com os segundos, trapézio de ponta cabeça no topo com uma luz girando num trapézio menor por dentro (D-300).
- Botão redondo do celular com visual só dele (D-301).

## Como funciona o `UiMotion`
O `UiMotionClient` liga o módulo uma vez. Dali em diante ele observa todas as `ScreenGui` e obedece a **atributos salvos nos elementos**. O mesmo módulo está nos dois lugares e **as cópias têm de ser iguais**.
- **Regra que evita briga com os scripts:** as telas usam só Scale; o módulo só escreve a parte **Offset** de `Position` e das margens. Nunca muda `Size` nem `BackgroundColor3`. No fim o Offset volta a zero.
- **Fechar:** o elemento some na hora (os scripts confiam no `Visible`) e quem desliza para fora é uma **cópia sem scripts** na `ScreenGui` `MotionCopies`, apagada em seguida.

| Atributo | Valor | Efeito |
|---|---|---|
| `Motion` | `Top`, `Bottom`, `Left`, `Right` | entra por esse lado e sai por ele |
| `Motion` | `Page` | página de aba: desliza para o lado; `MotionOrder` diz quem vem antes |
| `Motion` | `None` | fica parado, o fundo aparece aos poucos; só as peças de dentro se movem |
| `MotionOut` | `false` | some sem animar |
| `MotionHost` | `true` | quadro do tamanho da tela que guarda as janelas (o `Canvas` do lobby) |
| `MotionMove` | `Parent`, `Children` | quem se move no lugar do elemento |
| `MotionStage` | 1, 2, 3... | peça que entra depois da janela, uma por vez (tela de resultado) |
| `MotionText` | `Type`, `Hop` | texto novo digitado, ou um pulo quando muda |
| `NoPress` | `true` | botão sem efeito (fundos, trilhos, botões transparentes) |

Tempos em `UiMotion.Time`. Para scripts: `pop`, `hop`, `slide`, `page`, `count`, `typed`, `shift`, `run`.
**Tela nova:** ponha o atributo `Motion` na janela; os botões já se animam sozinhos.

## Busca no lobby (D-300)
- `SearchView` desenha tudo o que uma busca mostra: a barra `StatusBar` (cresce, escurece e pulsa; segunda linha `Timer`) e o trapézio `SearchBanner`. O `AttackClient` só chama `set` com o estado (procurando, base achada, partida achada) ou `nil`.
- Trapézio: laterais feitas com quadros girados e recortados; contorno, trilho e luz com `Path2D` (18 pedaços, do escuro ao branco), calculados do atributo `Slant`. **`Path2D.Transparency` não pode ser escrita por script**, por isso o rastro clareia pela cor.
- O servidor manda o mínimo e o máximo de defensores no evento `Searching`, então o grupo todo vê o número certo.
- **Estimativa:** `SearchWaits` guarda na MemoryStore as últimas 21 esperas que acabaram em partida e publica a **do meio** em `ReplicatedStorage.SearchEstimate`. Sem nenhuma, a tela mostra `--:--`. No Studio nada é lido nem gravado fora do servidor.
- Celular: o trapézio é maior (`PhoneBannerWidth`), o nome do jogo sai enquanto há busca ou aviso, e os painéis ficam um pouco mais baixos.

## Botão redondo (D-301)
`Retro.round(botão, true)` troca as quinas por curvas e usa uma luz própria; o `HudLayout` chama quando a forma é círculo e desfaz quando volta ao retângulo.

## Consertos no caminho
- O cronômetro do teste da base e a faixa da fila ficavam em cima do aviso do topo; agora descem para baixo dele enquanto ele está na tela.

## Testado (2026-12-30, Play em memória, sem erros no console)
- **Só no PC (1920 x 1080):** troca de abas, painéis BUILD e EDIT e seus modos, troca de ferramenta, janela da partida, teste da base, Saves com editor, confirmação de sair, resultado peça por peça, contagem das moedas; no lobby, busca de verdade com cancelar.
- **Só no celular simulado (Galaxy A16):** botões redondos no jogo e no editor, cronômetro descendo para baixo do aviso, convite e mensagem durante a busca.
- **Nos dois:** abrir o menu, lobby parado, busca com o trapézio, contador do ATTACK.

## Não testado
Celular de verdade; busca que termina em viagem no jogo publicado (é quando a primeira espera é gravada); os passos do tutorial com as janelas deslizando; jogador novo entrando na lista ONLINE; abrir as variantes de um bloco deslizando; telas do combate numa partida real (espectador, FORFEIT).

## Não animado de propósito
Mira, marca de acerto e contagem de munição (precisam ser instantâneas).

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas - Planejado]]
