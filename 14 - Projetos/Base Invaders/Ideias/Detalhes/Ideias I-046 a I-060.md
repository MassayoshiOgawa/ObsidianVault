---
tipo: ideias-detalhes
status: ativo
verificacao: n/a
criado: 2026-12-11
atualizado: 2026-12-25
resumo: Texto completo das ideias I-046 a I-060 do Base Invaders (tabela de campos de cada uma)
tags: [roblox, ideias, base-invaders]
---
# Ideias I-046 a I-060 · detalhes · Base Invaders

Resumo de todas as ideias (ID, título, status): [[14 - Projetos/Base Invaders/Ideias/Ideias]]. **Nunca apague uma ideia**; mude o status na tabela-resumo **e** aqui.

### I-046 · Arsenal customizável: várias armas, equipamentos e loadouts
| Campo | Valor |
|---|---|
| Status | 💡 ideia (futuro) |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | |
| Relacionada a | D-071, I-036, I-044 |

**Descrição:** Futuramente haverá **vários tipos de arma, equipamentos, loadouts e um arsenal customizável**. Por enquanto só **pistola e rifle**, para testar animações, tiros e o resto (D-071).

**Notas:** 2026-12-11: dito pelo usuário. **Não dito:** como se desbloqueia ou compra, quantas armas por loadout, se há acessórios nas armas, onde se escolhe o loadout (lobby?).

### I-047 · Animações de saque das armas como no CS2
| Campo | Valor |
|---|---|
| Status | ❌ descartada |
| Origem | usuário |
| Registrada | 2026-12-11 |
| Concluída | |
| Relacionada a | D-074, I-046 |

**Descrição:** As animações de **saque (equipar a arma)** devem imitar as do CS2: a **pistola** com a animação de saque da **Desert Eagle** e o **rifle** com a animação de saque do **AK-47**. Hoje o saque é uma animação simples feita por código (a arma sobe de baixo).

**Notas:** 2026-12-11: dito pelo usuário. "Saque" aqui é **equipar**, não atirar. **Não dito:** se vale também para recarga e inspeção, e como obter os modelos e animações (feitos por mim por código, ou animação autoral com a ferramenta de animação). Referência apenas visual: não copiar modelos ou arquivos do CS2. 2026-12-15: Descartada. Pedido do usuário em 2026-12-15.

### I-048 · Ao entrar, carregar o último save em uso
| Campo | Valor |
|---|---|
| Status | ✅ feita |
| Origem | usuário |
| Registrada | 2026-12-12 |
| Concluída | 2026-12-15 |
| Relacionada a | Sistema - Salvar e Carregar Bases |

**Descrição:** Ao entrar no jogo, a base volta sozinha com o último save que o jogador estava usando, em vez de começar com a plataforma vazia.

**Notas:** 2026-12-12: 2026-12-12: o usuário achou a ideia interessante e pediu para anotar como ideia, para olharmos depois. **Atenção:** eu já tinha implementado isso como escolha minha na Fase 5 (D-082), antes de ele pedir para só anotar; hoje o jogo carrega o último save em uso ao entrar. **Não dito:** se ele quer manter assim, ou perguntar ao entrar (Continuar ou Começar uma nova), ou só carregar quando o jogador pedir. Decidir na próxima conversa; se ele não quiser, é só desligar a carga automática no `SaveServer` (a chamada a `loadSlot` em `onPlayer`). 2026-12-12: 2026-12-12: o usuário decidiu manter ligado por enquanto (está implementado); a pergunta P-022 segue aberta para decidir melhor depois 2026-12-15: Confirmado pelo usuário em 2026-12-15. Carrega o último save ao entrar (D-081 em diante); P-022 segue aberta.

### I-049 · Game pass para aumentar a party de 4 para 6 jogadores
| Campo | Valor |
|---|---|
| Status | ⏸️ adiada (D-268) |
| Origem | usuário |
| Registrada | 2026-12-12 |
| Concluída | |
| Relacionada a | 05 - Mapa do Projeto |

**Descrição:** Uma game pass que aumenta o tamanho da party de 4 (padrão) para 6 jogadores. Com a game pass nos dois lados, o servidor privado chega a 12 jogadores (6 defensores e 6 atacantes).

**Notas:** 2026-12-12: 2026-12-12: dito pelo usuário; para salvar como ideia, não é para implementar agora. **Não dito:** preço, se vale só para quem compra ou para a party inteira dele, se o líder precisa ter a game pass, e como o limite de itens da base se comporta com 6 construtores (decidido: continua o da base). 2026-12-25: 2026-12-25: usuário adiou até a base ser maior; sistema guardado e desligado.

### I-050 · Modo ranqueado
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-12 |
| Concluída | |
| Relacionada a | 05 - Mapa do Projeto |

**Descrição:** O jogo terá um modo ranqueado (competitivo, com ranking).

**Notas:** 2026-12-12: 2026-12-12: dito pelo usuário, só para anotar. **Não dito:** como se calcula o ranking, temporadas, recompensas, se há divisões.

### I-051 · Apostar moedas do jogo nas partidas
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-12 |
| Concluída | |
| Relacionada a | Fase 9 · Economia e progressão |

**Descrição:** Os jogadores podem apostar dinheiro do jogo (moedas, não dinheiro real) nas partidas. Exemplo: cada atacante aposta 150 moedas e cada defensor também; quem ganha divide o total igualmente entre os vencedores.

**Notas:** 2026-12-12: 2026-12-12: dito pelo usuário, só moeda do jogo. **Não dito:** valor mínimo e máximo, se é obrigatório ou opcional, o que acontece se os times tiverem tamanhos diferentes, se vale no ranqueado, e como evitar abuso (combinar derrota entre amigos).

### I-052 · Passiva de defensor: pegar o diamante dropado
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-12 |
| Concluída | |
| Relacionada a | Fase 8 · Classes e habilidades |

**Descrição:** Uma perk ou passiva em que o defensor pode pegar e ficar com o diamante, mas só o que foi dropado (um atacante o roubou e morreu), nunca o que está posicionado na base.

**Notas:** 2026-12-12: 2026-12-12: dito pelo usuário como ideia de habilidade. Por padrão, só os atacantes pegam o diamante dropado. **Não dito:** o que o defensor faz com o diamante (devolve à base, carrega até onde), e como a passiva é ativada.

### I-053 · Habilidades e passivas exclusivas de defensores e de atacantes
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-12 |
| Concluída | |
| Relacionada a | Fase 8 · Classes e habilidades |

**Descrição:** Haverá habilidades e passivas só para defensores e só para atacantes, cada lado com as suas.

**Notas:** 2026-12-12: 2026-12-12: dito pelo usuário, para registrar. Combina com as classes da Fase 8. **Não dito:** quais habilidades, como se obtêm e se trocam.

### I-054 · Carregar o diamante deixa o atacante mais lento
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-12 |
| Concluída | |
| Relacionada a | 05 - Mapa do Projeto |

**Descrição:** Uma opção de equilíbrio: quem carrega o diamante anda mais devagar.

**Notas:** 2026-12-12: 2026-12-12: hoje decidido que NÃO fica mais lento. Só anotado como possibilidade para ajustar o equilíbrio. **Não dito:** quanto mais lento.

### I-055 · Riquezas extras na base (baús de recursos), estilo Clash of Clans
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-12 |
| Concluída | |
| Relacionada a | Fase 9 · Economia e progressão |

**Descrição:** Os defensores colocam na base outros itens de valor, como baús de riqueza, além do diamante. Como no Clash of Clans, a base mostra seus recursos e o defensor precisa protegê-los de serem roubados ou destruídos. O diamante é o mais precioso; os outros valem menos.

**Notas:** 2026-12-12: 2026-12-12: dito pelo usuário como hipótese. **Não dito:** quantos baús, quanto valem, o que o atacante ganha ao roubar ou destruir, se contam no limite de itens da base, e se roubar só os baús já vale a vitória (hoje a vitória é só o diamante, D-087). 2026-12-12: 2026-12-12: o usuário decidiu deixar só como conceito para mais tarde; as 3 perguntas ficam sem resposta de propósito

### I-056 · Ferramenta para trocar a cor dos objetos
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-12 |
| Concluída | |
| Relacionada a | 05 - Mapa do Projeto |

**Descrição:** Uma ferramenta (tool) que muda a cor dos objetos e dos materiais construídos, incluindo variações do diamante.

**Notas:** 2026-12-12: 2026-12-12: só conceito, não fazer agora. Relacionada com as skins do diamante (D-087) e com a cor e material dos itens (I-021). **Não dito:** quais itens aceitam cor, paleta, custo e se é por moeda do jogo.

### I-057 · Tela de loading (tela inicial do lobby)
| Campo | Valor |
|---|---|
| Status | Em andamento: a tela aparece na viagem lobby-base com transição suave (D-103) |
| Origem | usuário |
| Registrada | 2026-12-12 |
| Concluída | |
| Relacionada a | D-093, D-094 |

**Descrição:** O usuário quer criar uma tela de loading, a tela inicial do lobby (a primeira que o jogador vê ao entrar).

**Notas:** 2026-12-12: Não dito: o visual (copiar de imagem?), o que ela mostra (barra, dicas, logo), quando some, se também aparece na viagem lobby para partida. Perguntar só na hora de implementar.

### I-058 · Ícone verde de amigo na lista ONLINE
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-12 |
| Concluída | |
| Relacionada a | D-093 |

**Descrição:** Na aba ONLINE (jogadores do servidor do lobby), quando um jogador for amigo de quem olha, aparece um pequeno ícone verde de amigo ao lado do nome, para localizá-lo mais fácil.

**Notas:** 2026-12-12: Não dito: se amigos sobem para o topo da lista; formato exato do ícone.

### I-059 · Convidar no celular: tocar no jogador abre o botão CONVIDAR
| Campo | Valor |
|---|---|
| Status | ❌ descartada |
| Origem | usuário |
| Registrada | 2026-12-12 |
| Concluída | |
| Relacionada a | D-097, D-098, I-058 |

**Descrição:** No celular, na aba ONLINE, para convidar alguém o jogador toca na linha do jogador desejado. Um botão escrito CONVIDAR (texto do jogo em inglês: INVITE) aparece cobrindo toda a linha, isto é, a interface que mostra o nome do jogador. Se o jogador não tocar em CONVIDAR em 2 segundos, o botão some e a linha volta ao normal. Com animações e transições (entrada e saída do botão).

**Notas:** 2026-12-12: Não dito: se vale também no PC (hoje há um INVITE fixo em cada linha); de que lado o botão entra; se tocar em outra linha troca o botão; o que acontece ao convidar (depende da party, Fase 6). 2026-12-15: Descartada. Pedido do usuário em 2026-12-15.

### I-060 · Reconectar à base ou partida anterior
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-12 |
| Concluída | |
| Relacionada a | D-084, D-101, D-107 |

**Descrição:** Se um jogador (membro ou o próprio líder) sair ou cair durante a construção, quem está na base pode convidá-lo de volta para reconectar. Se o dono da base cair, ao voltar ao servidor de construção ele volta a ser o dono. Quando o jogador sair de uma partida ou desconectar e entrar de novo no lobby, aparece um pop-up perguntando se quer se juntar à experiência anterior.

**Notas:** 2026-12-12: Não dito: por quanto tempo a base espera o dono; se vale para ataque e defesa também; quem pode convidar de volta; o texto do pop-up. Por enquanto vale a opção A (todos voltam juntos).
