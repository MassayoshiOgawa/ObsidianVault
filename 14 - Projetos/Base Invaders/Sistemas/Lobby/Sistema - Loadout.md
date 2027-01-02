---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-31
atualizado: 2026-12-31
resumo: Escolha de rifle e pistola no lobby (maletas vistas de cima, arrastar para equipar) e como a escolha chega à partida
tags: [roblox, sistema, base-invaders]
---
# Sistema - Loadout

## O que o usuário pediu (D-318, 2026-12-31)
Ver [[14 - Projetos/Base Invaders/03 - Decisões|D-318]]: maleta verde militar vista de cima (80 graus), cortinas pretas, arrastar a arma até a maleta com contorno amarelo, botão PISTOL em cima e RIFLE embaixo, só armas que existem, com nome e números, e a troca de último segundo vale na partida.

## Onde está
- **Lobby, tela:** `StarterGui/LoadoutGui` (elementos salvos: Back, ToPistol, ToRifle, Weapons, Ghost), cortinas `CurtainTop` e `CurtainBottom` em `LobbyBackground`, script `LobbyGui/LoadoutClient`.
- **Lobby, 3D:** `ReplicatedStorage/LoadoutScene` (mesa e duas maletas) e `WeaponModels` (cópias das armas). São clonados só com a tela aberta, longe do mapa (y = 4000).
- **Lobby, servidor:** `LoadoutService` e `LoadoutServer`; remoto `LoadoutRemotes/Equip`.
- **Partida:** `PlayerLoadout`; o `CombatServer` troca o pedido de slot pela arma escolhida.
- **Os dois lugares:** `LoadoutConfig`, que precisa ser idêntico.

## Como funciona
1. O atributo `LoadoutOpen` no LobbyGui manda os botões e painéis para fora (ou de volta).
2. O servidor decide: o cliente pede `Equip(slot, id)` e mostra o que os atributos `Loadout_Rifle` e `Loadout_Pistol` dizem.
3. Na hora do teleporte o servidor trava (`LoadoutLocked`) e manda a escolha em `TeleportData.loadouts`. Se o teleporte falha, destrava.
4. Na partida vale o que veio no teleporte; sem isso, o save `PlayerLoadout_v1`; sem save, o padrão. Id inválido vira o padrão.

## Para acrescentar uma arma
1. Definição e modelo na partida (guia [[Combate - Como Fazer (Procedimento)]]), sem mexer em `CombatConfig.Order` (é a lista de slots).
2. Cópia do modelo em `WeaponModels` no lobby.
3. Uma linha em `LoadoutConfig`, nos dois lugares, com `Price` (sem `Price` a arma é livre, D-348).
4. Modelo feito de uniões: atributos `BoxCentre` e `BoxSize` (ver [[Combate - Modelar Arma Detalhada (Guia)]]), senão a arma sai pequena e torta no cartão e na maleta. O tutorial já aceita qualquer rifle (D-343).

## Testado no Studio (2026-12-31)
- **Partida:** rifle falso de 5 balas veio pelo teleporte e saiu na mão pelas teclas, pelo início da partida e pelo pedido do cliente; pistola no lugar do rifle, id inventado e lixo viraram o padrão; botão WEAPON do celular simulado trocou pistola e rifle. O rifle falso foi apagado.
- **Cena 3D:** maletas, encaixe e direção das armas conferidos por foto na base.

## Não testado
Jogo publicado, aparelho de verdade, party com outra pessoa, convite chegando com o LOADOUT aberto.

## Falta
Nada em aberto.

## Testado no lobby (2026-12-31, PC e Galaxy A16 simulado)

- Abrir, trocar de maleta, voltar e reabrir na última maleta vista; clique duplo não quebra.
- Arrastar com mouse e com toque: contorno amarelo, soltar na maleta equipa, soltar fora devolve; rolar a lista com 4 armas (3 falsas, já apagadas).
- Travado (`LoadoutLocked`): arraste e pedido direto recusados; travar com a arma na mão devolve a arma.
- Busca ligada antes de abrir: a caixa continua na tela e o X cancela; tela de viagem cobre tudo.
- Corrigido no teste: arma em dobro sobre a lista, câmera mexendo demais, barra de rolagem sem precisar, câmera que ficava no lugar da maleta; no celular, lista alinhada ao cabeçalho, maleta no meio do espaço livre e cartões mais altos.
- `Canvas` do LoadoutGui copia o tamanho do Canvas do LobbyGui (que tem a trava 16:9 do usuário).

## Viagem testada no Studio (2026-12-31)

- O Studio agora faz o teleporte de verdade entre os lugares: BUILD BASE e ATTACK num Play do lobby abrem a cópia da base que está na nuvem (pode estar atrasada em relação ao Edit).
- Arma trocada 0,7 s depois de clicar em BUILD BASE (tela de viagem já aberta): foi a que viajou. Na base, com a arma falsa presente, o jogador ficou com ela.
- ATTACK com uma base falsa na fila de teste: chegou como atacante, com a escolha junto.
- O save da escolha (`Studio_PlayerLoadout_v1`) voltou no Play seguinte.
- Corrigido: se a viagem de ATTACK falha depois de aceita (`TeleportInitFailed`), agora destrava as armas, fecha a tela de viagem e avisa. Não testado: não há como forçar essa falha no Studio.
- `Canvas` já mantém 16:9: não precisa de UIAspectRatioConstraint nos elementos do LoadoutGui (brigaria com os tamanhos do celular).

## Sons escolhidos (D-328, D-329)

Abrir 2, fechar 4, pegar 8, soltar 12 e trocar de maleta 13. O quinto número da linha em `LoadoutConfig.Sounds` é o tempo, em segundos, em que o volume cai aos poucos até o fim. Testados no lobby com cliques e arraste; enquanto a cortina fecha, o botão LOADOUT ignora cliques, então abrir e fechar não se misturam.

## Brilho suave ao clicar na arma equipada (D-342, 2026-12-31)

Clicar na arma que já está na maleta acende a luz amarela nela: entra em 0,18 s, fica 0,25 s e some em 0,55 s (`SHINE` no `LoadoutClient`). Clique repetido mantém a luz acesa, sem piscar. **Testado:** medido quadro a quadro no A16 simulado, com um clique e com três seguidos.

Ao acrescentar armas, o modelo é o do `Workspace/VitrineArmas/<arma>/Gun` da partida, com as medidas mudadas pelo usuário (ver [[Combate - Como Fazer (Procedimento)]]).

## Dez armas (D-343, 2026-12-31)

5 rifles e 5 pistolas, todas livres. **Testado** no PC e no Galaxy A16 simulado: lista rola até a última arma, nomes e números cabem, arrastar equipa e salva, FAMAS bem enquadrada no cartão e na maleta; arma do tipo errado ou inventada é recusada pelo servidor. Sem som para o brilho amarelo (ele não quis).

## Armas à venda (D-348, 2026-12-31)

- 200 moedas cada, AWM 750; M4A1 e Glock livres. Cartão com cadeado e preço (`List.Card.Locked`).
- Arma trancada pode ir à maleta: botão `Canvas.Buy` com moeda e preço; primeiro clique CONFIRM (3 s), segundo compra. Sem comprar, volta a anterior ao trocar de maleta, sair ou começar a busca.
- O servidor recusa equipar sem ter (`LoadoutService`); na partida, `PlayerLoadout` só aceita arma comprada.
- Testado: compra, falta de moedas, reset, recusas, PC e Galaxy A16 simulado. Não testado: arma comprada chegando a uma partida real.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas - Planejado]]
