---
tipo: referência
status: ativo
verificacao: n/a
criado: 2026-12-25
atualizado: 2026-12-25
resumo: Parte de Mapa de Código - HUD e Partida: Mudanças de 2026-12-17 (D-207)
tags: [roblox, referencia, base-invaders]
---
# Mapa de Código - HUD e Partida - Mudanças

Parte de [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida]] (separada em 2026-12-25 para a nota principal não passar de 16 KB).

## Mudanças de 2026-12-17 (D-207)

- `MatchConfig`: `EndScreenSeconds` 5, `LobbyLeadSeconds` 2, `RespawnAfterReloadSeconds` 1, `ReloadSaveOnTest` false, `AuraSeconds` 10, `StartWeapon` "Pistol".
- `MatchQueueServer`: aura azul do diamante, atacante vai ao lobby aos 2 s, espera 1 s após recarregar a base, não recarrega o save no START MATCH. `BaseTestServer`: não recarrega o save no START TEST; `onBaseEdit` invalida a base na hora. `MatchSetupClient.freeCamera`: câmera livre após o teste. `MatchClient`: morto com mouse livre (Classic) e `announceTarget`. `ShopClient`/`ShopConfig`: loja sem itens (NO ITEMS YET). `SettingsClient`: bloco de opções (`Block4`).

## Espera dos atacantes e Cancel Test (D-196, D-197)

- `MatchQueueServer`: fases waiting/joining/loading (loadedOf, checkLoading, startJoining, startLoading, releaseSlot, sendAway); `MatchSetupServer`: novo remoto `AttackerReady`; `MatchSetupClient`: faixa Joining/Loading e aviso de pronto no fim do script; `MatchConfig`: JoinWindowSeconds, LoadSeconds, textos; `BaseTestServer`: START TEST de novo pelo dono = cancelar o teste (CANCEL TEST, TEST CANCELLED).
