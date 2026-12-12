---
tipo: guia
status: ativo
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-12
resumo: Como auditar o Vault: script automático, realidade do Studio e conteúdo
tags: [vault, guia, auditoria]
---
# 08 · Auditoria do Vault

Rotina para manter a documentação fiel ao projeto real. Rode **ao fim de cada sessão de trabalho relevante** e sempre que suspeitar de divergência.

## Parte 1: auditoria automática (arquivos)
Script: `00 - Guias/Auditoria-Vault.ps1` (na mesma pasta desta nota). Execute no PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File "<caminho do Vault>\Roblox Studio\00 - Guias\Auditoria-Vault.ps1"
```
**Atalho (resumo + saúde da escala):** `vault auditar` ([[00 - Guias/11 - Ferramenta do Vault]]). O caminho padrão do Vault é `C:\Users\psnna\OneDrive\Documentos\Obsidian\Claude\Roblox Studio`. O script **só lê**; não altera nada. Ele relata:

| Verificação | O que significa |
|---|---|
| Links quebrados | `[[...]]` apontando para nota inexistente (o placeholder do template de print é conhecido; **imagens e outros anexos que existem no Vault contam como válidos**, ajustado em 2026-12-10) |
| Notas órfãs | Nenhum link de entrada |
| Notas sem links de saída | Isoladas |
| Sem cabeçalho/`status`/`atualizado` | Fora do [[00 - Guias/03 - Padrão de Documentação]] |
| Status fora do vocabulário | Valor inválido |
| Sistemas fora do índice | Nota em `Sistemas/` (ou numa área `Sistemas/<Área>/`) sem linha em `_Índice dos Sistemas`, ou o contrário |
| IDs de ideia duplicados / fora da tabela | Integridade de `Ideias.md` |
| Notas paradas | `atualizado` com mais de 60 dias em notas de sistema e estado |
| **Handoff** (2026-12-11) | Para **cada jogo** em `14 - Projetos/`: achado se faltar `Handoff/Handoff.md`; mostra número e data do handoff e a data do Estado Atual. Ver [[00 - Guias/09 - Protocolo de Handoff]] |
| **Idioma** (2026-12-11) | Texto fora do português: chinês, japonês, coreano, russo, árabe ou tailandês; espanhol (`ñ`, `¿`, `¡`); frases em inglês; texto quebrado por codificação. Ver [[12 - Boas Práticas/Idioma do Vault (Somente Português)]] |

## Parte 2: auditoria de realidade (Studio × Vault)
O script de auditoria não enxerga o Studio. Com o Studio aberto, a skill `roblox-auditar-studio` faz os passos 1 e 2 em cerca de 3 mil tokens por place: o `inventario.luau` lista os scripts (cópias agrupadas) e o `vault conferir-studio ARQUIVO --sem Lobby` (ou `--notas Lobby`) compara com a **1ª coluna** das tabelas dos `Mapa de Código - <Área>`.
1. **Scripts sem documentação:** cada script do Studio precisa de **linha** no Mapa de Código da área (`vault script CAMINHO Tipo "Roda em" "O que faz" --area <Área> --nota "Sistema - X"`); citar só em texto não conta.
2. **Documentado mas inexistente:** renomeado ou apagado? Corrija a linha (`vault script ... --substituir`); se saiu do jogo, "(removido em DATA)" em vez de apagar.
3. **Funcionalidades não registradas:** alguma pasta, tag, RemoteEvent ou objeto em `Workspace` que nenhuma nota explica?
4. **Valores:** os valores do `Config` documentados batem com os reais?
5. **Estado do lugar:** está salvo/publicado? Registrar em Estado Atual.
6. **Dependências não documentadas:** procure `require(` e `WaitForChild` entre sistemas; cada dependência está na tabela?

## Parte 3: auditoria de conteúdo
- **Contradição:** duas notas dizem coisas diferentes sobre o mesmo fato → corrigir a errada, registrar em Decisões se mudou entendimento.
- **Desatualizado:** nota de sistema cujo script mudou depois de `atualizado`; marque `status: desatualizado` até conferir.
- **Rascunhos:** notas `rascunho`/`não-verificado` que já foram usadas em algum sistema devem ser verificadas e promovidas.

## Registrar o resultado
Anote no [[14 - Projetos/Base Invaders/01 - Estado Atual]], em **Histórico**: data, achados e o que foi corrigido. Problemas que não puderam ser resolvidos entram em **Problemas conhecidos**.
