---
tipo: handoff
status: ativo
verificacao: parcial (Studio e Git conferidos em 2026-12-14; o Studio é a verdade se divergir)
projeto: Base Invaders
numero: 6
criado: 2026-12-14
atualizado: 2026-12-14
resumo: Handoff nº 6 do Base Invaders: combate novo em primeira pessoa (réplica dos 17 vídeos), mira em círculo que atira sozinho com ponto vermelho, bolinha roxa guardada, recarga da pistola com as duas mãos (D-161 a D-174); falta testar com 2 jogadores e no celular
tags: [roblox, handoff, continuidade, base-invaders]
---
# Handoff atual · Base Invaders (nº 6)

> **Se você é uma IA abrindo um chat novo:** leia **só estes dois arquivos** (`vault handoff-ler` imprime os dois): esta nota e a **parte 2** ([[14 - Projetos/Base Invaders/Handoff/Handoff - Detalhes Técnicos]]). **Não leia a pasta `Histórico/`** (handoffs antigos, um arquivo cada; só `vault handoff-ler N` se o usuário pedir). Siga o [[00 - Guias/09 - Protocolo de Handoff]]. **Use o Vault pelo comando `vault`** (skill `vault-roblox`): `vault inicio`, `vault proximo`, `vault buscar`, `vault id D-0xx`, `vault titulos`/`secao`. **Não leia o Vault inteiro**; um hook nega `Read` de nota inteira com mais de 8 KB sem `offset`/`limit`. No Studio, skill `roblox-economia-studio` (cole `ler.luau`) e `roblox-implementar-testar`. **Este handoff é curto de propósito: o detalhe está no Vault.**

## Em uma frase
Além do que o nº 5 descrevia (lobby, party, fila, partida completa, saves, construção), o jogo ganhou um **sistema de combate novo em primeira pessoa**, feito como réplica dos 17 vídeos de referência, com **mira em círculo que atira sozinho**. Falta **publicar de novo** e **testar com 2 jogadores reais e no celular**.

## O que foi feito desde o handoff nº 5 (mais recente primeiro)
- **Mira (D-171 a D-174, 2026-12-14):** `CombatConfig.AimMode = "Circle"` (padrão). Círculo branco com ponto branco que **acompanha a mira livre como a bolinha roxa** e vai ao centro ao mirar (ADS). **Inimigo dentro do círculo por 0,3 s e a arma atira sozinha**, sempre na parte do corpo **sob o ponto do meio** (senão a mais perto). Sem clique nem botão FIRE nesse modo. Círculo **60% menor na cintura**, tamanho cheio ao mirar (`Aim.Circle.HipScale = 0.4`). **Ponto vermelho só visual** mostra onde a bala cai. **A bolinha roxa não foi apagada:** `AimMode = "Dot"` a traz de volta com tudo (nota [[14 - Projetos/Base Invaders/Sistemas/Combate/Combate - Modo Bolinha Roxa (Guardado)]]). O servidor recebe a parte escolhida como 3º argumento de `Fire` e confere (inimigo vivo, alcance, até 15°).
- **Recarga da pistola:** a esquerda põe o pente e segura a arma; a **direita** puxa o ferrolho, solta e volta à empunhadura (faixa `RightHand` no `WeaponAnimator`).
- **Armas e corpo (D-161 a D-170):** pistola Glock 17 e rifle M4A1 com animações de sacar, guardar e recarregar, mira livre com atraso máximo, ADS, recuo, balanço ao andar, movimento com inércia, braços na skin e camisa do jogador, **torso e pernas visíveis ao olhar para baixo**, poses em 3ª pessoa para os outros. **Teclas de teste: Y = pistola, H = rifle** (liga/desliga/troca o teste sem partida). Rifle 10% à direita no quadril; mira do rifle à direita; **mira da pistola no centro com os braços esticados**, pulo reto para cima. Pernas 0,75 stud para trás. Corrigido o bug de andar sozinho olhando para baixo e voar olhando para cima (cópia do torso sem colisão).
- **Construção e base (D-149 a D-160):** busca de atacantes trava a construção da party, nova validação ao mexer na base, fim da partida (atacantes ao Lobby, defensores ficam), aviso do START TEST sem diamante, toque no celular para mover, girar e esticar, giro em 45° com pivô fixo, pulo desligado no teste da base. Ver `vault id D-149 D-160`.

## Decisões novas desde o nº 5
D-149 a D-174 (`vault ultimas d`). As do combate: D-161 réplica dos vídeos · D-165 a D-170 H, pernas, rifle e pistola · **D-171 círculo que atira sozinho** · D-172 círculo segue a mira livre · D-173 círculo 60% menor · **D-174 ponto vermelho**. Perguntas novas juntas em **P-026**; P-025 respondida ("deixar como está").

## Estado do Studio e do Git
- **Dois Studios** (ids mudam: `list_roblox_studios`): "Invasores da Base" (placeId `78887852201083`, id desta sessão `dd56f2ab-e8f6-4484-ab2b-2990b0fd8607`) e o **Lobby** (placeId `104096778273519`, id `a91856b5-7546-48b4-b6a7-69058aea2bd2`). Mesma experiência `10784126123`.
- **O usuário disse (2026-12-14) que salvaria e publicaria o jogo ao sair.** Confirme com ele se isso foi feito.
- **Vault (Git):** o commit do handoff é o último; `git log -1`.
- **Não testado:** **2 jogadores reais** (a conferência do servidor contra o corpo posado de outro jogador, tiros entre times), **celular** (layout do combate, AIM sem FIRE, círculo), a mira livre com **mouse real** (só simulada), a recarga da pistola vista pelos outros (o `BodyPoser` só baixa a mão esquerda), clique real no modo `"Dot"`, e tudo da lista do nº 5 (diamante largado, espectador, volta ao Lobby).

## O que o usuário precisa fazer
- **Ctrl+S e publicar os dois lugares.** Antes: remover `Workspace/TestDummies` e conferir que `TestOwnerIsAttacker` está vazio. O Islands precisa de **MaxPlayers ≥ 12**. O emulador de dispositivo do Studio estava em "iPhone 17 Pro" (com ele o mouse simulado não chega ao jogo: ver a nota de armadilhas).
- Testar a partida com 2 jogadores reais e, se puder, no celular; responder P-026.
- O save 1 antigo do usuário (`BaseSaves_v1`, chave `u2730186661_s1`) só se restaura se ele pedir.

## Perguntas abertas
P-026 (combate: tamanho do círculo, recuo no círculo, ADS, ponto vermelho, recarga vista pelos outros, Y/H em servidor real, celular) e as de antes: P-004, P-005, P-015, P-022, P-024 e outras (`vault perguntas`).

## Próximo passo imediato
**Publicar os dois lugares e testar a partida com 2 jogadores reais** (tiros entre times, mira em círculo contra jogador de verdade, diamante largado, espectador, volta ao Lobby); depois recompensas e vitória do Lobby (Fase 7B). Igual a `vault proximo`.

## Cuidados deste momento
- **Responder em português**; o usuário **dita por microfone** (palavras trocadas: interprete). Texto do jogador em **inglês**; Vault em **português**. Chama a IA de Claude, Cláudia ou Cláudio.
- **Registrar só o que o usuário disse** pelo `vault`, no mesmo dia; `vault auditar` (esperado: 0 achados novos, 2 conhecidos do README, 1 aviso de tamanho em "Handoff - Detalhes Técnicos"). **Toda arquitetura e mecânica nova entra no Vault** e no Mapa de Código (combate: `Mapa de Código - Combate`).
- **Nunca salvar nem publicar o lugar**; lembrar Ctrl+S. **Nunca parar um Play do usuário.** **Nunca escrever nem apagar saves do usuário no DataStore ao testar** (use `MatchDirty` em runtime). Atributos de teste (`CombatTest`, `TestStartNow`, `TestKeepMatchOpen`, `TestMatchSeconds`, `MatchDirty`, `MatchPlaying`, `BaseTestActive`) devem estar `nil` em Edit ao terminar.
- **Nunca apagar** a bolinha roxa nem o sistema antigo (`ServerStorage/CombatTools/OldWeaponSystem_Backup`).
- Perguntas ao usuário só na hora de implementar e juntas no fim. O servidor decide; valores em `XConfig`; PC e celular; interface D-069 (cantos retos, cores sólidas). Criações novas em cima da Vitrine de Modelos. Câmera: primeira pessoa no ataque, terceira só na construção.
- **Handoff e commit só quando o usuário pedir** (commit sempre com push). **Handoff = reescrever estes dois arquivos por inteiro, só com o AGORA, e `vault handoff-guardar`** (grava a cópia no `Histórico/`); nunca acrescentar em cima do anterior.

## Onde achar cada coisa (não releia, busque)
Decisões em [[14 - Projetos/Base Invaders/03 - Decisões]] (`vault id D-0xx`) · roteiro em [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]] · combate em `Sistema - Combate em Primeira Pessoa`, `Combate - Como Fazer (Procedimento)`, `Mapa de Código - Combate` e `Combate - Modo Bolinha Roxa (Guardado)` · partida em `Sistema - Partida (Papéis, Timer e Fim)` · construção em `Mapa de Código - Construção`.
