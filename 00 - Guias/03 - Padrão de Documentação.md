---
tipo: guia
status: ativo
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-10
resumo: Cabeçalho, seções e estilo obrigatórios de toda nota do Vault
tags: [vault, guia, padrão]
---
# 03 · Padrão de documentação

Como toda nota do Vault deve ser escrita.

## Cabeçalho YAML (obrigatório, exceto em `_Templates`)
```yaml
---
tipo: sistema | técnica | guia | índice | projeto | ideias | decisões | estado | plano | regras
status: <ver tabela>
verificacao: verificado | verificado-pelo-usuário | não-verificado | n/a
criado: AAAA-MM-DD
atualizado: AAAA-MM-DD
tags: [roblox, ...]
---
```
- `atualizado` muda **toda vez** que o conteúdo da nota mudar.
- `verificacao` pode ter detalhes entre parênteses: `verificado-no-Studio (2026-12-10)`.
- Campos extras (`seção`, `dependências`...) são permitidos.

## Vocabulário de status
**Notas de sistema, plano e projeto** (descrevem algo implementável):
| status | Significado |
|---|---|
| `planejado` | Ainda não existe. Só plano |
| `em-desenvolvimento` | Parcialmente implementado |
| `implementado` | Existe e roda no projeto |
| `bloqueado` | Parado por um impedimento (dizer qual na nota) |
| `descontinuado` | Foi substituído ou abandonado (não apagar; ver [[00 - Guias/05 - Como Atualizar a Documentação]]) |

**Notas de conhecimento** (técnicas, guias, índices):
| status | Significado |
|---|---|
| `ativo` | Vale e está em uso |
| `rascunho` | Texto inicial curto, ainda por completar |
| `desatualizado` | Suspeita ou certeza de que mudou; ver aviso no topo |
| `arquivado` | Está em `99 - Arquivo` |

## Verificação: nunca finja certeza
- `verificado`: confirmado por teste no Studio ou na documentação oficial (dizer qual e a data).
- `verificado-pelo-usuário`: o usuário confirmou em teste.
- `não-verificado`: escrito de conhecimento geral ou sem teste.
- No texto, marque lacunas com um aviso: `> ⚠️ NÃO VERIFICADO: <o que falta confirmar>`.
- **Nunca** documente como implementado algo que só foi planejado.

## Estrutura do texto
1. Um único `#` com o título (igual ao nome do arquivo, sem o prefixo de pasta).
2. `##` para seções, `###` só dentro delas. Não pular níveis.
3. Notas com mais de ~200 linhas ganham um `## Sumário` com links para as seções.
4. Termine com `Relacionados:` listando links, ou uma seção `## Relacionados`.
5. Tabelas para comparações e listas de arquivos. Blocos de código com a linguagem (` ```lua `).

## Links
- Sempre `[[Pasta/Nota]]` com caminho a partir da raiz do Vault de Roblox, usando `/`. Alias: `[[Pasta/Nota|texto]]`.
- Toda referência a outro documento é um link. Sem "veja a nota X" solto.
- Toda nota tem pelo menos um link de entrada (índice) e um de saída.
- Caminhos de scripts do Roblox ficam em `crase`, não em link: `ServerScriptService/Combat/PunchService`.

## Nomes
- Pastas de seção: `NN - Nome`. Guias: `NN - Título`.
- Notas de sistema: `Sistema - <Nome>`.
- Títulos descritivos em português. Evite caracteres que o Windows não aceita (`: ? * / \ | " < >`).
- Prints: `categoria_assunto_fonte_AAAA-MM.png` ([[13 - Referências Visuais/Como nomear prints]]).

## Sem duplicação
- Cada regra ou fato vive em **uma** nota. As outras linkam.
- Antes de criar, procure. Se achar nota parecida, atualize-a.
- Conflito entre duas notas é um defeito: corrija a errada e registre em [[14 - Projetos/Base Invaders/03 - Decisões]] se mudar um entendimento.

## Modelos
Em `_Templates/`: [[_Templates/Sistema de Jogo]], [[_Templates/Ideias do Projeto]], [[_Templates/Estado Atual do Projeto]], [[_Templates/Novo Projeto]], [[_Templates/Nota de Técnica]], [[_Templates/Print de Referência]], [[_Templates/Projeto de Jogo]], [[_Templates/Revisão de Projeto]].
