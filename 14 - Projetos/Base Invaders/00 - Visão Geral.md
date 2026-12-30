---
tipo: projeto
status: em-desenvolvimento
verificacao: parcial
criado: 2026-12-10
atualizado: 2026-12-25
resumo: Apresentação do Base Invaders: o que é o jogo, links e convenções do projeto
tags: [roblox, projeto, base-invaders]
---
# Base Invaders: visão geral

> **Jogo novo e principal do usuário, para publicar de verdade no Roblox.** É um projeto **completamente novo**, em outro lugar (place), **sem relação** com os testes anteriores. A única coisa que pode vir dos testes é a ideia da **grade de construção 4x4**, que o usuário vai pedir para implementar depois (ver [[14 - Projetos/Base Invaders/03 - Decisões]], D-002). Os testes antigos estão arquivados em [[99 - Arquivo/Place2 (fase de testes)/00 - Visão Geral]] e **não valem** para este jogo.

## O que é
Jogo de **invasão de bases com matchmaking** (conceito atualizado em 2026-12-10, D-006). O jogador clica para jogar, sozinho ou em **party**, e escolhe **atacar uma base** ou **hospedar/defender uma base**. Quem defende (se possível com amigos) é pareado pelo matchmaking com outros jogadores que querem atacá-la. A base tem blocos, armadilhas e armas defensivas; há granadas e flashbang; os atacantes vasculham a base para **roubar o diamante** (D-087). O plano antigo (spawn central com bases em volta, estilo Tycoon) foi **descartado**. Detalhes e pontos em aberto: [[14 - Projetos/Base Invaders/04 - Design do Jogo]].

## Sistemas
Já no jogo (implementados ou em desenvolvimento): construção, salvar e carregar bases, lobby, pareamento, partida, armas, torreta, mina, porta, moedas e outros. Situação de cada um e dependências: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]].

## Onde continuar
- Estado, pendências e próximos passos: [[14 - Projetos/Base Invaders/01 - Estado Atual]]
- Como o lugar está organizado no Studio: [[14 - Projetos/Base Invaders/02 - Arquitetura]]
- Decisões já tomadas: [[14 - Projetos/Base Invaders/03 - Decisões]]
- Ideias do usuário: [[14 - Projetos/Base Invaders/Ideias/Ideias]]
- Design do jogo: [[14 - Projetos/Base Invaders/04 - Design do Jogo]]
- **Mapa do projeto (fases e próximo passo):** [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]]

## Informações do ambiente
| Item | Valor |
|---|---|
| Lugar no Studio | Publicado no Roblox: placeId `78887852201083` (lugar inicial; desde a D-269 é o Lobby, e as Ilhas ficam em `104096778273519`), universeId `10784126123` (**confirmado pelo usuário**, D-004). Nome interno no Studio: `Place2`. Em 2026-12-10 estava **sem nenhum script** |
| Interface e dispositivos | **Toda UI com `Size` só em Scale (nunca Offset), `UIAspectRatioConstraint` e `AnchorPoint` correto.** Desde a D-273 a constraint é o usuário que coloca; o Claude só lembra. O jogo é jogável em **celular e PC** e **todo sistema se adapta ao dispositivo** (`PreferredInput`). Reafirmado pelo usuário em 2026-12-10 (D-017) |
| Rig dos personagens | **R6 para todos os jogadores**, configurado no Studio pelo usuário, não por script (D-003). Ativado em Game Settings em 2026-12-10 |
| Estrutura de places | Base e ataque no **mesmo place**, em modos diferentes; o lobby é um place à parte (D-013) |
| Controle de versão (Rojo/Git) | Nenhum conhecido. O Vault **não guarda cópia do jogo nem do código**: o usuário cuida da cópia do jogo no computador local e na nuvem do Roblox (dito em 2026-12-11); não se preocupe com isso |

## Continuar de onde parou
Resumo das últimas conversas, para um chat novo: [[14 - Projetos/Base Invaders/Handoff/Handoff]] (regras: [[00 - Guias/09 - Protocolo de Handoff]]).

## Consulta rápida do código
Para saber **o que cada script, remoto, pasta ou mecânica faz**: [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]]. **Regra do usuário (2026-12-11): toda arquitetura, sistema e mecânica deve estar registrada no Vault**; ao criar ou mudar algo, atualizar o mapa e a nota do sistema no mesmo dia.

## Convenções do projeto
Regras gerais do usuário (inglês, PC e celular, UI responsiva, servidor decide, configs em ModuleScript): [[00 - Guias/01 - Onboarding de IA]] e [[00 - Guias/07 - Convenções de Código]].
