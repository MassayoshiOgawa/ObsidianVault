---
tipo: design
status: ativo
verificacao: n/a (descrito pelo usuário em 2026-12-10; nada implementado)
criado: 2026-12-10
atualizado: 2026-12-10
resumo: Conceito, fluxo do jogador, recursos descritos e regras fixas do Base Invaders
tags: [roblox, design, base-invaders]
---
# Design do jogo · Base Invaders

> Nota de design do jogo principal. **Só registre aqui o que o usuário disse.** Onde estiver "a definir", pergunte; não invente. O jogo e tudo que o jogador vê são em inglês ([[12 - Boas Práticas/Idioma dos Jogos (Tudo em Inglês)]]). Cada recurso abaixo tem uma ideia correspondente em [[14 - Projetos/Base Invaders/Ideias/Ideias]].

## Conceito (nas palavras do usuário, resumido)
> Atualizado em 2026-12-10 (mudança de planos, D-006). O conceito anterior está no fim desta nota, como registro.

Um jogo de **invasão de bases com matchmaking**.
- Os jogadores **clicam para jogar**. Se quiserem, formam a própria **party** antes.
- Quando estão prontos, começam a **procurar partida** (matchmaking) até achar alguém que está **hospedando uma base**.
- Cada jogador escolhe um dos dois papéis: **atacar uma base** ou **ser uma base para ser atacada**.
- Quem tem a base e quer defendê-la (se possível junto com um amigo ou outros jogadores) procura partida e é **pareado com outras pessoas que querem atacar a base dele**.
- Premissa em uma frase: construa e defenda uma base, ou entre numa partida para invadir a base de outro jogador.

## Sensação que o usuário quer
Entrar em um lugar sabendo que **pode haver alguém mirando na porta** por onde você entra: é preciso **tomar cuidado para não morrer**, **olhar os cantos**. Tensão de invasão tática, com jogo dinâmico.

## Recursos descritos
| Recurso | O que o usuário disse | Ideia |
|---|---|---|
| ~~Spawn central e bases ao redor~~ | **Descartado** (mudança de planos) | I-001 ❌ |
| Matchmaking | Clicar para jogar, procurar partida até achar alguém hospedando uma base | I-010 |
| Papéis: defender ou atacar | Escolher atacar uma base ou ser a base atacada; o defensor é pareado com atacantes | I-011 |
| Construção da própria base | Vários tipos de construção e **vários blocos** | I-002 |
| Armadilhas e armas defensivas | **Armadilhas** e **armas que defendem** a base | I-003 |
| Invasão e defesa | Cada jogador invade bases alheias e defende a própria | I-004 |
| Granadas e flashbang | Flashbang, granadas "e coisas do gênero", para deixar o jogo mais dinâmico | I-005 |
| Party | Time com um amigo ou com um jogador aleatório do servidor: **chama para a party** e, depois disso, **entram juntos na base**. No novo plano, a party é formada antes de buscar partida; vale também para quem defende | I-006 |
| Saque dentro das bases | Vasculhar a base para **coletar ou roubar algo específico**, valioso ou outra coisa. **Não definido** | I-007 |
| Grade de construção 4x4 | Será pedida pelo usuário depois (D-002) | I-008 |
| Bloco de luz e escuridão | Bloco de luz (lâmpada) que atacantes e defensores podem destruir a tiros, deixando tudo escuro | I-012 |
| Óculos de visão noturna | Necessário no escuro; será adicionado mais para a frente | I-013 |
| Classes e habilidades | Cada jogador tem **uma habilidade só** na partida. Exemplos: câmera que o vê é apagada em 1 s; drone controlável por alguns segundos; flashbang (desde 2026-12-11) | I-014, I-015, I-016, I-023 |
| Formatos de bloco | No modo de construção, ferramentas para mudar o formato do bloco: slab, rampa, escada, treliça e outros (a discutir) | I-017 |
| Porta funcional | Modelo de porta 4x8 preparado; o sistema (dobradiça, maçaneta, animação) será programado depois | I-018 |
| Salvar e carregar bases | O jogador poderá **salvar as bases** (construções e tudo que construiu) e **carregá-las em outros servidores**. Só anotado, sem implementação por enquanto | I-009 |

## Fluxo do jogador (explicado pelo usuário em 2026-12-11, D-039)
1. **Lobby = uma tela**, não um mapa: o jogador **não anda**. Nela está o botão de **matchmaking**, com duas escolhas: **atacar bases** ou **hostear uma base para ser atacada**.
2. **Para ter uma base:** o jogador entra no **mapa que estamos construindo (a base dele)**, **constrói** e **salva**.
3. **Teste de validação:** antes de poder hostear, ele **nasce no spawn, entra na própria base e chega a um ponto específico dentro de um tempo limite** (ponto e tempo: a definir, P-015). Serve para provar que a base é **possível e justa**.
4. **Passou no teste:** pode **hostear** a base para ser atacada.
5. **Ataque:** os atacantes entram na base de outro jogador para **roubar ou pegar algo** de dentro (o quê: não decidido, P-004).
Notas: o lobby como tela contraria o item antigo "mapa do lobby" do roteiro (marcado como cancelado). Detalhes técnicos de places: D-013 (base e ataque no mesmo place; lobby à parte).

## Em aberto (o usuário ainda não definiu)
- **O que os jogadores procuram nas bases** e qual a recompensa (valioso? outra coisa?). Será decidido depois ([[14 - Projetos/Base Invaders/03 - Decisões]], P-004).
- Progressão, moedas, itens e monetização: a definir. Ver [[09 - Economia e Monetização/_Índice]].
- Tamanho das partidas e das parties, quantos atacantes por base, duração da partida, o que acontece ao morrer, quando o defensor constrói a base, o que cada lado ganha, se o estilo Tycoon continua: **não ditos** (o lobby existe, como tela: D-039). Quantas bases cada jogador pode salvar e o que entra no salvamento (armadilhas, armas): **não dito** (I-009). Perguntar antes de assumir.

## Regras fixas deste jogo
- **Blocos ancorados (D-008):** todos os blocos de construção têm que estar **ancorados** (`Anchored`).
- **Medidas de construção (D-007):** blocos em **múltiplos de 4**: bloco 4x4, porta 4x8 e por aí vai. Escala de referência: **Minecraft**. Unidade e demais medidas: não ditas (P-006).
- **R6 para todos os jogadores**, configurado no Studio (não por script): D-003.
- **Câmera (D-041, 2026-12-11):** no **ataque a uma base**, **todos em primeira pessoa e sem poder sair dela** (câmera travada, PC e celular). **Terceira pessoa só no modo de construção/preparação** da base. A construção atual (fantasma, ferramentas Build, Delete e Stretch) foi feita para o modo de preparação, então continua em terceira pessoa.
- Inglês em tudo que o jogador vê (regra geral do usuário).
- PC e celular: [[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]].
- Servidor decide dano e validações: [[12 - Boas Práticas/Segurança e Anti-Exploit]]. Em um jogo com invasão e roubo isso é central.
- **Base do jogador (2026-12-11, D-036 e D-038):** só a plataforma do próprio jogador existe no mapa; **começa na Small**; o tamanho (Small, Medium, Big) vem **por progressão** (Fase 9; por enquanto todos liberados para teste); **sem limite de blocos de construção**; **altura máxima, do topo da plataforma: Small 24, Medium 44, Big 56 studs**.
- **Quantidades (D-040):** só torreta, mina, porta e arame farpado têm quantidade limitada; blocos de construção são livres; o `BreakableBlock` será comprado com dinheiro.

## Marcos de produção
| Marco | Status |
|---|---|
| Conceito descrito pelo usuário | ✅ 2026-12-10 (detalhes ainda em aberto) |
| Primeira versão jogável | pendente |
| Teste com jogadores e lançamento | pendente. Ver [[11 - Teste e Publicação/Checklist de Lançamento]] |

## Conceito anterior (substituído em 2026-12-10, mantido como registro)
Mapa estilo **Tycoon**: jogadores nascem no meio do mapa, com **várias bases em volta**; cada um tomava uma **base vazia**, construía a própria base e invadia as dos outros enquanto defendia a sua. **Descartado** pelo usuário (I-001, D-006).

Relacionados: [[14 - Projetos/Base Invaders/00 - Visão Geral]] · [[14 - Projetos/Base Invaders/01 - Estado Atual]]
