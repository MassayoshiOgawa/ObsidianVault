---
tipo: índice
status: ativo
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-12
resumo: Lista dos sistemas do Base Invaders, seus status e dependências
tags: [roblox, sistemas, índice, base-invaders]
---
# Índice dos sistemas · Base Invaders

Registro de **todos** os sistemas do projeto. Regras para adicionar: [[00 - Guias/04 - Como Adicionar um Sistema]].

## Sistemas
| Sistema | Status | Verificação | Resumo |
|---|---|---|---|
| [[14 - Projetos/Base Invaders/Sistemas/Sistema - Construção|Construção]] | implementado (2026-12-10) | parcial (PC testado por mim; celular e usuário pendentes) | Interface por categorias, fantasma, grade própria por item, validação no servidor |
| [[14 - Projetos/Base Invaders/Sistemas/Sistema - Porta|Porta]] | implementado (2026-12-11) | parcial (testado por mim no PC com teclado real; usuário e celular pendentes) | Abrir/fechar e trancar/destrancar por prompt, giro para um lado só, tranca por lado, luz da trava (D-055) |
| [[14 - Projetos/Base Invaders/Sistemas/Sistema - Mina|Mina]] | implementado (2026-12-11) | parcial (testado por mim no Play; usuário, visual e celular pendentes) | Explode ao pisar, raio 18, dano 50 linear com raycast, quebra vidro, defensor leva 25% (D-059) |
| [[14 - Projetos/Base Invaders/Sistemas/Sistema - Arame Farpado|Arame farpado]] | implementado (2026-12-11) | parcial (testado por mim no Play; usuário, visual e celular pendentes) | Atravessável; lentidão de 70% e 5 de dano por segundo dentro; defensor leva 25% (D-060) |
| [[14 - Projetos/Base Invaders/Sistemas/Sistema - Torreta|Torreta]] | implementado (2026-12-11) | parcial (testado por mim no Play; usuário, visual e celular pendentes) | Gira 360° em 7 s, trava no atacante, 1,5 s e rajada de 34 por segundo (D-061) |
| [[14 - Projetos/Base Invaders/Sistemas/Sistema - Escuridão e Luz|Escuridão e luz]] | implementado (2026-12-11) | parcial (testado por mim no Play; usuário, visual e celular pendentes) | Lâmpada 2x1x2 destruída por tiro e mina (D-062); botão Dia/Noite removido (D-065) |
| [[14 - Projetos/Base Invaders/Sistemas/Construção - Interface|Interface das ferramentas]] | implementado (2026-12-11) | parcial (testado por mim no Play; visual e celular com o usuário) | Painel com miniaturas 3D, barra de ferramentas própria e aviso (D-068) |
| [[14 - Projetos/Base Invaders/Sistemas/Vitrine - Modelos Candidatos|Modelos candidatos]] | implementado (2026-12-11) | parcial (z-fighting 0; o usuário escolhe) | 75 modelos na Vitrine: 15 portas, torretas, minas, arames e lâmpadas |
| [[14 - Projetos/Base Invaders/Sistemas/Sistema - Armas|Armas e primeira pessoa]] | em desenvolvimento (2026-12-11) | parcial (testado no Play com boneco) | Pistola e rifle, tiro automático, 100 de vida sem regeneração |
| [[14 - Projetos/Base Invaders/Sistemas/Sistema - Mapa Ilha Flutuante|Mapa - Ilha Flutuante]] | implementado (2026-12-10) | parcial (testado por mim no PC; o usuário ainda não viu; celular não testado) | Cenário: ilha flutuante de blocos com montanhas e 13 ilhas menores, gerada por ferramenta de edição |
| [[14 - Projetos/Base Invaders/Sistemas/Sistema - Árvores|Árvores]] | implementado (2026-12-10) | parcial (medidas e captura por mim; usuário vai avaliar) | 10 árvores de blocos (15 a 45 studs, largura 20 a 60, sem raízes), na margem norte da ilha; cor das folhas sorteada por script |
| [[14 - Projetos/Base Invaders/Sistemas/Sistema - Arbustos|Arbustos]] | implementado (2026-12-11) | parcial (medidas e capturas por mim; usuário vai avaliar) | 5 modelos de arbusto de blocos (`Workspace/Bushes`, na vitrine) e 90 espalhados pela ilha (`Workspace/BushesAroundMap`); cor da flor sorteada por script (6 cores) |
| [[14 - Projetos/Base Invaders/Sistemas/Vitrine de Modelos|Vitrine de Modelos]] | implementado (2026-12-11) | parcial (vista por captura; usuário vai avaliar) | Bloco no Workspace onde o Claude coloca tudo o que cria a pedido do usuário (D-034) |
| [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código|Mapa de Código]] | ativo (2026-12-11) | lido do Studio | **Consulta:** todo script, remoto, pasta e tag do projeto, com a nota de cada um |
| [[14 - Projetos/Base Invaders/Sistemas/Sistema - Salvar e Carregar Bases\|Salvar e Carregar Bases]] | implementado (2026-12-12) |  | Salvar e carregar bases (Fase 5): 5 saves por jogador com nome e cor, autosave, DataStore, janela SAVES, portas fechadas e armas recarregadas ao carregar |
| [[14 - Projetos/Base Invaders/Sistemas/Sistema - Lobby (Tela Inicial)\|Lobby (Tela Inicial)]] | implementado (2026-12-12) |  | Tela do lobby (só interface, sem funções): ATTACK, BUILD BASE, LOADOUT, RANKED, painel da party, lista de jogadores, barra de status; copiada da imagem de referência; hover, intro e layout de celular com abas |
| [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código - Lobby\|Mapa de Código - Lobby]] | ativo (2026-12-12) |  | Scripts e objetos do place do lobby (placeId 104096778273519): LobbyGui, LobbyBackground, LobbyUIConfig, LobbyUIController |

## Planejado (ainda não implementado; vindo das ideias)
Os sistemas abaixo saem das ideias do usuário; nenhum foi pedido ainda. Criar a nota de sistema só quando for implementar ([[00 - Guias/04 - Como Adicionar um Sistema]]).
- Matchmaking e party (I-010, I-006), papéis de atacante e defensor (I-011), ~~construção e blocos (I-002)~~ (implementado, ver tabela acima; falta remover bloco e formatos I-017), armadilhas e armas defensivas (I-003), invasão e defesa (I-004), granadas e flashbang (I-005), party (I-006), saque (I-007), salvar e carregar bases entre servidores (I-009), bloco de luz (I-012), óculos de visão noturna (I-013), classes e habilidades (I-014 a I-016), formatos de bloco (I-017), porta (I-018; modelo pronto, sem script).
- ~~Grade de construção 4x4~~ (2026-12-10): feita dentro do sistema de construção, com grade própria por item (D-014, D-018). A nota antiga dos testes continua só como referência: [[99 - Arquivo/Place2 (fase de testes)/01 - Estado Atual|arquivo]].

## Dependências
| Sistema | Depende de (dura) | Depende de (opcional) | Usado por |
|---|---|---|---|
| Construção | Input Action System, modelos em `Templates` | (nenhuma) | (porta, mina, arame e torreta, quando tiverem script) |
| Mapa - Ilha Flutuante | (nenhuma) | (nenhuma) | Construção (o chão onde se constrói; topo em y = 1) |
| Árvores | (nenhuma) | (nenhuma) | Mapa - Ilha Flutuante (quando forem colocadas) |
| Arbustos | (nenhuma) | (nenhuma) | Mapa - Ilha Flutuante (quando forem espalhados) |
| Vitrine de Modelos | (nenhuma) | (nenhuma) | Arbustos e todo modelo novo (ficam em cima dela) |
