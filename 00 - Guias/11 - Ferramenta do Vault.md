---
tipo: guia
status: ativo
verificacao: n/a
criado: 2026-12-11
atualizado: 2026-12-14
resumo: Ferramenta vault.py: navegar gastando poucos tokens, registrar sem erro e manter o Vault organizado em escala
tags: [vault, guia, ferramenta, tokens, ia]
---
# 11 - Ferramenta do Vault

**Pedido do usuário (2026-12-11):** o Vault vai ficar enorme; eu preciso me guiar nele, registrar e organizar **gastando poucos tokens** e sem ler documentos à toa. A ferramenta faz o trabalho mecânico; o conteúdo (o que o usuário disse) continua comigo.

## Onde está e como chamar
- Arquivo: `00 - Guias/vault.py` (Python, só a biblioteca padrão; vai junto no Git do Vault).
- Atalho no Bash: `vault <comando>` (arquivo `~/bin/vault`). Sem o atalho: `python "<Vault>/00 - Guias/vault.py" <comando>`.
- `vault ajuda` lista todos os comandos. `--seco` mostra o que mudaria **sem gravar**. Texto longo ou com aspas: passe `-` no lugar do texto e mande pela entrada (heredoc).
- Mais de um jogo: `vault usar "Nome"` escolhe o jogo padrão (arquivo `14 - Projetos/.jogo-atual`); ou `--jogo Nome` em qualquer comando.

## Escada de leitura (do mais barato ao mais caro)
1. `vault inicio` (cerca de 1 KB): fase atual, próximo passo, últimas mudanças, últimos IDs, handoff, Git e notas grandes. **Começo de chat e "qual o próximo passo?".**
2. `vault proximo` (itens abertos da fase) ou `vault proximo --fases` (placar de todas as fases).
3. `vault buscar termos`: sem acento, por linha, com arquivo, linha e seção. `Histórico/` e `99 - Arquivo/` ficam de fora (`--tudo` inclui); `--pasta`, `--arquivos`, `--re`.
4. `vault id D-074 I-047 P-004`: o texto completo sem abrir o arquivo da faixa.
5. `vault titulos NOTA` (títulos com tamanho) e depois `vault secao NOTA "título"` (só aquele trecho).
5a. **Studio:** `vault inicio` termina lembrando o ajudante `_G.ler` (skill `roblox-economia-studio`): é ele que lê script gastando ~1 mil tokens em vez de 10 mil.
5b. **Código:** `vault codigo BuildServer MatchClient RequestStart`: a linha de cada script ou remoto nos Mapas de Código (tipo, onde roda, o que faz, nota) e as notas que o citam. Responde "o que o script X faz?" sem abrir nota.
6. Só então abrir a nota (e mesmo assim por trecho). Nota pequena, já localizada, pode ser lida direto.

## Registrar (sempre pela ferramenta)
| Comando | O que faz sozinho |
|---|---|
| `vault decisao "título" "texto" --motivo ... --notas "Armas; Mapa do Projeto"` | ID seguinte, linha de 5 colunas no arquivo da faixa (cria o arquivo se precisar), linha no índice, nomes viram links, data em `atualizado:` |
| `vault ideia "título" "descrição" --rel ...` | linha na tabela-resumo e bloco no arquivo de detalhes (15 por arquivo) |
| `vault ideia-status I-005 "📌 planejada"` | troca o status na tabela **e** no bloco |
| `vault pergunta "texto"` · `vault responder P-004 "✅ ..."` | pergunta nova e resposta |
| `vault estado "texto"` | linha no topo do histórico do Estado Atual; acima de 6, as antigas vão para o topo de `Histórico/` |
| `vault marcar "trecho"` (`--nota`, `--adiar`, `--desmarcar`) · `vault item 5 "texto"` · `vault passo` · `vault fase` | Mapa do Projeto |
| `vault nova-nota PASTA "Título" --tipo ... --resumo ...` | nota com cabeçalho completo (sistema usa o modelo) e linha no `_Índice` da pasta |
| `vault datar NOTA` | data de hoje em `atualizado:` |

## Editar notas (2026-12-12: no lugar de editar à mão)
Antes eu acrescentava seções e linhas com Python ou com o editor; agora é pela ferramenta, que data a nota, avisa o tamanho e **nunca apaga**.
| Comando | O que faz |
|---|---|
| `vault anexar NOTA "Título" TEXTO` (ou `-` e heredoc) | Põe o texto no **fim da seção** com esse título (antes da linha "Relacionados", se ela estiver ali); sem a seção, cria `## Título` no fim da nota, antes do "Relacionados:" final. Lista junto de lista fica sem linha em branco. `--nova` força seção nova; `--nivel 3` para `###`; `--n K` se houver títulos iguais |
| `vault trocar NOTA "velho" "novo"` | Troca um trecho que aparece **uma** vez (diz as linhas se aparecer mais; `--todas` troca todas). Recusa texto novo vazio |
| `vault script CAMINHO Tipo "Roda em" "O que faz" --area Construção --nota "Sistema - X"` | Linha nova na tabela de scripts do `Mapa de Código - <Área>` (aceita `game.ServerScriptService.X`); as colunas seguem o cabeçalho da tabela; `--tabela "seção"` escolhe outra tabela; recusa caminho já documentado (`--substituir` troca a linha e mantém o que não foi passado) |
Depois de vários comandos: `vault auditar`. Para conferir antes, `--seco`.

## Organizar (escala)
- **Depois de mexer no Vault:** `vault auditar` (auditoria PS resumida + saúde). Esperado: **0 achados novos** (os 2 do README são conhecidos).
- `vault saude -v`: tamanhos (aviso 12 KB, máximo 16 KB, entrada 8 KB; arquivos de faixa de decisões e ideias: aviso 20 KB, máximo 24 KB), pastas lotadas (15 nas seções gerais, 30 nas de jogo), pastas sem `_Índice`, notas fora do índice, faixas cheias, colunas faltando, histórico acima de 6, fase toda feita sem compactar, linha "Relacionados" no meio da nota.
- **Nota grande:** `vault titulos` e `vault mover-secao NOTA "seção" "Nota - Parte"` (move sem perder texto, confere linha por linha e deixa o link no lugar).
- **Pasta lotada ou nome ruim:** `vault mover NOTA "Pasta/"` ou `vault mover NOTA "Novo Nome"`: reescreve os links do Vault inteiro.
- **Índices que crescem:** ao passar de 12 KB, blocos completos de 60 IDs saem do índice para partes (`Decisões/Índice D-001 a D-060`, `Ideias/Resumo I-...`) e perguntas respondidas vão para `Histórico/Perguntas Respondidas` (sozinho em `decisao`, `ideia` e `responder`; ou `vault compactar`).
- **Faixas:** decisões **novas** em arquivos de **10** (a partir de D-081; as faixas antigas de 20 continuam valendo), porque as decisões ficaram longas; ideias em 15.
- **Sistemas por área (2026-12-12):** `Sistemas/<Área>/` com as notas da área e o seu `Mapa de Código - <Área>`; o `Mapa de Código` da raiz lista as áreas. Área nova: `vault nova-nota "Sistemas/<Área>" "Mapa de Código - <Área>" --tipo referência --resumo ...` (entra no `_Índice dos Sistemas`).
- **Studio x Vault:** `vault conferir-studio -` recebe a saída do inventário da skill `roblox-auditar-studio` (uma linha por script, cópias agrupadas) e diz o que está no Studio sem linha nos Mapas de Código e o que está documentado como script e não existe no place (`--sem Lobby` no place das ilhas, `--notas Lobby` no do lobby). Os Mapas valem pela **1ª coluna** das tabelas: todo script precisa de uma linha lá (`*` vale um nível de pasta).
- **Imagem:** `vault imagem ARQUIVO --pasta P --nome N` converte para webp e mostra o link; `--substituir` troca uma imagem que já está no Vault e reescreve os links (guia 10, regra 6). O original só é apagado se já estiver no Git (recuperável pelo histórico); se nunca entrou, vai para `_originais/` na raiz (fora do Git e das buscas), para nada se perder.
- **Jogo novo:** `vault novo-jogo "Nome" --lugar "Nome no Studio"` cria a estrutura inteira e a linha em [[14 - Projetos/_Índice]].
- **Handoff:** ler = `vault handoff-ler` (o atual, duas partes; `vault handoff-ler N` = o nº N do Histórico). Escrever (só quando o usuário pedir) = reescrever `Handoff.md` e a parte 2 por inteiro e então `vault handoff-guardar "frase"`, que grava a cópia de cada um na pasta `Histórico/` (um arquivo por handoff) e atualiza o índice. Guia 09.
- **Commit** (só quando o usuário pedir): `vault commit "mensagem" --coautor "<atribuição da sessão>"` (faz `add`, `commit` e `push`).

## O que a ferramenta garante
UTF-8 com quebra LF (CRLF vira LF ao ler) e gravação atômica; `|` escapado dentro de tabelas; ID nunca repetido; data em `atualizado:`; nada é apagado (mover confere antes de gravar). **Não garante:** que o texto diga só o que o usuário disse, nem o que está no Studio (isso é comigo e com a Parte 2 da [[00 - Guias/08 - Auditoria do Vault]]).

Relacionados: [[00 - Guias/10 - Escala e Economia de Tokens]], [[00 - Guias/05 - Como Atualizar a Documentação]], [[00 - Início]]
