---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-17
atualizado: 2026-12-25
resumo: Quem morre vê exatamente o que o companheiro vê (câmera, braços, arma, HUD, shake) com o mouse livre; ViewState do cliente do espectado, retransmitido pelo servidor (D-211).
tags: [roblox, sistema, base-invaders]
---
# Sistema - Espectador Espelhado

## Pedido do usuário (2026-12-17)
Mouse livre quando morto (não preso no centro). O espectador vê **exatamente** o que o espectado vê: posição e ângulo da câmera, braços com a arma e a skin, movimento dos braços, mira branca, bolinha, ponto vermelho, camera shake, locomoção.

## Como funciona
1. `MatchClient` (espectador morto): escolhe o companheiro vivo e chama `announceTarget(userId)`: grava o atributo local `SpecTarget` e avisa o servidor (remoto `Combat/Remotes/SpectateTarget`). Também troca o modo de câmera para Classic quando `MatchDead` (era LockFirstPerson, que prende o mouse).
2. `SpectateRelayServer` (servidor): valida (espectador morto, alvo vivo do mesmo Role) e guarda quem assiste quem. Põe o atributo `BeingSpectated` no espectado (só então ele manda dados). Retransmite `ViewState` (UnreliableRemoteEvent) só a quem assiste.
3. `CombatClient` do espectado: no fim de cada quadro, ~20 vezes por segundo, manda `{id, c (câmera limpa), f (câmera final, com balanço e tremida), fov, g (arma), s, ch, mg, mc, l, r (mãos), ph, rl, k (trava), ci (círculo), d (ponto), am, ms}` com as marcas do HUD em fração da tela.
4. `CombatClient` do espectador (trecho "spectator mirror"): guarda os últimos 8 pacotes, mostra a imagem de 0,1 s atrás (interpolando), câmera Scriptable na câmera final, `ViewModel.new(def, personagem do espectado)` desenha braços e arma, `Hud` mostra círculo, ponto, munição, recarga; `FirstPersonBody` do espectado; as peças do espectado ficam transparentes só para o espectador. Atributo `SpecMirror` = true enquanto roda.
5. Sem pacote há 0,7 s (espectado sem arma na mão): volta à visão simples (câmera no companheiro, `MatchClient`).

## Limites conhecidos
- Clarão do cano, fumaça e cápsula ejetada não são espelhados (o som e o tiro do espectado chegam pelo remoto `Shot` já existente).
- Conta só um espectado por vez; ao trocar o alvo o buffer recomeça.

## Testado (Play, 2026-12-17)
Com um jogador só: pacotes sintéticos enviados pelo servidor ao próprio cliente (câmera, arma, mãos, círculo, ponto, munição 12/15): a imagem apareceu certa (braços com a skin, pistola, círculo, ponto, munição), `SpecMirror` virou true e voltou a false. **Não testado:** com dois jogadores de verdade; o mouse livre do morto; a troca de alvo.

No código o comentário diz D-207 (o pacote do dia); a decisão é a D-211.

## Câmera presa depois da revanche (D-266, 2026-12-25)

Quem espectava um colega com arma na mão voltava na revanche com a câmera `Scriptable` parada. Ordem dentro do quadro: `MatchSpectate` (Camera+2) devolvia a câmera e `CombatMirrorStep` (Camera+3) a prendia de novo; o sinal de `SpecTarget` só chega depois.

- `mirrorStep` para se `MatchDead` não for verdadeiro ou `SpecTarget` for 0; `mirrorLive(false)` devolve o campo de visão; `stopMirror` devolve a câmera a quem está vivo; `activate` para o espelho antes de ligar a arma.
- `MatchClient`: `settling` confere a câmera até o personagem novo estar vivo (menos com `WatchingCameras`).
- **Testes (Studio, 3 jogadores):** convidado defensor e atacante morrem, espectam, revanche: câmera livre no corpo novo, sem âncora, andando com W. **Não testado:** jogo publicado e celular.

Relacionados: [[Mapa de Código - Combate]] (CombatClient, SpectateRelayServer), [[Mapa de Código - HUD e Partida]] (MatchClient)
