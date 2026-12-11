---
tipo: handoff
status: ativo
verificacao: não-verificado
projeto: Base Invaders
numero: 3
criado: 2026-12-11
atualizado: 2026-12-11
resumo: Handoff nº 3 do Base Invaders: Fase 1 validada, porta funcional e estilo Reticle do prompt prontos; próximo passo é a mina (Fase 2); detalhes técnicos na parte 2
tags: [roblox, handoff, continuidade, base-invaders]
---
# Handoff atual · Base Invaders (nº 3)

> **Se você é uma IA abrindo um chat novo:** esta nota resume as últimas conversas. Siga o [[00 - Guias/09 - Protocolo de Handoff]]: leia esta nota inteira, depois **a parte 2** ([[14 - Projetos/Base Invaders/Handoff/Handoff - Detalhes Técnicos]]: scripts do Studio, remotos, regras de validação, armadilhas de teste; leia **antes de mexer no Studio**), **confira o Studio e o Git** (o que está aqui pode ter mudado) e responda ao usuário com um resumo curto do que entendeu e do próximo passo. **Não reabra decisões.** Skills prontas: `vault-roblox` e `roblox-implementar-testar`.

## Em uma frase
**Fase 1 (construção) validada pelo usuário em 2026-12-11.** Estamos na **Fase 2 (itens da base)**: a **porta funcional** e o **estilo principal do ProximityPrompt (Reticle)** estão prontos. **Próximo passo: a mina** (detectar pisada, explodir, dano, respawn).

## O que foi feito nesta rodada (mais recente primeiro)
- **Cores dos prompts da porta** (D-058): abrir/fechar branco; trancar verde quando o jogador pode usar, vermelho (com transição) quando está trancada do outro lado.
- **Prompts da porta reposicionados** (D-057): trancar sobre a maçaneta e 30% menor (`PromptScale` 0,7); abrir 10% mais baixo.
- **Estilo Reticle** (D-056): escolhido entre 13 candidatos; sem piscada branca; guardado em `ReplicatedStorage/Prompt` (`PromptConfig`, `PromptTemplate`), desenhado pelo `PromptClient`. Nota: [[12 - Boas Práticas/Estilo do ProximityPrompt (Reticle)]].
- **Porta funcional** (D-055): E abre/fecha, F tranca/destranca só do mesmo lado, abre para um lado só, luz da trava. Nota: [[14 - Projetos/Base Invaders/Sistemas/Sistema - Porta]].
- **Fase 1 validada** (2026-12-11): PC e celular ok; z-fighting das árvores resolvido; Shape e treliça ok.
- **Adiados por pedido do usuário:** novos tipos de bloco (I-026), bloco quebrável e bloco de luz até existirem tiro e explosão (D-053), barra de Tools em inglês para antes do lançamento (D-054, Fase 11).
- **Ideias novas:** I-026 mais blocos, I-027 bloco quebrável com estágios, I-028 arrombar porta, I-029 lockpick, I-030 sistema de passivas (só ideia).

## Decisões novas deste handoff (D-052 a D-058; as anteriores estão no índice)
| ID | Resumo |
|---|---|
| D-058 | Cores dos prompts da porta (branco; verde ou vermelho) |
| D-057 | Prompts da porta: trancar sobre a maçaneta e menor; abrir mais baixo |
| D-056 | Estilo principal do prompt: Reticle, guardado em ReplicatedStorage/Prompt |
| D-055 | Porta funcional |
| D-054 | Barra de Tools em português: pendência para antes do lançamento |
| D-053 | Bloco quebrável e de luz depois de tiro e explosão |
| D-052 | Bloco quebrável: tiro e explosão, não estica, limitado por jogador, vida a decidir |
Índice completo: [[14 - Projetos/Base Invaders/03 - Decisões]].

## Estado do Studio e do Git
- **Studio:** lugar "Invasores da Base" (placeId 78887852201083), modo Edit. `studio_id` na hora: `3c6dc534-46d7-4cbc-9bfd-db9d078455b7` (pode mudar: `list_roblox_studios`). **O usuário precisa dar Ctrl+S** para guardar a porta, o `PromptClient` e o `PromptConfig` (eu nunca salvo). A **`porta exemplo`** do Workspace é do usuário e não funciona (sem as peças de prompt na folha); perguntar se apaga.
- **Vault (Git):** commit `13ea8e2` enviado ao GitHub em 2026-12-11 (porta, Reticle, ideias). Este handoff vem **depois**: conferir `git status`. Regra permanente: o usuário pede o commit; então `git add -A`, commit e `git push origin main` sem perguntar de novo.

## O que o usuário precisa fazer
- **Olhar o visual** dos prompts da porta (as duas miras ficam perto, 1,1 studs) e dizer se afasta ou compacta.
- **Testar a porta no celular** (prompts por toque) e decidir **som** da porta.
- Responder, **só na hora de implementar**: P-014 a P-018 (apagar devolve algo? teste de validação da base, câmera, números dos limites, itens em cima de um item movido).

## Próximo passo imediato
**Mina** (Fase 2). Antes de implementar, perguntar o que não foi dito: como detecta (pisada, raio), tamanho da explosão e dano, quem ativa (só atacantes?), respawn do item, limite por jogador (grade 2, já no `BuildConfig`), som e visual. Seguir o roteiro `roblox-implementar-testar` e registrar com `vault-roblox`. Fonte: [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]]. Depois: arame farpado, torreta, escuridão e luz, como o defensor compra os itens. O bloco quebrável entra **depois** da mina e do tiro (D-053).

## Cuidados deste momento
- Responder **em português**; o usuário **dita por microfone** (palavras trocadas; chama a IA de Claude, Cláudia ou Cláudio).
- Texto que o jogador vê: **inglês**. Vault: **português**. Perguntas de detalhe só na hora de implementar.
- **Nunca salvar nem publicar o lugar.** Se o Studio estiver em **Play que o usuário iniciou**, não pare: peça que ele pare (script só se edita fora do Play). Eu paro só o que eu iniciei.
- Novos prompts: clonar `ReplicatedStorage/Prompt/PromptTemplate` (mantém `Style = Custom`).
- Mapa do Projeto está com 14,5 KB (limite 16 KB): dividir antes de crescer.

## Perguntas abertas
P-014 a P-018 e P-019 (adiada). Tudo em [[14 - Projetos/Base Invaders/Perguntas e Pendências]].

## Leia depois (só se a tarefa pedir)
[[14 - Projetos/Base Invaders/01 - Estado Atual]] · [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]] · [[14 - Projetos/Base Invaders/Sistemas/Sistema - Porta]] · [[12 - Boas Práticas/Estilo do ProximityPrompt (Reticle)]] · [[00 - Guias/10 - Escala e Economia de Tokens]] · [[14 - Projetos/Base Invaders/Handoff/_Índice dos Handoffs]]
