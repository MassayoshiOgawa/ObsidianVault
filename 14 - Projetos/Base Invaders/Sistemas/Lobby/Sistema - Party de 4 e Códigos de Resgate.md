---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-30
atualizado: 2026-12-30
resumo: Vaga extra da party por Game Pass ou código, REDEEM CODE e o que falta para vender (D-306, D-307)
tags: [roblox, sistema, base-invaders]
---
# Sistema - Party de 4 e Códigos de Resgate

## Como funciona
- **Tamanho:** `PartyConfig` (lobby): `BaseMax` 3 e `GamePassExtra` 1. Vale o passe do **líder**.
- **De onde vem a vaga:** atributo do jogador `Pass_PartySlot` (Game Pass) ou `Free_PartySlot` (código). O `PartyServer` procura os dois ao entrar e atualiza a party na hora em que mudam.
- **Códigos:** lista só no `ServerScriptService/CodeServer` (lugar principal). Gravados no DataStore `Codes_v1`, chave `u<UserId>`, com `codes` e `rewards`. Código novo = uma linha em `CODES`.
- **Tela:** `SettingsBody/Block13`, sempre o último bloco das SETTINGS (`RedeemClient`).
- **Compra:** quarta linha trancada (`PartyPanel/Rows/GamePass1`) no lobby e cartão BIGGER PARTY na loja (`RobuxConfig`, item `PartySlot`).

## Falta
- O usuário criar o Game Pass e mandar o ID: `RobuxConfig` (campo `pass` do `PartySlot`) e `PartyConfig.GamePassId` no lobby. Até lá aparece COMING SOON.
- O TEST BUY do criador vale só na loja; não abre a vaga no lobby. Para testar a vaga, use o código.

## Testado no Studio (2026-12-30)
Código certo, repetido, errado e rápido demais; vaga volta ao entrar de novo; linha trancada avisa; com a vaga a party vira 1/4. **Não testado:** compra real, leitura do código pelo lobby publicado, party com pessoas de verdade.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas - Planejado]]
