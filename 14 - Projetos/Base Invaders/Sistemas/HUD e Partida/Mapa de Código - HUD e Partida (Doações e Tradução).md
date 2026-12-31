---
tipo: referência
status: ativo
verificacao: n/a
criado: 2026-12-31
atualizado: 2026-12-31
resumo: Parte de Mapa de Código - HUD e Partida: Scripts de doações e tradução (D-326, D-327)
tags: [roblox, referencia, base-invaders]
---
# Mapa de Código - HUD e Partida (Doações e Tradução)

Parte de [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Mapa de Código - HUD e Partida]] (separada em 2026-12-31 para a nota principal não passar de 16 KB).

## Scripts de doações e tradução (D-326, D-327)

| Caminho no Studio | Tipo | Roda em | O que faz | Detalhe |
|---|---|---|---|---|
| `ReplicatedStorage/DonationConfig` | ModuleScript | Os dois | Produtos de doação, cores e tempo dos destaques | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Doações em Robux (Ranking e Pódio)]] |
| `ServerScriptService/DonationService` | ModuleScript | Servidor | Soma o Robux gasto, ranking e compras recentes (igual na base e no lobby) | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Doações em Robux (Ranking e Pódio)]] |
| `ServerScriptService/DonationServer` | Script | Servidor | Publica os quadros, monta o pódio e o boneco R6 do top 1 | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Doações em Robux (Ranking e Pódio)]] |
| `StarterGui/DonationGlobal/DonationClient` | LocalScript | Cliente | Desenha os três quadros e abre a compra | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Doações em Robux (Ranking e Pódio)]] |
| `ServerStorage/TranslationWords` | ModuleScript | Só no Edit | Dicionário inglês e português; build() grava a tabela de tradução | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Tradução para Português]] |

## Remotos (`ReplicatedStorage/MatchRemotes`, criados pelo MatchSetupServer)
| Remoto | Direção | Parâmetros | Para quê |
|---|---|---|---|
| `RequestStart` | cliente -> servidor | nenhum | membro pede ao dono para começar |
| `StartRequested` | servidor -> dono | `(nome do membro)` | pop-up na tela do dono |
| `SaveSetup` | cliente -> servidor | `(night, min, max)` | dono salva a configuração |
| `Notice` | servidor -> cliente | `(texto)` | resposta curta |
| `StartTest` | cliente -> servidor | nenhum | o dono pede o teste da base (D-127) |
| `TestEvent` | servidor -> cliente | `("Started", fimDoTeste)`, `"Validated"`, `"Failed"` ou `"Stopped"` | contagem e resultado do teste |
