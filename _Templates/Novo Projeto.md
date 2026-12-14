---
tipo: guia
status: ativo
verificacao: n/a
criado: {{date}}
atualizado: 2026-12-14
resumo: {{uma linha: do que trata esta nota}}
tags: [roblox, projeto, modelo]
---
# Modelo: criar um novo projeto

Crie `14 - Projetos/<Nome do Jogo>/` com exatamente estes arquivos, cada um a partir do modelo indicado:

| Arquivo | Origem |
|---|---|
| `00 - Visão Geral.md` | Copiar a estrutura de [[14 - Projetos/Base Invaders/00 - Visão Geral]] |
| `01 - Estado Atual.md` | [[_Templates/Estado Atual do Projeto]] |
| `02 - Arquitetura.md` | Copiar a estrutura de [[14 - Projetos/Base Invaders/02 - Arquitetura]] |
| `03 - Decisões.md` | Copiar a estrutura de [[14 - Projetos/Base Invaders/03 - Decisões]] |
| `Sistemas/_Índice dos Sistemas.md` | Copiar a estrutura de [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]] |
| `Ideias/Ideias.md` | [[_Templates/Ideias do Projeto]] |
| `Handoff/` (padrão de TODO projeto, D-175) | **`vault novo-jogo` cria tudo:** `Handoff.md` ([[_Templates/Handoff]]) e `Handoff - Detalhes Técnicos.md` ([[_Templates/Handoff - Detalhes Técnicos]]), os dois só com o atual e reescritos por inteiro a cada handoff; `_Índice dos Handoffs.md`; e a pasta `Histórico/` com **um arquivo por handoff** (`vault handoff-guardar`). Regras: [[00 - Guias/09 - Protocolo de Handoff]] |

Depois: adicione o projeto em [[14 - Projetos/_Índice]] (**inclusive a linha do handoff e o nome do lugar no Studio**) e no [[README]], e troque `Base Invaders` pelos caminhos do novo projeto nos guias de `00 - Guias` que citam o "projeto atual".
