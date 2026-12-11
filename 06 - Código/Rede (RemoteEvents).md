---
tipo: técnica
status: rascunho
verificacao: não-verificado
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox]
---
# Rede (RemoteEvents)

- Crie os Remotes em ReplicatedStorage (pasta `Remotes`).
- No servidor, **sempre** valide: tipo do argumento, distância, cooldown, se o jogador tem o item.
- Limite a frequência de envio (rate limit).
- Não confie em valores enviados pelo cliente.
- Para anti-cheat e simulação, prefira [[06 - Código/Server Authority]].