---
tipo: índice
status: arquivado
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox, sistemas, índice, place2]
---
> 📦 **ARQUIVADO (2026-12-10).** Este é o projeto de **testes** `Place2` (fase de estudo). **Não é o jogo Base Invaders**, que é um projeto novo e separado ([[14 - Projetos/Base Invaders/00 - Visão Geral]]). Mantido só como referência de técnicas e sistemas já testados; nada daqui vale para o Base Invaders sem o usuário pedir.

# Índice dos sistemas · Place2 (testes)

Registro de **todos** os sistemas do projeto. Regras para adicionar: [[00 - Guias/04 - Como Adicionar um Sistema]].

## Sistemas
| Sistema | Status | Verificação | Resumo |
|---|---|---|---|
| [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Construção em Grid]] | implementado | verificado-pelo-usuário (PC e celular) | Blocos 4x4x4 em grade, com fantasma, estilo Minecraft |
| [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Interface de Blocos]] | implementado | verificado-pelo-usuário | Painel preto e branco para trocar o bloco |
| [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Combate]] | implementado (versão simples) | verificado (Play) + relato do usuário | Soco com combo de 2, hitbox visível, dano e ragdoll |

## Dependências
| Sistema | Depende de (dura) | Depende de (opcional) | Usado por |
|---|---|---|---|
| Construção em Grid | Input Action System, `ReplicatedStorage/Blocks` | Interface de Blocos (escolhe o bloco; sem ela, usa o bloco padrão) | Interface de Blocos |
| Interface de Blocos | Construção em Grid (`BuildState`, `Blocks`) | | nenhum |
| Combate | R6 (`StarterCharacter`), animações publicadas | nenhum | nenhum |

> ⚠️ O comportamento "sem a UI, usa o bloco padrão" **não foi verificado**. Confirmar em `BuildState`/`Build_Client` antes de depender disso.

## Infraestrutura compartilhada (não é sistema de jogo)
Descrita em [[99 - Arquivo/Place2 (fase de testes)/02 - Arquitetura]]: `StarterCharacter` R6, tags, pasta `Shared`.

## Sistemas planejados
Nenhum registrado. Ideias futuras estão em [[99 - Arquivo/Place2 (fase de testes)/Ideias/Ideias]].
