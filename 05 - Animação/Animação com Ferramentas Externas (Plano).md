---
tipo: plano
seção: 05 - Animação
tags: [roblox, animação, ferramentas-externas, plano]
status: planejado
verificacao: planejado; nada instalado ou verificado ainda
criado: 2026-12-10
atualizado: 2026-12-10
---
# Animação com ferramentas externas (plano)

**Contexto (2026-12-10):** as animações de soco feitas por script ficaram simples (a 2ª "estranha"). O usuário pretende **conectar softwares externos e instalar skills** para eu gerar animações melhores. Esta nota guarda o que já se sabe e o que registrar quando isso acontecer.

## Estado atual das opções
| Opção | O que é | Limite conhecido |
|---|---|---|
| Script que monta `KeyframeSequence` | Foi o usado | Animação simples, só rotações |
| `generate_animation` (Studio) | IA gera clipe a partir de texto | Gera **R15+**; publica na conta do usuário; não edita, só gera de novo |
| Animation Editor (Studio) | Edição manual | Trabalho manual |
| Skill `keywright` (apareceu como skill disponível) | Fluxo de animador com ferramentas MCP próprias (inspecionar rig, editar, pré-visualizar, validar, salvar) | **Não testada**; confirmar o que exige antes de usar |
| Outros softwares externos | A definir pelo usuário | — |

## Regras para quando conectar ferramentas externas
1. **Ler a skill/documentação antes** de usar (regra do cofre: confirmar APIs antes de codar).
2. Rig do projeto: **R6** (todos os personagens). Conferir se a ferramenta exporta R6 ou se exige R15.
3. Toda animação precisa de: marcador `Hit` no pico do golpe, prioridade `Action`, sem loop (golpes).
4. Fluxo final continua o mesmo: publicar → id no `CombatConfig` ([[05 - Animação/Animações de Combate (KeyframeSequence, IDs e Marcadores)]]).
5. Publicar na conta do usuário é ação externa: **confirmar antes**.
6. Registrar aqui, depois de testado e aprovado pelo usuário: nome da ferramenta, como instalar/conectar, o que funcionou, limites e exemplos.

## A preencher depois
- [ ] Ferramenta(s) escolhida(s)
- [ ] Como conectar/instalar
- [ ] Fluxo testado com sucesso
- [ ] Problemas e soluções

Relacionados: [[05 - Animação/Rigs e Joints]], [[06 - Código/Sistema de Combate - Arquitetura Base]]
