---
tipo: sistema
status: implementado
verificacao: parcial (testado por mim no Play, PC, com o jogador e medições; visual, celular e o usuário ainda não)
criado: 2026-12-11
atualizado: 2026-12-17
resumo: Arame farpado (BarbedWireBlock): atravessável, lentidão de 70% e dano a cada 1 s dentro, defensor leva 25% (D-060)
tags: [roblox, sistema, arame-farpado, base-invaders]
---
# Sistema · Arame farpado · Base Invaders

Passo da Fase 2 do [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]]. Decisão: D-060. Item `BarbedWireBlock` (categoria Hostile, grade 1, `Oriented`, 4x4x1) do sistema de [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]].

## O que o usuário pediu (2026-12-11)
- Bloco **completamente atravessável**: **sem colisão alguma** com o jogador.
- Ao entrar em contato: **lentidão** e **dano a cada 1 s** enquanto estiver dentro.
- **Lentidão de 70%** (anda a 30% da velocidade); **5 de dano por segundo**.
- **Defensor e dono** levam **75% a menos** de dano (como na mina); a lentidão é igual para todos.
- Assim que entra, já **fica lento e leva o primeiro tique**; ao sair, a **velocidade volta ao normal na hora**.

## Como funciona
- **Modelo (D-070):** desde 2026-12-11 o molde é o **modelo 14 da Vitrine** (tela de alambrado militar escura, 60 peças; o antigo de 138 peças está em `ServerStorage/OldTemplates_Backup`). Como ele é fino, o item `BarbedWireBlock` em `BuildConfig` tem `Footprint = Vector3.new(4, 4, 1)`, e a caixa continua 4x4x1.
- As peças do molde (antes 138) têm `CanCollide = false` (mas continuam selecionáveis pelas ferramentas Delete e Move).
- `WireServer` (Script) roda a cada 0,1 s: para cada jogador vivo, vê se alguma parte do corpo está dentro da **caixa** (`BoxCenter` e `BoxSize`, já girada) de algum `BarbedWireBlock` em `PlacedItems`. Entrou: guarda a velocidade normal e põe `WalkSpeed x 0,3`; sai (ou morre): devolve a velocidade.
- Dano: `Humanoid:TakeDamage(5)`, o primeiro ao entrar e depois a cada 1 s (o intervalo vale também para quem entra e sai rápido, para não dar dano em dobro). Defensor (dono ou `Role = "Defender"`, via `MineBlast.isDefender`) leva x0,25.
- A caixa inteira vale, não só os fios: passar entre os fios também conta.
- Valores em `ReplicatedStorage/Build/WireConfig`.

## Testes (por mim, Play)
Atravessou o bloco andando (sem colisão) · velocidade 16 para 4,8 dentro e de volta a 16 ao sair, na hora · primeiro tique ao entrar (atacante 100 para 95) · 3 tiques em 2,2 s (dono: 1,25 por tique, atacante: 5) · console sem erros. A cura automática do Roblox soma alguns pontos nos números.

## Não dito (escolhas minhas, confirmar)
- O dano e a lentidão valem para **qualquer jogador**, inclusive o dono; só o dano do defensor é reduzido.
- A mina **não** destrói o arame (não pedido).
- Sem som, sem efeito visual ao ferir, sem aviso na tela.
- A lentidão mexe em `Humanoid.WalkSpeed`: quando houver correr (sprint) ou habilidades de velocidade, o arame precisa conversar com elas (guardar a base de cada jogador).
- Vários arames: vale o primeiro encontrado; não acumula lentidão.

## Pendências
Som e efeito ao ferir, efeito visual (faíscas, sangue), teste no celular, o que o arame faz com veículos ou habilidades de velocidade (Fases 3 e 8), se um arame deve poder ser cortado (ideia de ferramenta).

## Ajuste 2026-12-17 (D-217)

- Dano por tick de 5 para 12,5 (2,5x) só nos atacantes; o defensor segue com 1,25 por tick (multiplicador 0,1 em `WireConfig`). Feito, não testado no Play.
