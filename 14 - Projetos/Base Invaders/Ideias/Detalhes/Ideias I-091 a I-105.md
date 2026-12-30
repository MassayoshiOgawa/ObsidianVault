---
tipo: ideias-detalhes
status: ativo
verificacao: n/a
criado: 2026-12-14
atualizado: 2026-12-22
resumo: Texto completo das ideias I-091 a I-105 do Base Invaders (tabela de campos de cada uma)
tags: [roblox, ideias, base-invaders]
---
# Ideias I-091 a I-105 · detalhes · Base Invaders

Resumo de todas as ideias (ID, título, status): [[14 - Projetos/Base Invaders/Ideias/Ideias]]. **Nunca apague uma ideia**; mude o status na tabela-resumo **e** aqui.

### I-091 · Estado da porta (trancada/aberta) entra no save; Start Test e partida carregam o save
| Campo | Valor |
|---|---|
| Status | ✅ feita (D-189) |
| Origem | usuário |
| Registrada | 2026-12-14 |
| Concluída | 2026-12-15 |
| Relacionada a | D-184 |

**Descrição:** Data: 2026-12-14. **Usuário disse:** na construção, se ele posiciona uma porta e a **tranca**, ela fica trancada; ao **salvar**, o save guarda a porta trancada (ou aberta, vale também para porta aberta). Ao apertar **Start Test**, a base **volta ao padrão do save**: se ele salvou com a porta trancada, mexeu no mapa e destrancou, o Start Test a deixa trancada de novo. Ao **iniciar uma partida**, o save do mapa também é carregado, com o mesmo efeito.
**Só como ideia (o usuário disse "anote como ideia"):** não implementei. Hoje o campo `state` do formato do save é reservado (portas fechadas ao carregar).
**Junto com a ideia, o usuário mandou desligar o save automático** (feito agora, D-184: nenhuma gravação automática; o save só muda quando ele aperta SAVE). Isso é a base para a ideia funcionar: sem autosave, o save fica exatamente como o jogador deixou.
**Não dito (perguntar só na hora de implementar):** o Start Test e a partida carregam o save **de verdade** (DataStore, com o save em uso) ou um instantâneo da base tirado ao começar?; e se o jogador nunca criou um save (nada para carregar)?; o que acontece com mudanças feitas depois do último save quando começa o teste (são perdidas)?; quais itens além da porta guardam estado (mina armada, torreta, fio, lâmpada)?; a porta salva trancada vale "trancada do lado de quem"? (a regra de destrancar só do mesmo lado, da nota da porta).

**Notas:** 2026-12-14: Sistema - Salvar e Carregar Bases; Sistema - Porta

### I-092 · Mudar o estilo da UI de todo o jogo e de todos os lugares para um estilo mais retrô
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-15 |
| Concluída | |
| Relacionada a | D-069 |

**Descrição:** Usuário pediu (2026-12-15) para anotar como ideia: trocar o estilo da interface de todo o jogo e de todos os lugares (Lobby e Invasores da Base) por um estilo mais retrô.

**Notas:** 2026-12-15: Não dito: o que é retrô aqui (referências), paleta, fontes, quando fazer. Conflita com o estilo atual aprovado (D-069: cantos retos, grafite e amarelo); perguntar só ao implementar.

### I-093 · Estilo de UI Frutiger Aero para o jogo
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-15 |
| Concluída | |
| Relacionada a | D-069 |

**Descrição:** Usuário pediu (2026-12-15) para anotar como ideia: deixar o estilo da interface do jogo como Frutiger Aero.

**Notas:** 2026-12-15: Não dito: onde aplicar (tudo ou só partes), referências, relação com a ideia do estilo retrô (são estilos opostos, o usuário decide qual). Só anotar.

### I-094 · Base dividida por barreira invisível no teste, com duas entradas e diamante no meio
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-16 |
| Concluída | |
| Relacionada a | I-050, P-007 |

**Descrição:** Usuário disse (2026-12-16): quando houver modo ranqueado, ou em algum momento do jogo, a validação do teste vai precisar que a base seja dividida no meio por uma barreira invisível durante o teste, e a base terá que ter 2 entradas: o jogador entra pela frente, pega o diamante, e entra por trás e pega o diamante. O diamante fica no meio da base para poder ser pego pelos dois lados.

**Notas:** 2026-12-16: Não dito: se vale só no ranqueado ou em toda partida, onde fica a barreira, quantas vezes pegar o diamante, se a barreira some depois do teste. Só anotar.

### I-095 · Recarga e pose vistas pelos outros iguais às do próprio jogador
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-16 |
| Concluída | |
| Relacionada a | P-026, D-174 |

**Descrição:** Usuário disse (2026-12-16): a animação que o jogador faz (principalmente a recarga) deve ser a mesma, ou aproximada, que os outros jogadores veem. Hoje só a mão esquerda baixa para os outros.

**Notas:** 2026-12-16: Junto, o usuário notou que quem vê o jogador não enxerga a arma na mão dele (rifle ou pistola): a investigar com 2 jogadores.

### I-096 · Lojas que vendem blocos ou utilidades
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-16 |
| Concluída | |
| Relacionada a | I-096 |

**Descrição:** Pedido do usuário (2026-12-16): lojas no jogo que vendem blocos de construção ou utilidades. Vem depois do sistema de economia (moedas), que prepara o terreno para a loja.

**Notas:** 2026-12-16: Não dito: onde ficam as lojas, o que vende cada uma, preços, se é no lobby ou no jogo principal.

### I-097 · Câmeras de vigilância com mesa de monitores
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-16 |
| Concluída | |
| Relacionada a |  |

**Descrição:** Pedido do usuário (2026-12-16): posicionar câmeras na base e uma mesa com monitores; ao acessar a mesa o jogador vê as câmeras e troca entre elas com setinhas laterais (UI).

**Notas:** 2026-12-16: Não dito: quem usa (defensor, atacante, ambos), quantas câmeras, se o jogador fica parado ao usar, custo, se entra na validação da base e no salvamento.

### I-098 · Amigos do Roblox não caem um contra o outro no matchmaking
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-16 |
| Concluída | |
| Relacionada a |  |

**Descrição:** Pedido do usuário (2026-12-16): no matchmaking, jogadores que são amigos no Roblox não podem ser sorteados um contra o outro (por exemplo, o atacante não cai na base de um amigo).

**Notas:** 2026-12-16: Não dito: se vale também para amigos de amigos, o que acontece se só houver a base de um amigo na fila, se a regra vale para party e para defensores convidados.

### I-099 · Torretas e minas com vida, destruídas a tiro
| Campo | Valor |
|---|---|
| Status | ✅ feita (D-205, D-206) |
| Origem | usuário |
| Registrada | 2026-12-17 |
| Concluída | 2026-12-17 |
| Relacionada a | I-034, I-035, I-032 |

**Descrição:** O usuário quer que se possa atirar nos blocos de construção (executáveis/destrutíveis), e que torretas e minas passem a ter vida: cada tiro da arma tira vida até serem destruídas.

**Notas:** 2026-12-17: Não dito: quanto de vida cada um, dano por arma, se atacante e defensor podem atirar, efeito ao destruir, se a mina explode ao ser destruída, se há reparo.

### I-100 · Passiva que permite desativar landmines
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-17 |
| Concluída | |
| Relacionada a | I-099 |

**Descrição:** Futuramente, só quem tiver uma passiva poderá desativar landmines pelo prompt. Por enquanto todos os jogadores podem (D-205).

**Notas:** 2026-12-17: Não dito: qual passiva, custo, como se obtém.

### I-101 · Personalização de botões no celular e teclas no PC (aba nos Settings)
| Campo | Valor |
|---|---|
| Status | 🟡 celular feito (D-245); teclas do PC planejadas |
| Origem | usuário |
| Registrada | 2026-12-17 |
| Concluída | |
| Relacionada a |  |

**Descrição:** Pedido do usuário (2026-12-17), a fazer como próximo passo. No Settings, uma aba que muda conforme a plataforma: no PC só define teclas (keybinds); no celular o jogador arrasta os botões da tela para onde quiser e dimensiona. Dois formatos de botão: circular (só aumenta e diminui, mantendo proporção, mais a posição) e retangular (dimensiona na horizontal e na vertical, mais a posição). Clicar no botão mostra quadradinhos nos cantos para escalar; segurar no meio arrasta. Categorias: Construção (botões que aparecem ao construir, como rotate) e Combate (botões da arma etc.). Botão Redefinir para o padrão.

**Notas:** 2026-12-17: Não dito: onde salvar a configuração (DataStore por jogador, sugerido); limite de tamanho mínimo e máximo; se a categoria Combate inclui pulo e movimento.

**Detalhes ditados de novo (2026-12-17, usuário):**
- O botão de edição não aparece hoje no celular: deve haver um botão nos Settings para entrar no modo de edição dos botões (tamanho e posição).
- O jogador escolhe a forma de cada botão: círculo (só tamanho e posição) ou quadrado/retângulo (largura, altura e posição).
- No modo de edição o fundo escurece (preto com cerca de 60% de transparência).
- Há um controle visual tipo "range" (slider) para aumentar e diminuir o tamanho do botão. Ao clicar num botão aparecem quadradinhos nos 4 cantos: segurar e arrastar escala; segurar no centro/parte interna arrasta o botão.
- O slider, a troca de forma (círculo/quadrado) e o botão SAVE ficam na parte superior, centralizados na horizontal.
- Aba de saves de HUD: 2 saves para cada tipo de HUD; por enquanto os tipos são o HUD de construção e o HUD de combate.
- Mantém: botão de redefinir para o padrão; categorias Construção e Combate.
- Não dito: o que o SAVE faz exatamente (confirma e sai do modo de edição?); como se escolhe o slot dos 2 saves; o PC só edita teclas (sem arrastar).

### I-102 · Game Pass: imagem nos botões (celular)
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-17 |
| Concluída | |
| Relacionada a | I-101 |

**Descrição:** Pedido do usuário (2026-12-17): um Game Pass que deixa o jogador pôr uma imagem nos botões do celular (por exemplo imagem de pulo no botão de pulo, de pistola no botão da pistola), escolhida pelo ID do elemento (asset id). Depende da personalização de botões.

**Notas:** 2026-12-17: Não dito: preço; moderação das imagens (usar só ids aprovados pelo Roblox).

### I-103 · Recompensa para criadores de conteúdo
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-17 |
| Concluída | |
| Relacionada a |  |

**Descrição:** Pedido do usuário (2026-12-17): dar alguma recompensa aos criadores de conteúdo que fazem vídeos sobre o jogo.

**Notas:** 2026-12-17: Não dito: tipo de recompensa (item, moeda, título), como identificar o criador, requisitos.

### I-104 · Variações de blocos hostis (dispenser de lentidão e outras)
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-18 |
| Concluída | |
| Relacionada a | I-035, I-071, D-232, D-233 |

**Descrição:** Usuário disse: o conceito de variações de blocos como torretas, minas e outros, parecido com o que já existe na torreta (uma variação que fica presa vigiando um ângulo específico, I-035). Uma das variações: o dispenser, em vez de causar dano, causa lentidão. O modelo 8 (Ice) do dispenser foi guardado em ReplicatedStorage/SavedModels/Dispensers/Dispenser8 para essa variação.

**Notas:** 2026-12-18: Não dito: como se escolhe a variação (aba, botão ou item separado na loja), preço, quanto de lentidão e por quanto tempo, se mina e arame também ganham variações

### I-105 · Rematch ao fim da partida (defensor e atacante concordam; recompensa cai pela metade)
| Campo | Valor |
|---|---|
| Status | ✅ feita (D-235), falta testar com vários jogadores |
| Origem | usuário |
| Registrada | 2026-12-19 |
| Concluída | 2026-12-19 |
| Relacionada a | D-151, D-200, D-207 |

**Descrição:** Usuário disse: ao terminar a partida, haver um botão de rematch para refazer a partida sem o atacante ter que voltar ao lobby e ir de novo para a base. Defensor e atacante precisam concordar para o rematch começar. A cada rematch a recompensa diminui pela metade; quando chegar a 1, vira 0.

**Notas:** 2026-12-19: Não dito: quem precisa aceitar (todos ou maioria), prazo para aceitar, o que acontece com a base e as armadilhas, quem fica atacante, a conta da recompensa de vitória e derrota, limite de rematches. Perguntas feitas ao usuário em 2026-12-19 2026-12-19: Respostas do usuário em 2026-12-19, ver D-234
