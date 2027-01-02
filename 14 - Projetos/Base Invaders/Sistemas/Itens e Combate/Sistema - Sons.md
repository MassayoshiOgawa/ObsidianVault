---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-24
atualizado: 2027-01-01
resumo: Todos os sons do jogo (menos a interface): onde ficam os ids, quem toca, quem ouve, dano de queda e o que falta
tags: [roblox, sistema, base-invaders]
---
# Sistema - Sons

## O que o usuário pediu (D-251, 2026-12-24)
Sons para tudo, menos a interface. Conjuntos de 5 sons parecidos, sem repetir o anterior, para colocar bloco, arame farpado, tiro do Dispenser e passos por piso. Dispenser "vendo" o jogador: laser de 0,3 s. Estação de câmeras: um som para abrir, outro para fechar (estilo FNAF) e chiado de TV antiga (0,2 s) ao trocar. Também armas, portas, quebra, dano, morte, queda (com dano), alarme do diamante, vitória, derrota e fundo (pássaros de dia, grilos à noite).

**Falta conversar:** a que distância cada som é ouvido e quem ouve (só o jogador, atacantes, defensores).

## Onde mexer
- `ReplicatedStorage/GameSounds/SoundConfig`: ids, corte de cada arquivo, volume, distância (`Ranges`), passada, pulo e pouso. Trocar um som = trocar o id e os dois tempos.
- `GameSounds/SoundKit` (cliente): escolhe sem repetir e toca (API de áudio). `GameSounds/Play` + `ServerScriptService/SoundEvents`: o servidor manda tocar.
- `StarterPlayerScripts/SoundClient`: passos, pulo, pouso, escada, gemido, morte e fundo. `FootstepMute` cala os sons padrão trocados.
- `ReplicatedStorage/FallConfig` e `ServerScriptService/FallDamageServer`: dano de queda.
- Ganchos: BuildServer, WireServer, DispenserServer, DoorServer, TrapdoorServer, SecurityDoorServer, ShotTargetsServer, MineBlast, TurretServer, MatchQueueServer, BaseTestServer, MatchClient, SurveillanceClient, `Combat/Lib/Sounds`, `Weapons/Pistol` e `Rifle`. Cópias anteriores em `ServerStorage/OldTemplates_Backup/*_D251_before`.

## Eu escolhi (o usuário não disse)
- Áudios da biblioteca licenciada do Roblox (Pro Sound Effects e APM), escolhidos por nome e forma de onda, **não de ouvido**. O som das câmeras imita o estilo do FNAF sem usar o áudio original.
- **Dano de queda:** só na partida, igual para os dois times; 8 studs = 10% da vida, +3,75% por stud (20 = 55%, 32 = morte). Só conta queda de verdade (escada não tira vida). No teste da base continua a volta ao spawn, com o som de osso.
- Pisos: areia (bloco quebrável) usa o som da grama; metal e torreta usam o do metal oco; plástico usa o do plástico oco. As 6 partes de teste do usuário na Vitrine foram ancoradas, ganharam o atributo `Surface`, e criei a sétima, `Madeira`.
- Pistola com um tiro só variando o tom (o usuário não pediu 5 tiros de arma).

## Limites de hoje
- A porta de segurança só tem som de fechar (ela só reabre no reinício, que é silencioso).
- Câmera não pode ser destruída por nada no jogo hoje, então não tem som de destruição. O dispenser pode (D-365) e usa o som BreakRubble, sem som próprio.
- Recarga de outro jogador não é ouvida (só os tiros).

## Testado no Studio (2026-12-24, sozinho)
Os 7 pisos de teste e os pisos reais (grama, plataforma preta, bloco de madeira, os dois spawns); colocar bloco sem repetir; salvar/carregar silencioso no teste da base; queda na partida (6 = nada, 20 = 54%, soltar da escada a 9 = 13%); subir e descer a escada sem dano; arame; Dispenser; porta e alçapão; quebra de bloco, torreta e vidro (mina); estação abrir, trocar e fechar; diamante, vitória e derrota; morte; fundo de dia e de noite; nenhum erro no console.

**Não testado:** de ouvido; atirar e recarregar com o mouse (os conjuntos das armas tocam, mas o clique simulado não disparou); 2 jogadores; celular; partida completa. O lugar do lobby não recebeu nada.

## Ajustes depois de ouvir (D-252)

- **Grama:** `StepGrass` (passos reais na terra) + `layer = "GrassRustle"` (folhas, baixo). O antigo era bola quicando na grama.
- **Apelidos:** `StepBase` = `StepStone`; `StepBlue` = `StepYellow`. O metal passou a ser `StepMetal` (treliça, torreta, dispenser, câmera, porta de segurança, arame, pisos de metal).
- **Mina:** superfície `None`: andar, pular e cair sobre ela não faz som. Desativar toca `MineDisable` (servidor, `MineServer`).
- **Armas:** `RifleEquip` (novo), `ChargeBack` e `ChargeRelease` trocados; `SlideBack` e `SlideRelease` (só a pistola) trocados por cliques curtos.
- **Testado no Play (1 jogador):** as 5 superfícies, mina (andar, pular, cair, desativar), saque do rifle, recarga da pistola; 0 erros. Não testado: ouvir, 2 jogadores, celular.

## Regra: avisar antes de decidir o som (usuário, 2026-12-27)

Toda vez que entrar algo novo que possa ter som (item, mecânica, efeito, botão, aviso), **lembrar o usuário** e listar os momentos que poderiam ter som. Ele orienta como fazer e quais as regras; só depois o som é criado ou ligado.

## Morte e final suave (D-284, D-285)

A morte toca o OOF oficial do Roblox (79348298352567). Um conjunto do `SoundConfig` pode ter `fade = segundos`: o `SoundKit` desce o volume até zero nesse tempo final. Testado no Play (1 jogador): um OOF por morte, sem som em dobro; coleta do medkit toca e desce no fim. **Não testado:** ouvido pelo usuário, 2 jogadores, celular.

## Som de colocar blocos (D-310, 2026-12-30)

Um som só para todos os itens (Soft pop, 132078503796732), ouvido apenas por quem coloca. Som novo do jogo toca por `AudioPlayer`, não por `Sound`: para conferir num teste, procure o AudioPlayer com o ID. Testado: o pedido chega ao cliente e o áudio está carregado; ouvir é com o usuário.

## Queda que machuca (D-323, 2026-12-31)

Osso (`Bone`) e baque (`FallThud`) vão para todos os jogadores, até 100 studs (faixa `Fall`), na partida e no teste da base. `LandThud` ficou só para o pulo normal.

## Sons de cada arma e bipes da busca (D-340, 2026-12-31)

- **Armas:** `GameSounds/GunSounds` tem 3 opções para cada som de 10 armas (237 no total: tiro, sem bala, sacar, guardar, pente sai e entra, ferrolho). `CHOICE` diz qual vale: 0 = som antigo (Glock 17 e M4A1, até o usuário escolher); as 8 novas usam a opção 1, provisória (até a D-342: hoje todas têm escolha). O `SoundConfig` junta tudo com o nome `<Arma>_<Som>`.
- **Ouvir:** `Workspace/VitrineSonsArmas`, 10 blocos; colunas são os sons e as fileiras 1, 2 e 3 são as opções. Arma automática toca uma rajada curta.
- Tudo da biblioteca Pro Sound Effects (licenciada pelo Roblox), escolhido por nome e pelo desenho da onda, **não de ouvido**.
- **Telas (escolha do usuário, nos dois lugares):** clique 2, fechar 2, janela abre 3, janela fecha 3, régua 1, deu certo 3, recusado 2, começo da busca 3. Bipe da busca: 5 (D-342).
- Equipar, guardar ou trocar de ferramenta não faz som de tela (por tecla e por clique).
- **Testado:** as 237 caixas disparam (primeiro toque num Play novo medido em 12: soa em até 0,07 s); a Glock 17, a M4A1 e as 8 novas usam os seus sons ao sacar, atirar e recarregar, sem erros; clique na aba = um som só; no lobby: início da busca, bipes nos segundos 1, 2 e 3, cancelar e parar. **Não testado:** como soam (só o usuário ouve) e outro jogador ouvindo.

## Quando cada som de arma toca (D-341)

| Placa | Quando toca |
|---|---|
| SHOT | A cada tiro |
| NO BULLETS | Apertar o tiro com o pente vazio (a recarga começa logo depois) |
| TAKE OUT | Ao sacar a arma |
| PUT AWAY | Ao guardar a arma ou trocar por outra (a que sai da mão) |
| MAGAZINE OUT / IN | Na recarga: o pente sai / o novo encaixa (.357: abre o tambor / entram as 6 balas) |
| SLIDE BACK / FORWARD | Pistolas, no fim da recarga: puxa a parte de cima / ela volta (.357: só FORWARD, o tambor fechando) |
| BOLT BACK / FORWARD | Rifles: puxa a alavanca / ela volta; ao sacar e no fim da recarga. M4A1: só ao sacar. AWM: também depois de cada tiro |

## Sons escolhidos das 10 armas (D-342, 2026-12-31)

Opção escolhida pelo usuário para cada som (`GunSounds.CHOICE`):

| Arma | Tiro | Sem bala | Sacar | Guardar | Pente sai | Pente entra | Ferrolho trás | Ferrolho solta | Alavanca trás | Alavanca solta |
|---|---|---|---|---|---|---|---|---|---|---|
| GLOCK 17 | 3 | 1 | 3 | 2 | 3 | 2 | 2 | 1 | – | – |
| DESERT EAGLE | 1 | 3 | 1 | 2 | 3 | 3 | 2 | 3 | – | – |
| BERETTA 93R | 3 | 2 | 3 | 2 | 3 | 3 | 2 | 3 | – | – |
| .357 MAGNUM | 2 | 2 | 2 | 2 | 2 | 2 | – | 1 | – | – |
| TEC-9 | 3 | 1 | 1 | 3 | 3 | 1 | 1 | 2 | – | – |
| M4A1 | 1 | 3 | 2 | 3 | 3 | 2 | – | – | 1 | 3 |
| AK-47 | 1 | 3 | 1 | 1 | 3 | 2 | – | – | 3 | 2 |
| FAMAS | 1 | 2 | 1 | 2 | 2 | 1 | – | – | 2 | 1 |
| SCAR-H | 1 | 2 | 1 | 2 | 3 | 1 | – | – | 3 | 1 |
| AWM | 2 | 3 | 1 | 2 | 3 | 2 | – | – | 1 | 1 |

As caixas `VitrineSonsArmas` e `VitrineSonsInterface` saíram do mapa e estão em `ServerStorage/OldTemplates_Backup/Tudo_antes_D342`. **Testado (Play):** cada arma dispara os sons com o nome dela ao sacar, atirar, ficar sem bala, recarregar e guardar; bipe 5 nos segundos 1, 2 e 3 da busca. **Não testado:** de ouvido, e outro jogador ouvindo.

Relacionados: [[Mapa de Código - Itens e Combate]]
