---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-30
atualizado: 2027-01-01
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

## Código escondido e BUY na party (D-344, 2026-12-31)

- **Lista do criador** (`Block13/CodeRow`, nos dois lugares): `Reveal` (SHOW CODE) à esquerda, `Prize` à direita. O clique troca o botão pelo código; o texto do código só entra na tela nesse momento. `MenuShell.Changed` (fechou ou trocou de aba) esconde todos. Letra igual à do título: `DText` 25,2 nos três.
- **BUY** (`PartyPanel/Rows/GamePass1/Buy`, lobby): aparece se `RobuxConfig.has(player, "PartySlot")` for falso. O clique põe o atributo `ShopPick = "PartySlot"`, e o `ShopClient` abre a SHOP, vai ao item e pulsa 3 vezes. Antes a linha abria direto a janela de compra do Roblox.
- **Quem tem o passe não vê o BUY**, nem o criador. Para ver: Play no Studio e, no servidor, `Pass_PartySlot = nil`.
- Cópias de antes: `OldTemplates_Backup/Codigos_e_Party_antes_D344`.
- **Testado (Play, 1 jogador):** lobby no PC e no Galaxy A16 simulado, lista na Base no PC; revelar, trocar de aba, fechar no X; BUY some com o passe; estado de membro simulado. **Não testado:** compra real, party com outra pessoa, celular de verdade.

## Texto do código como foi escrito (D-347, 2026-12-31)

A lista mostra o código com as letras que o criador digitou (ex.: 65154players); o resgate aceita maiúsculas ou minúsculas (`CodeServer`, nos dois lugares). Testado.

## Código de moedas (2027-01-01, D-357)

- `5000gimmecoins` = +5.000 moedas, uma vez por conta, na base e no lobby. No `CodeServer`, um código com `coins` chama `Economy.addOnce`.
- Testado só na memória: primeira vez dá 5.000, segunda recusa, dois pedidos juntos dão uma vez só. O criador já tem o máximo de moedas, então nele o número não muda.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas - Planejado]]
