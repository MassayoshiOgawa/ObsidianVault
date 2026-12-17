---
tipo: decisões
status: ativo
verificacao: n/a
criado: 2026-12-17
atualizado: 2026-12-17
resumo: Texto completo das decisões D-211 a D-220 do Base Invaders (data, decisão, motivo, notas afetadas)
tags: [roblox, decisões, base-invaders]
---
# Decisões D-211 a D-220 · Base Invaders

Índice com todas as decisões: [[14 - Projetos/Base Invaders/03 - Decisões]]. **Não reabra uma decisão sem o usuário pedir.** Mais recente embaixo.

| ID | Data | Decisão | Motivo | Notas afetadas |
|---|---|---|---|---|
| D-211 | 2026-12-17 | Usuário pediu (2026-12-17): ao morrer o mouse fica livre (não preso no centro); o espectador vê exatamente o que o espectado vê: posição e ângulo da câmera, braços com a arma e a skin, movimento dos braços, mira branca, bolinha, ponto vermelho, camera shake e locomoção. Eu escolhi: o cliente do espectado manda ~20 pacotes por segundo (ViewState, não confiável) com a câmera final, a pose da arma/mãos e as marcas do HUD; o servidor (SpectateRelayServer) só repassa a quem assiste; o cliente do espectador redesenha com o mesmo ViewModel e Hud (CombatClient, trecho "spectator mirror"). Se não chegam pacotes (espectado sem arma), cai na visão simples de câmera no companheiro. Limitação: clarão do cano e cápsula ejetada não são espelhados. Sistema: Sistema - Espectador Espelhado. Código: CombatClient, MatchClient, SpectateRelayServer. | Usuário | [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]] |
| D-212 | 2026-12-17 | Usuário pediu (2026-12-17): construção no celular com botão CONFIRMAR ao lado do ROTATE (quadrado): o jogador toca várias vezes para posicionar o bloco e confirma para colocar de verdade. Nas Settings, aba/linha "sistema de construção no celular" (só aparece no celular): texto à esquerda e, no meio, Legacy (o atual) ou Default (o novo), com duas setinhas, uma em cada canto. Loja: tirar os itens fictícios. Eu escolhi: PlayerSettings (ReplicatedStorage/Settings) define as opções (Optimization e MobileBuild); PlayerSettingsServer guarda em atributos Setting<Nome> e salva no DataStore PlayerSettings_v1 só fora do Studio; padrão do celular = Default; a loja ficou com lista vazia e a mensagem NO ITEMS YET (a frase do pedido veio cortada: pergunta aberta). Sistema: Sistema - Opções do Jogador. | Usuário | [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]] |
