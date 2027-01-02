---
tipo: índice
status: ativo
verificacao: n/a
criado: 2026-12-27
atualizado: 2027-01-01
resumo: Parte de _Índice dos Sistemas: Planejado (ainda não implementado; vindo das ideias)
tags: [roblox, sistemas, índice, base-invaders]
---
# _Índice dos Sistemas - Planejado

Parte de [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]] (separada em 2026-12-27 para a nota principal não passar de 16 KB).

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


## Sistemas prontos em 2026-12-30 (a tabela principal está no limite de tamanho)
- [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Skins dos Times (Partida)]]: Na partida todo atacante é o personagem vermelho e todo defensor o azul (D-315)
- [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Imagens dos Itens de Robux]]: 10 imagens redondas na Vitrine para o usuário fotografar e usar nos itens de Robux (D-317)
- [[14 - Projetos/Base Invaders/Sistemas/HUD e Partida/Sistema - Tela de Versus]]: Tela defensores x atacantes antes da partida
- [[14 - Projetos/Base Invaders/Sistemas/Itens e Combate/Sistema - Indicador de Dano]]: Meia-lua vermelha com ponta em volta da mira, uma por fonte de dano (D-316)
- [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Ordem dos Saves]]: Setas que mudam o save de lugar na lista, sem copiar a base (D-313)
- [[14 - Projetos/Base Invaders/Sistemas/Construção/Vitrine - Almofadas e Sons do Loadout]]: Catálogo numerado: 10 almofadas, 5 sons de tecido e 15 sons do Loadout para o usuário escolher
- [[14 - Projetos/Base Invaders/Sistemas/Lobby/Sistema - Loadout]]: Escolha de rifle e pistola no lobby (maletas vistas de cima, arrastar para equipar) e como a escolha chega à partida
- [[14 - Projetos/Base Invaders/Sistemas/Lobby/Sistema - Menu no Lobby (SETTINGS)]]: Botão SETTINGS do lobby (era RANKED): menu da base com SHOP e AJUSTES, fundo escuro, o que é cópia da partida e o que muda
- [[14 - Projetos/Base Invaders/Sistemas/Lobby/Sistema - Fundo do Lobby]]: Câmera girando em volta de uma base de exibição atrás da tela do lobby
- [[14 - Projetos/Base Invaders/Sistemas/Combate/Combate - Armas em Teste (D-339)]]: As 8 armas novas da Vitrine: números, mecânicas, como pegar, como aprovar e o que o motor de armas ganhou
- [[14 - Projetos/Base Invaders/Sistemas/Combate/Combate - Modelar Arma Detalhada (Guia)]]: Padrão obrigatório de modelo de arma: o nível de detalhe das duas FAMAS (lisa, redonda, polida) e a técnica passo a passo com peças do Roblox
