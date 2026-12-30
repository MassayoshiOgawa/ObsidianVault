---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-22
atualizado: 2026-12-27
resumo: Conjunto da loja com estação de vigia e câmera: estação 1 e câmera 3 escolhidas e no jogo (D-243, D-244)
tags: [roblox, sistema, base-invaders]
---
# Sistema - Câmeras de Vigilância

## O que o usuário pediu (2026-12-22)

- Conjunto (bundle) de blocos na loja: comprar as câmeras traz a **estação de vigia**, para assistir às câmeras, e a **própria câmera**.
- Estação com 5,5 studs de altura, no formato do modelo que ele fez (`Workspace/EstaçãoDeVigia`): mesa com 2 monitores, teclado e mouse. Pediu 5 modelos bem detalhados, com no mínimo 35 peças cada, e nada futurista.
- 10 tipos de câmera com ideias diferentes, no mínimo 15 peças cada, para ele escolher a melhor.
- Depois da escolha: a câmera pode ficar no chão, na parede e no teto, **mudando de forma** em cada caso, e gira de 45 em 45 graus (diferente dos outros blocos).
- Por último, com as duas coisas funcionando: o conjunto na loja, com 2 quadrados de altura (igual a alçapão e treliça) e 3 de largura, estação à esquerda e câmera à direita, por **1.200 moedas**.

## Catálogo na Vitrine

Estações em `Workspace/VitrineEstacoes` (modelos `Station_1` a `Station_5`, todas com 5,5 de altura e base de cerca de 6 x 3):

| Número | Nome na placa | Descrição | Peças |
|---|---|---|---|
| 1 | Classic Office | Mesa de nogueira com gaveteiro, torre de computador, 2 monitores finos, caneca e papéis | 115 |
| 2 | 90s Guardhouse | Mesa de aço verde, 2 monitores de tubo bege, telefone, fitas e prancheta | 135 |
| 3 | Workshop Bench | Bancada de oficina com monitores presos num cano, caixa de ferramentas, carretel e painel de ferramentas | 137 |
| 4 | Field Bunker | Tábuas sobre caixotes militares, sacos de areia, monitores de tubo verde-oliva, rádio de campo, binóculo e lampião | 174 |
| 5 | Mahogany Study | Mesa de mogno com puxadores de latão, luminária de banqueiro, teclado de máquina de escrever e livros | 134 |

Câmeras em `Workspace/VitrineCameras` (modelos `Camera_1` a `Camera_10`; o suporte de exposição é separado, `Stand_1` a `Stand_10`):

| Número | Nome na placa | Descrição | Mostrada em | Peças |
|---|---|---|---|---|
| 1 | Classic CCTV | Câmera bege clássica com quebra-sol | Parede | 27 |
| 2 | White Bullet | Cilíndrica branca com luzes de visão noturna | Parede | 37 |
| 3 | Ceiling Dome | Cúpula de vidro escuro com o olho dentro | Teto | 21 |
| 4 | Antique Bellows | Câmera antiga de fole, madeira e latão, em tripé | Chão | 37 |
| 5 | Film Reels | Filmadora com dois carretéis e manivela | Parede | 37 |
| 6 | Birdhouse | Casinha de passarinho com a lente na porta | Parede | 34 |
| 7 | Scrap Can | Lata, fita, bateria e fios de sucata | Parede | 39 |
| 8 | Wooden Owl | Coruja de madeira com a lente num olho | Chão | 41 |
| 9 | Armoured Cage | Blindada com grade na frente | Teto | 44 |
| 10 | Copper Periscope | Periscópio de cobre e latão com válvula e manômetro | Chão | 34 |

## Escolhas minhas

- As ideias, nomes e cores de cada modelo.
- A parte que mira fica num submodelo `Head`, para depois poder virar sozinha e trocar só a base no chão, na parede ou no teto.
- As imagens nas telas são desenhos parados, só para mostrar a ideia.

## Conferência

Contagem de peças, altura e fotos de perto feitas em 2026-12-22. Faces quase coladas de cores diferentes zeradas nos blocos; cilindros e cunhas conferidos só por foto. Nenhum modelo tem script.

## Não dito (perguntar na hora de implementar)

Se o atacante deve poder destruir a câmera, se o defensor pode mirar a câmera enquanto assiste e se as telas da estação devem mostrar imagem ao vivo. O restante foi escolhido por mim na D-244, para o usuário ajustar.

## Implementação (D-244)

**Escolha do usuário:** estação 1 e câmera 3, já no jogo. O catálogo abaixo fica como registro.

**Como funciona**
- Loja: conjunto `SURVEILLANCE KIT`, 1.200 moedas, cartão de 3×2 no topo. Os itens do jogo são liberados pelo campo `grants` em `ReplicatedStorage/ShopConfig`.
- Câmera: a superfície mirada escolhe a forma; R (ou o botão de girar) muda a direção do olho em 45°; o anel horizontal da ferramenta de edição faz o mesmo depois de colocada. Com as setas ela desliza pela superfície e é recusada se sair dela. Não pode ser copiada.
- Um número só descreve a montagem: `montagem * 8 + giro` (atributo `MountCode`, salvo como `k`).
- Moldes: `Build/Templates/SurveillanceStation`, `SecurityCamera` (teto), `SecurityCamera_Wall`, `SecurityCamera_Floor`.
- Estação: tecla E abre a primeira câmera da base; Q e E trocam, F sai (botões na tela para celular). Os atalhos de construção somem enquanto se assiste.

**Testado no Play (2026-12-22), com posse simulada e sem gravar save**
- Cartão na loja; recusa sem compra; limite com 1 e com 4 compras.
- Colocar nas três formas, giro de 45° (R e anel), mover, desfazer e refazer, salvar e recriar a partir do registro.
- Assistir na construção e numa partida simulada como defensor: trocar, sair, primeira pessoa e mouse de volta.

**Não testado:** compra de verdade, celular, controle, 2 jogadores, o aviso da estação escondido para atacante e a saída ao tomar dano.

**Em aberto:** as telas do modelo da estação continuam com desenhos parados (a imagem ao vivo aparece em tela cheia).

## Ajustes de 2026-12-22 (D-245)

- Conjunto na loja: último da lista, compra única, 1 estação e 2 câmeras (`amounts` no `ShopConfig`); limites por base 1 e 2. Quem já tinha comprado mais conta como 1.
- Aviso da estação: branco e só com pelo menos uma câmera do mesmo dono na base (`refreshPrompts`, a cada 0,5 s).
- Teclas: A e D (ou setas) trocam, E (ou Backspace) sai; no controle continuam L1, R1 e B. O mesmo aperto de E que sai não abre de novo. No celular, botões 10% maiores e sem a letra.
- Testado no Play: aviso sem e com câmera, limite, A, D, E e reabrir. Não testado: celular.

## Seta de mira na colocação (D-252)

`BuildClient` desenha uma seta laranja (`CameraAimArrow`, fora do fantasma para o contorno vermelho/verde não mudar a cor) usando `CameraMount.view`: mesmo ponto e direção que a estação de câmeras vê. Testado no Play no chão (giro com R), na parede e no teto. Desde a D-253 também no EDIT (seção abaixo).

## Seta também no EDIT (D-253)

A seta virou o módulo `Build/CameraArrow`, usado pelo `BuildClient` (colocação) e pelo `MoveClient` (câmera selecionada no EDIT). Testado no Play: aparece, acompanha o giro do olho e some ao fechar o EDIT.

## Braços escondidos ao olhar as câmeras (D-255)

`SurveillanceClient` liga o atributo `WatchingCameras` no jogador; com ele o `CombatClient` guarda os braços e a arma da tela.

## Colocação da estação girada (D-283)

A estação mede 6 x 5,5 x 3. Girada em 90 ou 270 graus, a checagem de espaço girava a caixa duas vezes e recusava blocos colados. Corrigido no `BuildGrid` (`boxSize` no `compute` e no `fromCenter`); vale também para porta, porta de segurança e arame. Cópias de antes: `ServerStorage/OldTemplates_Backup/Scripts_antes_D283`.

## Teste pela interface (D-283)

No Play, escolhendo a estação no painel, girando com R até 270 graus e clicando: colocada encostada num bloco de madeira (90 graus: fantasma válido no mesmo lugar). **Não testado:** celular.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
