---
tipo: sistema
status: arquivado
verificacao: verificado-pelo-usuário (2026-12-10)
criado: 2026-12-10
atualizado: 2026-12-10
dependências: [Construção em Grid]
tags: [roblox, sistema, ui, place2]
---
> 📦 **ARQUIVADO (2026-12-10).** Este é o projeto de **testes** `Place2` (fase de estudo). **Não é o jogo Base Invaders**, que é um projeto novo e separado ([[14 - Projetos/Base Invaders/00 - Visão Geral]]). Mantido só como referência de técnicas e sistemas já testados; nada daqui vale para o Base Invaders sem o usuário pedir.

# Sistema - Interface de Blocos

## Resumo
**implementado**. Painel preto e branco, só texto, para trocar o bloco usado pela [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Construção em Grid]]. Aprovado pelo usuário.

> Padrão visual e cálculo de proporções: [[03 - Interface (UI)/Padrão - Painel Preto e Branco]] (não repetidos aqui).

## Objetivo e finalidade
Escolher o bloco de construção de forma simples, sem cores extravagantes, funcional em celular.

## Descrição do funcionamento
Um botão por bloco existente em `ReplicatedStorage/Blocks`. O botão do bloco selecionado fica branco com texto preto; os demais, pretos com texto branco. O título mostra `BLOCO: <nome>`. O primeiro bloco é selecionado automaticamente. Adicionar uma Part em `Blocks` cria o botão sozinho.

## Scripts, módulos e objetos
| Caminho exato no Studio | Tipo | Executa em | O que faz |
|---|---|---|---|
| `StarterGui/BuildGui` | ScreenGui (`ResetOnSpawn=false`) | Cliente | Contém a UI |
| `StarterGui/BuildGui/Panel` | Frame | Cliente | Painel (AnchorPoint 0.5,1; Size 0.3x0.18; ratio 4) com `Title` e `ButtonRow` |
| `StarterGui/BuildGui/BlockButtonTemplate` | TextButton (invisível) | Cliente | Modelo clonado por bloco |
| `StarterGui/BuildGui/Build_GuiController` | LocalScript | Cliente | Gera botões, atualiza seleção, avisa se o ponteiro está sobre a UI |

## Dependências
| Depende de | Tipo | Como usa |
|---|---|---|
| Construção em Grid | dura | `BuildState` (selecionado, `isPointerOverUI`), pasta `ReplicatedStorage/Blocks` |

## Usado por
Nenhum outro sistema.

## Variáveis, eventos e funções relevantes
- `BuildState.setSelected/getSelected`, `BuildState.setPointerOverUI` (do módulo do Grid).
- `panel.MouseEnter/MouseLeave` → `setPointerOverUI` (clique na UI não constrói).
- Botões usam `Activated`.
- `ChildAdded/ChildRemoved` de `Blocks` regeneram botões.

## Fluxo de execução
`Blocks` → um botão por Part (ordenado por nome) → `Activated` → `BuildState.setSelected(nome)` → `Changed` → UI e fantasma atualizam.

## Comunicação cliente x servidor
Nenhuma. Toda a UI é local.

## Configurações e parâmetros
Fixos no script: proporções, `UITextSizeConstraint` (22 a 24), cores (preto/branco).

## PC e celular
Segue a [[03 - Interface (UI)/Regra de Ouro - Responsividade Mobile]]: tudo em Scale, `UIAspectRatioConstraint`, painel no centro inferior para não ficar sobre os controles de toque. Tamanho em 1920x1080: ~575x144 px. Em celular horizontal fica pequeno mas tocável.

## Limitações conhecidas
- **Texto em português:** o título mostra `BLOCO: <nome>`, o que contraria a regra de jogos 100% em inglês ([[12 - Boas Práticas/Idioma dos Jogos (Tudo em Inglês)]]). Ainda não alterado no Studio; só mudar quando o usuário pedir (sugestão: `BLOCK: <name>`).
- Linha única de botões: com muitos blocos precisa de `ScrollingFrame`.
- Não validado no Device Simulator por mim; usuário aprovou em uso.
- Sem navegação por gamepad.

## Problemas e soluções
Nenhum relevante registrado.

## Melhorias futuras
[[99 - Arquivo/Place2 (fase de testes)/Ideias/Ideias]] (I-006).

## Testes realizados
Layout conferido por `execute_luau` (tamanho do painel, botões criados) e troca de bloco com clique real. Não reconferido no Studio depois de 2026-12-10.

Relacionados: [[99 - Arquivo/Place2 (fase de testes)/02 - Arquitetura]]
