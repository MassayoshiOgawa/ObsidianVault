---
tipo: guia
status: ativo
verificacao: medido em 2026-12-11 (tamanhos reais das notas)
criado: 2026-12-11
atualizado: 2026-12-14
resumo: Regras para o Vault crescer sem gastar tokens: buscar antes de ler, tamanhos, divisão em índice e partes
tags: [vault, guia, escala, tokens, ia]
---
# 10 · Escala e economia de tokens

**Objetivo (pedido do usuário, 2026-12-11):** o Vault vai ficar **enorme**. Mesmo assim, para qualquer pedido a IA deve achar o que precisa lendo **pouco**, sem varrer arquivos à toa. Este guia é a regra; a [[00 - Guias/08 - Auditoria do Vault]] confere.

## Medida de 2026-12-11 (para comparar no futuro)
**2026-12-12 (fim do dia):** 184 notas, 771 KB (~226 mil tokens). **2026-12-12 (manhã):** 177 notas, 680 KB de texto (~200 mil tokens se lido inteiro), 2,6 MB de mídia; ler todas as notas (o custo de cada `vault buscar`) leva **0,06 s** e o Python abrir leva 0,5 s. `vault saude` imprime essas medidas em toda auditoria.
Vault inteiro: cerca de **125 notas, 350 KB, ~100 mil tokens se fosse lido de uma vez** (no fim de 2026-12-11: **160 notas, 550 KB, ~160 mil tokens**; `vault saude` mede). **Nunca se lê inteiro.** Um chat novo gasta cerca de **3 mil tokens** para se situar (o [[14 - Projetos/Base Invaders/Handoff/Handoff]] mais o [[00 - Guias/01 - Onboarding de IA]]); cada tarefa soma só as notas que ela pede.

## Regra 1: buscar antes de ler (nesta ordem)
0. **Use a ferramenta:** [[00 - Guias/11 - Ferramenta do Vault]] faz cada passo abaixo gastando pouco (`vault inicio`, `vault buscar`, `vault id`, `vault titulos`, `vault secao`).
1. **Chat novo:** `vault inicio` e o handoff do jogo ([[00 - Guias/01 - Onboarding de IA]], Passo 0; [[00 - Guias/09 - Protocolo de Handoff]]).
2. **Roteador:** a tabela "o que ler conforme a tarefa" do [[00 - Guias/01 - Onboarding de IA]] diz a nota certa para cada tipo de pedido.
3. **Procurar, não abrir:** por **ID** (`vault id D-042 I-015 P-013`), por **nome de script ou remoto** (`vault codigo BuildServer`) ou por **palavra** (`vault buscar`, sem acento, com arquivo, linha e seção). Abra **só** o que aparecer.
4. **Ler só a seção:** `vault titulos NOTA` (títulos com linha e tamanho) e `vault secao NOTA "título"`; ou `Read` com `offset` e `limit`.
   **Guarda automática (2026-12-12):** um hook do Claude Code (`~/.claude/hooks/vault_read_guard.py`, ligado em `~/.claude/settings.json`) **nega** ler inteiro um arquivo de texto do Vault com mais de 8 KB sem `offset`/`limit` e responde com o comando barato. Ler trecho continua livre; para ler inteiro de propósito, `offset` 1 e `limit` 2000.
5. Para código de um sistema, comece por `vault codigo Nome` ou pelo [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]] (diz o script, o remoto e a nota). **No Studio** (2026-12-12, D-153; o `vault inicio` lembra isso em todo chat novo), a mesma escada: skill `roblox-economia-studio` (esboço das funções com linhas, uma função, achar texto, onde um atributo aparece; estado e console do Play sem captura). Um hook (`~/.claude/hooks/studio_read_guard.py`) **nega** `script_read` sem intervalo: o MatchQueueServer inteiro custava ~10 mil tokens, o esboço dele ~1 mil. **Nunca** abra `99 - Arquivo/` sem o usuário pedir.

## Regra 2: orçamento de tamanho
| Tipo de nota | Alvo | Máximo | O que fazer ao passar |
|---|---|---|---|
| Porta de entrada (README, Onboarding, Handoff, Início, regras do cofre) | 4 KB | **8 KB** | cortar; mover detalhe para outra nota e linkar |
| Nota comum (sistema, técnica, design) | 8 KB | **16 KB** (aviso em 12 KB) | **dividir** (regra 3) |
| Arquivo de faixa (`Decisões D-xxx a D-yyy`, `Ideias I-xxx a I-yyy`) | 12 KB | **24 KB** (aviso em 20 KB) | encurtar as linhas; a faixa já é fixa. Nunca é lido inteiro: `vault id` tira só a linha |
| Histórico e arquivo (`Histórico/`, `99 - Arquivo/`) | sem limite | sem limite | nunca é lido por inteiro |
A auditoria dá **achado** acima do máximo e **aviso** na faixa de 12 a 16 KB.

## Regra 3: o que cresce vai para "índice + partes"
Nota que cresce sem parar vira um **índice curto** (uma linha por item) mais **partes** com o texto completo. A IA lê o índice e abre **uma** parte.
| O que cresce | Como fica |
|---|---|
| Decisões | [[14 - Projetos/Base Invaders/03 - Decisões]] é o **índice** (ID, data, título); o texto fica em `Decisões/Decisões D-001 a D-020` etc. (**20 por arquivo até D-080; 10 por arquivo a partir de D-081**, porque as decisões ficaram longas). Quando o índice passa de 12 KB, blocos de 60 vão para `Decisões/Índice D-001 a D-060` etc. (`vault compactar`). Perguntas: [[14 - Projetos/Base Invaders/Perguntas e Pendências]] |
| Ideias | `Ideias.md` é a **tabela-resumo**; o texto fica em `Ideias/Detalhes/Ideias I-001 a I-015` etc., **15 por arquivo** (cada ideia ocupa cerca de 0,9 KB) |
| Histórico do Estado Atual | o Estado Atual guarda só as **6 últimas** linhas; as antigas vão para `Histórico/Estado Atual - Histórico` |
| Mapa do projeto | fase **concluída** vira **uma linha** no mapa; o detalhe vai para `Histórico/Mapa - Fases Concluídas` |
| Sistemas | `Sistemas/<Área>/` (2026-12-12): uma pasta por área (`Construção`, `Itens e Combate`, `Mapa e Cenário`, `Lobby`, `HUD e Partida`), cada uma com as notas `Sistema - X`, as partes e o seu `Mapa de Código - <Área>`. Na raiz de `Sistemas/` ficam só o `_Índice dos Sistemas` (lista tudo; a área não tem índice próprio) e o `Mapa de Código` (lista as áreas). Área nova = pasta nova (`vault nova-nota "Sistemas/<Área>" ...`) |
| Mapa do projeto (partes) | `Histórico/Mapa - Fases Concluídas` (fases feitas, com todos os passos) e `Histórico/Mapa - Fase 0 e Histórico do Mapa`; na raiz do jogo fica só o `05 - Mapa do Projeto` |
| Nota de sistema grande | nota principal (resumo, scripts, fluxo) + **partes** na mesma pasta, sem o prefixo `Sistema - ` (exemplo: `Construção - Regras e Dados`, `Construção - Testes e Problemas`); a principal linka as partes |
| Handoff | só os dois atuais são lidos (`vault handoff-ler`); cada handoff antigo é um arquivo em `Handoff/Histórico/`, nunca lido sem pedido |
**Nunca apagar** ao dividir: mover o texto sem perder nada (confira contando linhas ou IDs antes e depois) e deixar link no lugar.

## Regra 4: toda nota se deixa achar
- **Nome do arquivo** com as palavras que alguém procuraria; sem abreviação obscura.
- **`resumo:`** no cabeçalho: **uma linha** dizendo do que trata. Obrigatório em nota nova; as antigas ganham aos poucos (a auditoria conta as que faltam).
- **`tags:`** e títulos de seção claros (`## ...`), porque a leitura parcial depende deles.
- **Toda pasta tem `_Índice`** (exceções: as partes como `Histórico/` e `Detalhes/`, e as áreas `Sistemas/<Área>/`, cobertas pelo `_Índice dos Sistemas`) com uma linha por nota; **toda nota nova entra no índice** da pasta e tem link de volta.
- **Uma fonte por assunto:** não copie texto entre notas; linke (regra de ouro 1 em [[_LEIA-PRIMEIRO - Regras do Cofre]]).

## Regra 5: jogos e assuntos novos
- **Jogo novo:** pasta própria em `14 - Projetos/` pelo [[_Templates/Novo Projeto]] (cada jogo com o seu handoff, decisões, ideias e sistemas). Um jogo nunca lê as notas de outro.
- **Assunto geral novo** (serve a qualquer jogo): seção `01` a `13` certa, seguindo [[00 - Guias/02 - Onde Registrar Cada Coisa]]. **Não criar pasta nova** sem registrar a mudança aqui e no guia 02.
- Seção geral com **mais de uns 15 arquivos**: criar subpastas por assunto, cada uma com `_Índice`, e deixar o `_Índice` da seção só com as subpastas.

## Regra 6: mídia (é o que pode chegar a gigas)
Texto cresce devagar; **imagem e vídeo** é que pesam no Git e no GitHub (cada versão fica no histórico para sempre).
- **Toda imagem entra pelo `vault imagem ARQUIVO --pasta P --nome N`**: vira **webp** (qualidade 80, largura máxima 1600 px; `--largura` maior quando as medidas em pixels importam, como numa tela copiada de imagem). Foto já no Vault: `--substituir` troca os links e tira o original (fica no Git).
- Nome: `tipo_assunto_origem_AAAA-MM.webp` (como em `13 - Referências Visuais/Prints/`). Imagem do jogo fica em `<Jogo>/Imagens/`; referência visual em `13 - Referências Visuais/`.
- **Vídeo, place `.rbxl`, modelo 3D e arquivo acima de 2 MB não entram no Vault:** guarde fora (pasta do OneDrive ou do PC) e escreva na nota onde está. `vault saude` avisa arquivo acima de 2 MB e imagem não-webp acima de 400 KB.
- Notas, scripts e `.luau` sempre com quebra **LF** (`.gitattributes`; o `vault` também converte CRLF ao ler).

## Manutenção (o Vault se cuida com a minha ajuda)
- **Ao terminar cada tarefa:** [[00 - Guias/05 - Como Atualizar a Documentação]] (inclui as regras de tamanho acima).
- **Ao rodar a auditoria** (fim de cada fase, antes de commit grande ou quando o usuário pedir): ler a seção **Tamanho das notas** e dividir o que acusar.
- **Revisão de escala a cada fase concluída:** conferir o Mapa (compactar a fase feita), o Estado Atual (histórico) e se alguma pasta passou de 15 arquivos.
- Mudou uma regra de estrutura? Registrar como decisão do Vault e atualizar este guia e o guia 02.

## Limites honestos
**Busca:** o `vault buscar` lê as notas a cada chamada, sem índice. Com 680 KB leva 0,06 s; continua rápido até dezenas de MB de texto. Quando `vault saude` avisar que ler as notas passou de 2 s, criar um índice de busca (cache por data do arquivo). Antes disso, índice é peso sem ganho.

Um índice só ajuda se for mantido: **toda nota nova precisa de linha no índice e de `resumo:`**. E nenhuma regra impede texto longo dentro de uma única nota: por isso o **máximo de 16 KB** e a divisão em partes. A auditoria avisa, mas quem divide sou eu.

Relacionados: [[00 - Guias/03 - Padrão de Documentação]], [[00 - Guias/09 - Protocolo de Handoff]]
