---
tipo: referência
status: ativo
verificacao: n/a
criado: 2026-12-27
atualizado: 2027-01-01
resumo: Scripts do tutorial obrigatório e do bot atacante no lugar das ilhas, atributos, remotos e o que mudou em scripts de outras áreas, desde 2026-12-27 (D-288)
tags: [roblox, referencia, base-invaders]
---
# Mapa de Código - Tutorial

Área criada em 2026-12-27 (D-288, D-289). Notas do sistema: [[Sistema - Tutorial Obrigatório]] e [[Sistema - Bot Atacante (Noob)]]. A parte do lobby (`TutorialGate`, `TutorialGuide`) está em [[Mapa de Código - Lobby]].

## Scripts
| Caminho | Tipo | Onde roda | O que faz | Nota |
|---|---|---|---|---|
| `ServerScriptService/TutorialServer` | Script |  | Dono do tutorial: decide quem faz, em que passo está, grava o progresso, trava e solta; escreve a chave `live` que o lobby lê | [[14 - Projetos/Base Invaders/Sistemas/Tutorial/Sistema - Tutorial Obrigatório]] |
| `ServerScriptService/TutorialRules` | ModuleScript |  | Porta entre o tutorial e os outros sistemas: `may` (pode fazer isto agora?) e `tell` (isto acabou de acontecer); não depende de nada | [[14 - Projetos/Base Invaders/Sistemas/Tutorial/Sistema - Tutorial Obrigatório]] |
| `ServerScriptService/TutorialBase` | ModuleScript |  | Monta a base do tutorial em cada fase: paredes iniciais do usuário em madeira, bloco solto, diamante, spawn, mina; guarda o molde do bot | [[14 - Projetos/Base Invaders/Sistemas/Tutorial/Sistema - Tutorial Obrigatório]] |
| `ServerScriptService/TutorialFight` | ModuleScript |  | A partida de treino: um defensor contra um bot, com os mesmos atributos e eventos de uma partida de verdade; alvos de treino; recomeça na derrota | [[14 - Projetos/Base Invaders/Sistemas/Tutorial/Sistema - Tutorial Obrigatório]] |
| `ServerScriptService/BotBrain` | ModuleScript |  | O bot que ataca a base: visão, ouvido, estados, caminho pelas pegadas, tiro, recarga, cobertura, diamante | [[14 - Projetos/Base Invaders/Sistemas/Tutorial/Sistema - Bot Atacante (Noob)]] |
| `ServerScriptService/TestMode` | ModuleScript |  | Modo só memória para testes no Studio: nenhum save, validação, moeda ou registro real é lido ou gravado; no jogo publicado nunca liga | [[14 - Projetos/Base Invaders/Sistemas/Tutorial/Sistema - Tutorial Obrigatório]] |
| `ReplicatedStorage/TutorialConfig` | ModuleScript |  | Só valores do tutorial: passos, lugares, tempos, textos e palavras coloridas | [[14 - Projetos/Base Invaders/Sistemas/Tutorial/Sistema - Tutorial Obrigatório]] |
| `ReplicatedStorage/Combat/BotConfig` | ModuleScript |  | Só valores do bot: vida, dano, reação, visão, rajadas, medo, caminho, piora após derrotas | [[14 - Projetos/Base Invaders/Sistemas/Tutorial/Sistema - Bot Atacante (Noob)]] |
| `ReplicatedStorage/UI/TutorialView` | ModuleScript |  | Desenha a tela do tutorial: luz, escuro, paredes de toque, frase, barra, janela da escolha e as marcas no mundo (caixa amarela e seta) | [[14 - Projetos/Base Invaders/Sistemas/Tutorial/Sistema - Tutorial Obrigatório]] |
| `StarterPlayer/StarterPlayerScripts/TutorialClient` | LocalScript |  | A cada quadro olha o jogo (ferramenta, aba, janela, bot) e responde o que acender e dizer agora em cada passo | [[14 - Projetos/Base Invaders/Sistemas/Tutorial/Sistema - Tutorial Obrigatório]] |
| `StarterGui/CreatorSkipGui/CreatorSkip` | LocalScript |  | Botão SKIP TUTORIAL do criador, na base e no lobby (D-293) | [[14 - Projetos/Base Invaders/Sistemas/Tutorial/Sistema - Tutorial Obrigatório]] |
| `ServerScriptService/MatchBots` | ModuleScript |  | D-377: a equipe de bots de uma partida: cria, solta um por vez, escolhe quem pega o diamante, limpa no fim | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Partidas contra Bots e Amigos]] |
| `ServerScriptService/BotBodies` | ModuleScript |  | D-377: o corpo do bot (aparência, arma, colisão) e usar portas | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Partidas contra Bots e Amigos]] |
| `ServerScriptService/BotWay` | ModuleScript |  | D-377: caminho do bot: linha das pegadas da validação ou rota calculada pelo Roblox | [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Partidas contra Bots e Amigos]] |

## Ligações
- **Atributos do jogador:** `Tutorial` (passo; `nil` = livre), `TutorialChecked` (já decidido, a tela de loading pode sair), `TutorialCarry` (leva o diamante no teste), `TutorialAgain` (o teste falhou), `TutorialLosses` (derrotas para o bot), `TutorialHide` (onde se esconder).
- **Remoto:** `ReplicatedStorage/TutorialRemote` (`RemoteEvent`). Cliente: `Ready`, `Done` + passo, `Choice` + `Stay` ou `Attack`. Servidor: `Say` + texto.
- **DataStore:** `TutorialProgress_v1` (no Studio, `Studio_TutorialProgress_v1`), chave `u<UserId>` = `{ v, phase, done, paid, skipped, broken }`; chave `live` = o lugar das ilhas publicado já tem o tutorial.
- **Tag** `BotCharacter`: o modelo do bot. Atributos no modelo: `State`, `Ambushes`, `Shots`, `Role`, `Weapon`, `AimPitch`, `Aiming`, `Reloading`, `HealthFloor`; `BindableEvent` `HitBy`.
- **Tela:** `StarterGui/TutorialGui` (`Light`, `Blockers`, `Fade`, `Say`, e a janela da escolha), em Scale e com os elementos salvos no lugar (D-204, D-275).
- **Modelos do usuário usados:** `ServerStorage/Paredes Iniciais` e `ServerStorage/Noob` (desde a D-290). **Não apagar:** sem o `Noob` não há tutorial.
- **D-290:** atributo `TutorialPractice` (treino de quem já tinha base); `SaveBridge` ganhou `Practice` e `Restore`; `ServerStorage/TutorialReset` (`BindableFunction`) e `ReplicatedStorage/CreatorResetTutorial` (`RemoteFunction`, só o dono); o registro ganhou `keep` e `reset`; chave `everyone`. Cópia dos scripts de antes da mudança: `ServerStorage/OldTemplates_Backup/Scripts_antes_D290` (8 no lugar da partida; o `TutorialGate` no lobby), desligadas.

## O que mudou em scripts de outras áreas (D-288)
| Script | Mudança |
|---|---|
| `BuildServer`, `BuildHistory`, `ShopServer`, `SettingsServer`, `BaseTestServer`, `MatchQueueServer`, `SaveServer`, `CombatServer` | Perguntam ao `TutorialRules` antes de agir e avisam o que aconteceu |
| `SaveServer` | Save automático só para quem fez a aula (`meta.auto`); automáticos seguidos ocupam uma linha; `ServerStorage/SaveBridge` para o tutorial |
| `SaveServer`, `BaseTestServer`, `EconomyService` | Aceitam o modo só memória (`TestMode`) |
| `SettingsServer` | `ServerStorage/GoToLobby` (`BindableEvent`): leva um jogador ao lobby |
| `MatchConfig`, `BuildGrid.countBlocks`, `MatchQueueServer`, `MatchSetupClient` | Mínimo de 15 blocos para a partida |
| `MatchSetupClient` | A janela BASE VALIDATED some quando uma partida começa, por qualquer caminho |
| `MatchClient` | Na derrota do tutorial, `TRY AGAIN IN` no lugar da volta ao lobby |
| `BuildClient`, `StretchClient`, `BuildStretch`, `BuildConfig` | Encaixe no lugar iluminado e caixa amarela que limita o esticar |
| `CombatServer`, `MineServer`, `MineBlast` | O bot leva tiro, tem papel de atacante e aciona a mina |
| `BodyPoser`, `CombatClient`, `SoundClient` | Desenham e dão som ao bot como a um jogador |
| `LoadingScreen` (`ReplicatedFirst`) | Espera a base do tutorial ficar pronta antes de abrir a tela (até 8 s) |
| `SaveGuiController` | Aviso `YOUR BASE ALSO SAVES BY ITSELF` para quem tem o automático |

Cópia dos scripts de antes da mudança: `ServerStorage/OldTemplates_Backup/Scripts_antes_D288` (34 cópias desligadas).

## Scripts mudados em D-388

- `BotBrain`: aviso entre bots, caça de 6 s, limite de 30 s, desvio de arame e mina (`guard`, `onPrints`) e torreta (`listen`). `MatchBots`: cenários (`PLANS`, `draw`). `BotWay`: `dangers`, `zones`, `insideBase`. `BotConfig`: `Scenarios` e números novos; Difícil 125 de vida e 1,5 de dano.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]] · [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
