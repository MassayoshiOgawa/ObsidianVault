---
tipo: sistema-parte
status: ativo
verificacao: parcial
criado: 2026-12-11
atualizado: 2026-12-11
resumo: Construção: regras de altura máxima, limite por item e formato de dados da base (D-037, D-038, D-042)
tags: [roblox, sistema, construção, base-invaders]
---
# Construção · regras e dados · Base Invaders

Parte da nota [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Construção]] (separada para não crescer demais).

## Limite por item (preparado em 2026-12-11, D-042)
- **Regra do usuário:** blocos de construção **sem limite**; **torreta, mina (landmine), porta e arame farpado vão ter limite**, mas os **números serão decididos depois**. O `BreakableBlock` será ligado à economia (D-040).
- **Como funciona no código:** cada item em `BuildConfig.Items` aceita o campo opcional **`MaxPerPlayer = <número>`**; sem o campo, é ilimitado. Hoje **só a `Truss` tem o campo (`MaxPerPlayer = 10`, confirmado pelo usuário "por enquanto", D-047 e D-048)**; os demais são ilimitados. Para limitar, basta acrescentar o campo no item (exemplo: `Landmine ... MaxPerPlayer = 5`).
- **Contagem:** `BuildServer` guarda `countByOwnerItem[userId][itemId]`, soma ao colocar e subtrai quando o item é destruído (`Destroying`), então **apagar devolve a vaga**. Itens sem limite não são barrados.
- **Mensagem:** `ItemLimit` = `Limit reached for this item` (enviada por `PlaceResult`).
- **Teste (Play, PC, 2026-12-11):** com `MaxPerPlayer = 2` temporário na mina: duas minas passaram, a terceira recebeu `Limit reached for this item`; cinco `Wood` passaram (sem limite); ao apagar uma mina, a próxima passou e a seguinte foi barrada. Depois **removi o valor de teste**.
- **Pendências:** os números por item; mostrar a quantidade na interface (por exemplo "2/5"); se apagar devolve algo (P-014); e se a quantidade vem da economia (Fase 9).

## Limite de altura (implementado em 2026-12-11, D-038)
- **Regra:** o **topo** de qualquer item (colocado ou esticado) não pode passar de **topo da plataforma + altura máxima do tamanho**: **Small 24, Medium 44, Big 56 studs**. Exemplo na Small (topo em y = 2): o topo do bloco pode chegar a y = 26; acima disso o pedido é recusado.
- **Onde fica:** valores em `BuildConfig` (`BaseMaxHeight` por tamanho, `BaseMaxHeightDefault = 24` para plataforma de tamanho desconhecido, mensagem `TooTall` = `Height limit reached`). A função é `BuildGrid.isUnderHeightLimit(center, size)`, chamada em `BuildGrid.validate` (colocar) e em `BuildStretch.validate` (esticar). Como cliente e servidor usam a mesma validação, o fantasma fica vermelho e o servidor recusa.
- **Como acha o tamanho da plataforma:** pelo atributo `BaseSize` da peça com a tag `BuildBase` (`Small`, `Medium` ou `Big`); se faltar, usa o nome da peça. Atributo já posto nas 4 plataformas (Workspace/Small e as 3 de `ReplicatedStorage/BaseSizes`).
- **Ordem das checagens:** fora do mundo, fora da base (`OffBase`), **altura (`TooTall`)**, alinhamento, alcance, espaço livre, apoio.
- **Teste (Play, servidor, PC):** bloco 4x4x4 na Small com topo em y = 26 passa na altura; com topo em y = 28 e y = 30 recebe `TooTall`; esticar um bloco do chão: comprimento 24 passa, 25 recebe `TooTall`. Não testado em aparelho de celular e não testado com Medium e Big (só existe a Small no mapa).
- **Pendência:** como se libera Medium e Big (Fase 9). Por enquanto, todos os tamanhos são só plataformas de modelo em `BaseSizes`.

## Formato de dados da base (decidido em 2026-12-11, D-037; **implementado em 2026-12-12**: veja [[14 - Projetos/Base Invaders/Sistemas/Construção/Sistema - Salvar e Carregar Bases]])
> O formato final difere da tabela abaixo: campos curtos (`i`, `c`, `s`, `g`, `p`, `o`, `m`), números a 0,001 stud (não "sem arredondar") e a orientação como um de 24 giros; `state` e `look` ainda não são guardados.
Requisito do usuário: **salvar e carregar de forma completamente idêntica**; o formato foi escolha minha. Base para a Fase 5 (salvar) e a Fase 7 (carregar no servidor de ataque).
| Campo | Conteúdo | Observação |
|---|---|---|
| `v` | número da versão do formato | permite migrar saves antigos |
| `id` | `ItemId` (ex.: `WoodBlock`) | se o item deixar de existir, o carregador pula e avisa |
| `pos` | posição **relativa ao centro da plataforma** (x, y, z) | assim a base carrega em qualquer servidor e em qualquer plataforma |
| `yaw` | giro 0 a 3 | **Insuficiente** desde a ferramenta Move (D-050): o item pode virar de cabeça para baixo; ao implementar o salvamento, guardar a **orientação inteira** (uma das 24 de 90°) |
| `gy` | `GridY` | |
| `size` | tamanho exato, só para blocos esticados (`BoxSize`) | o centro (`BoxCenter`) sai de `pos` e `size` |
| `state` | estado do item (porta aberta/trancada etc.) | campo reservado; Fase 2 |
| `look` | cor e material | campo reservado; ferramenta de pincel (I-021) |
Regras: números **exatos, sem arredondar** (o esticar pode sair da grade de 4); ordem estável (para comparar saves); o dono é **o dono do save**, não vai no item; ao carregar, o servidor **recria os itens sem passar pela validação de colocação** (que pode mudar com o tempo), só checando o **formato** e a **altura/plataforma** do que estiver salvo. Isso depende de P-012 (altura máxima).
**Resolvido em 2026-12-11 (D-042):** **não há limite de blocos de construção, nem teto técnico escondido**. Os antigos `MaxPerPlayer = 500` e `MaxTotal = 3000` foram **removidos** de `BuildConfig` e de `BuildServer`. O que continua protegendo o servidor: o intervalo mínimo entre colocações (`PlaceCooldown = 0.08` s, cerca de 12 por segundo por jogador) e a validação de tudo.

## Limite dos itens especiais por base (D-063, 2026-12-11)
O limite **não é por jogador**: é **da base** e depende do **tamanho** (`BuildConfig.BaseLimits`, provisório). Torreta 2 / 5 / 6, Mina 5 / 12 / 15, Porta 4 / 10 / 12, Arame 6 / 16 / 18, Lâmpada 11 / 21 / 23 (Small / Medium / Big; subiu 5 em cada, pedido do usuário em 2026-12-11). Conta os itens de **todos** que construíram na plataforma; chamar amigos **não** aumenta. O servidor confere em `BuildServer` (passo 4b: `BuildGrid.baseOf`, `baseLimit`, `countOnBase`) e recusa com "Base limit reached for this item". O botão do item mostra **"2/5"** (cinza quando cheio), pelo `BuildGuiController`, usando a base mais próxima do jogador. Remover ou perder o item (explosão, tiro) **libera a vaga** na hora, porque a conta é feita sobre os itens que existem. O antigo `MaxPerPlayer` continua só na `Truss`.

**Diamante (2026-12-12, D-123):** item `Diamond` (aba Utilities, grade 2, 8x8x8, molde vindo da malha `Workspace/Diamond`) com limite **1 por base** em Small, Medium e Big (D-088) e `ProximityPrompt` no estilo Reticle (Take, segurar 3 s). Testado no Play: o primeiro entrou, o segundo recebeu "Base limit reached for this item"; o save da base guardou o diamante e o carregou de volta no Play seguinte. O prompt ainda não faz nada (teste da base, D-115).

**Treliça (2026-12-11, pedido do usuário):** a `Truss` não mostrava contador. Entrou na tabela por base (`BuildConfig.BaseLimits`) com **10 em Small, Medium e Big** (provisório; o número 10 é o de D-047) e o `MaxPerPlayer` dela foi **removido**. Agora o botão mostra "Truss  x/10" e fica cinza ao encher. Testado no Play: 10 passaram, a 11ª recebeu "Base limit reached for this item", e os botões da aba Utilities mostraram Door 0/4, Lamp 0/6, Truss 10/10. O limite da treliça passa a ser **da base**, como os outros (D-063).
