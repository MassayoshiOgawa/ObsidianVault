---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-27
atualizado: 2027-01-01
resumo: Parte de Sistema - Partida (Papéis, Timer e Fim): Brechas anti-jogo e pegadas (D-237)
tags: [roblox, sistema, base-invaders]
---
# Sistema - Partida (Anti-jogo e Pegadas)

Parte de [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Partida (Papéis, Timer e Fim)]] (separada em 2026-12-27 para a nota principal não passar de 16 KB).

## Brechas anti-jogo e pegadas (D-237)

Usuário escolheu as correções da análise de brechas (decisão D-237). Como ficou:
- **Teste = trabalho do atacante.** Segurar o aviso do diamante agora só o CARREGA (`session.carrier`); a base só é validada quando quem carrega chega ao `SpawnLocationNormal` (D-257; raio `SpawnRadius` 16 e menos de 30 de altura, a mesma regra da partida). Dano, morte, sair do jogo ou queda devolvem o diamante ao lugar e o testador ao spawn. Atenção: `TestSeconds` continua 60 e agora precisa cobrir ida e volta.
- **Queda só no teste.** A cada 0,1 s o servidor mede o pé (raio para baixo); cair `TestFallStuds` (8) ou mais conta como dano e manda ao spawn ("YOU FELL TOO FAR"). Na partida não há dano de queda. Testado: cair de um bloco de 10 manda ao spawn; descer um bloco de 4 não.
- **Portas e alçapões travados no teste.** `DoorServer`, `TrapdoorServer` e `DoorClient` desligam os avisos e recusam o uso enquanto `BaseTestActive`.
- **Registro novo da validação** (DataStore `BaseValidation`, chave `u<UserId>`): tabela `{ f = impressão digital, n = validado à noite, a = pegadas da ida, b = pegadas da volta }`. O formato antigo (só o texto) NÃO vale mais: toda base precisa ser testada de novo. Validado à noite vale para dia e noite; de dia só para dia; trocar `MatchNight` refaz a conferência na hora (testado: noite tira a validação, voltar ao dia devolve).
- **Pegadas.** Durante o teste o servidor grava o chão por onde cada testador anda desde o último spawn (a cada 1 stud). Ao pegar o diamante, o caminho até ali vira a fase 1; dali até o spawn, a fase 2. O caminho é limpo (voltar a menos de 2 studs de um ponto com pelo menos 4 studs de caminho no meio corta o laço), e vira uma pegada a cada 2 studs, pé esquerdo e direito a 0,6 do centro. Fica guardado relativo ao centro da plataforma. Na partida, `MatchQueueServer` pede `ServerStorage/BaseValidationPrints` e publica em `ReplicatedStorage/Footprints` (JSON) com o atributo `FootprintPhase` = 1; `takeDiamond` muda para 2 (continua 2 se o diamante cair, como o usuário escolheu); o fim da partida limpa. `FootprintClient` desenha: defensor vê todas, atacante (e morto assistindo, pela câmera) só a até 20 studs. Desde a D-249 as pegadas vizinhas dividem uma folha (194 em 53 peças) e o caminho velho é apagado aos poucos, sem travar ao pegar o diamante. Visual em `Build/FootprintLook` (amostra em `Workspace/VitrinePegadas`, em cima da Vitrine). Testado no Play: 37 pegadas na ida, 32 na volta (desvio cortado), atacante via 20, defensor todas, fase 2 trocou.
- **Porta quebrável na partida.** Atacante que tenta abrir uma porta trancada marca `LockKnown`; a partir daí os atacantes atiram nela (mesma mira e mesmos 8 tiros do Breakable Block) e ela se desfaz. Destrancar limpa `LockKnown`. Tirei a luz verde/vermelha (`LockLight`) do molde (backup em `ServerStorage/OldTemplates_Backup/Door_D237_withLockLight`). Testado: sem `LockKnown` não dá tiro; com ele, quebra no 8º tiro. NÃO testado: o aperto de E do atacante numa partida de verdade (na simulação o E não chegou ao servidor com `MatchPlaying` ligado sem a partida real; a regra foi conferida ligando `LockKnown`).
- **Aviso do diamante** sempre aparece (`Exclusivity = AlwaysShow`).
- Ficam abertas por escolha do usuário: 6 (tamanho da equipe), 13 (frestas com blocos esticados), 14 (outras peças embaixo da ilha) e 16 (corpo do defensor no corredor). Desfazer/refazer (`BuildHistory.swap`) não passa pelas regras novas do diamante e dos spawns.

## Pegadas e porta (D-346, D-347, 2026-12-31)

As pegadas aparecem aos poucos em 0,7 s (`FootprintClient.FADE`, medido). A porta trancada quebra com 3 tiros, não mais 8.

## Porta trancada sem apertar E (D-359, 2027-01-01)

- O atacante a até 11 studs (`ShotTargets.Config.DoorFindDistance`) de uma porta trancada já pode atirar nela, sem tentar abrir antes. Cai com 3 tiros (D-346). O primeiro tiro marca `LockKnown`.
- **Testado em partida sozinho:** dos dois lados ela cai; a 20 studs, sem ser descoberta, a arma não atira.
