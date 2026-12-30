---
tipo: guia
status: ativo
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-25
resumo: Porta de entrada para IAs: o que ler, onde registrar e as regras do projeto
tags: [vault, guia, onboarding, ia]
---
# 01 · Onboarding de IA

Documento de entrada. Depois dele você sabe **o que ler**, **onde registrar** e **o que atualizar**, sem o usuário precisar dizer a pasta.

## Passo 0: é um chat novo? `vault inicio` e o handoff
Rode **`vault inicio`** (cerca de 1 KB e sempre atual: fase, próximo passo, últimas mudanças, últimos IDs, Git). Se a tarefa mexe em script do Studio, siga a linha "Studio" que ele imprime (skill `roblox-economia-studio`: `_G.ler`, nunca `script_read` inteiro). Depois leia o **handoff do jogo em questão** com **`vault handoff-ler`** (um por jogo, mesma estrutura em todos: atual em duas partes; a pasta `Histórico/` **não se lê**; hoje [[14 - Projetos/Base Invaders/Handoff/Handoff]]; lista em [[14 - Projetos/_Índice]]): é o resumo das últimas conversas e diz o que ler depois. O handoff só muda quando o usuário pede, então pode estar atrás do `vault inicio`: se divergirem, vale o mais novo (e o Studio vale sobre os dois). Jogo não dito: descubra como no [[00 - Guias/09 - Protocolo de Handoff]]. **"Faça o handoff"**: guia 09.

## Passo 1: entenda o contexto (só o que a tarefa precisa)
**Não leia o Vault inteiro** (passa de 200 mil tokens e cresce; `vault saude` mede). Regras de economia: [[00 - Guias/10 - Escala e Economia de Tokens]] (buscar antes de ler; ler só a seção).
0. **Ferramenta primeiro:** `vault inicio`, `vault buscar`, `vault id` e `vault secao` acham o que precisa sem abrir notas inteiras; registrar também é por ela ([[00 - Guias/11 - Ferramenta do Vault]]).
1. **Chat novo:** Passo 0 (`vault inicio` + handoff).
2. **Precisa do estado detalhado** (o que está pronto, incompleto, problemas)? [[14 - Projetos/Base Invaders/01 - Estado Atual]], só quando o handoff não responder.
3. **Precisa de uma decisão?** Procure o ID ou a palavra no **índice** [[14 - Projetos/Base Invaders/03 - Decisões]] e abra **só** o arquivo da faixa. **Não reabra uma decisão sem o usuário pedir.**
4. **Precisa de um sistema?** [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]], depois a nota do sistema (só as seções necessárias). Para achar script, remoto ou tag: `vault codigo Nome` (a linha dele no Mapa de Código e onde mais é citado) ou o [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]] (uma parte por área).
5. **O que fazer agora / próximo passo:** só o [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]].
6. Primeira vez no Vault (sem handoff): [[README]] e a [[14 - Projetos/Base Invaders/00 - Visão Geral]].

## Passo 2: o que ler conforme a tarefa
| Sua tarefa | Leia antes |
|---|---|
| Criar um sistema novo | [[00 - Guias/04 - Como Adicionar um Sistema]], [[14 - Projetos/Base Invaders/02 - Arquitetura]], [[00 - Guias/07 - Convenções de Código]] |
| Alterar um sistema existente | A nota do sistema em `Sistemas/` (inteira) e os sistemas listados em "Dependências" e "Usado por" |
| Criar ou mexer em UI | [[03 - Interface (UI)/Regra de Ouro - Responsividade Mobile]] |
| Qualquer sistema em que o jogador interage | [[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]] |
| O usuário pergunta "qual o próximo passo?" ou "em que passo estamos?" | [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]]: leia só ele e responda com o primeiro item `[ ]` da fase atual |
| Registrar uma ideia do usuário | [[00 - Guias/06 - Padrão de Ideias]] |
| Registrar qualquer outra coisa | [[00 - Guias/02 - Onde Registrar Cada Coisa]] |
| Escrever uma nota | [[00 - Guias/03 - Padrão de Documentação]] |
| Terminar uma tarefa | [[00 - Guias/05 - Como Atualizar a Documentação]] |
| Procurar algo no Vault (ID, script, palavra) | [[00 - Guias/11 - Ferramenta do Vault]] (`vault buscar`, `vault id`, `vault codigo`) e [[00 - Guias/10 - Escala e Economia de Tokens]] (regra 1) |
| Abrir chat novo, ou o usuário pedir "handoff" | [[00 - Guias/09 - Protocolo de Handoff]] |
| Suspeitar que o Vault está desatualizado | [[00 - Guias/08 - Auditoria do Vault]] |

## Passo 3: regras inegociáveis do projeto
Cada regra vive em uma nota própria (fonte única). Leia a que se aplica:
- **UI:** Scale e `AnchorPoint` 0.5,0.5 se centralizado; a constraint de proporção é o usuário que põe (D-273): [[03 - Interface (UI)/Regra de Ouro - Responsividade Mobile]]. Reafirmada pelo usuário como regra do jogo em 2026-12-10 (D-017): **o jogo é jogável em celular e PC, e todo sistema se adapta ao dispositivo.**
- **Todo sistema funciona em PC e celular.** Ao adaptar um dispositivo, **não altere o fluxo que já funciona**; crie o novo ao lado e teste os dois: [[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]].
- **Todo jogo é 100% em inglês** (UI, itens, mensagens, tudo que o jogador vê). Português só se o usuário pedir uma tradução completa de um jogo terminado; o Vault e a conversa seguem em português: [[12 - Boas Práticas/Idioma dos Jogos (Tudo em Inglês)]].
- **Sem z-fighting:** duas faces **no mesmo plano** piscam; corrija sempre ([[12 - Boas Práticas/Peças Sem Sobreposição (Z-Fighting)]]) e, ao gerar modelos por código, siga [[12 - Boas Práticas/Gerar Modelos por Código Sem Z-Fighting]] sem esperar pedido.
- **Vault 100% em português (2026-12-11):** só nomes técnicos e textos do jogo em inglês; nunca colar saída de ferramenta sem traduzir; UTF-8; `vault auditar` depois de editar: [[12 - Boas Práticas/Idioma do Vault (Somente Português)]].
- **Tudo registrado no Vault (2026-12-11):** toda arquitetura de código, estrutura de jogo, sistema e mecânica deve ficar documentada, para o usuário poder pedir uma consulta e eu responder exatamente o que cada coisa faz. Ao criar ou mudar script, remoto, pasta, tag ou mecânica, atualizar a nota do sistema e o [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]] **no mesmo dia**.
- **Servidor decide** dano, colocação, validação. O cliente só envia intenção: [[06 - Código/Server Authority]], [[12 - Boas Práticas/Segurança e Anti-Exploit]].
- **Todos os jogadores usam R6**, configurado no Studio pelo usuário, **nunca por script** (D-003 em [[14 - Projetos/Base Invaders/03 - Decisões]]).
- **Animações não movem o corpo por código.** Código só toca animações publicadas: [[05 - Animação/Animações de Combate (KeyframeSequence, IDs e Marcadores)]].
- **Configurações em um ModuleScript** por sistema, para o usuário ajustar sem tocar na lógica.
- **Confirme as APIs antes de codar** (`get_best_practices` e docs oficiais). O Roblox muda e a memória do modelo pode estar desatualizada.
- **Não apague conteúdo do Vault nem do projeto** sem pedido explícito do usuário.

## Passo 4: trabalhe e registre
1. Antes de mexer no Studio, **confira o estado real** (Explorer, scripts). Se o Vault e o Studio divergirem, o Studio vale e o Vault precisa ser corrigido.
2. Ao terminar, siga [[00 - Guias/05 - Como Atualizar a Documentação]]. Editar nota também é pela ferramenta: `vault anexar` (texto no fim de uma seção), `vault trocar` (um trecho) e `vault script` (linha no Mapa de Código).
3. Se algo não puder ser verificado (Studio fechado, sem teste), escreva isso na nota. Nunca documente como pronto o que não foi testado.

## Passo 5: quando o usuário falar
| O usuário diz... | Você faz |
|---|---|
| "Tive uma ideia: ..." | Registra em `Ideias.md` do projeto ([[00 - Guias/06 - Padrão de Ideias]]) |
| "Aquela ideia X foi feita" / você a implementou | Muda o status para ✅ feita, com data. **Não apaga** |
| "Funcionou" / "está ótimo" | Marca o sistema como verificado pelo usuário (data) e atualiza o Estado Atual |
| "Decidi que..." | Registra em `03 - Decisões` |
| "Registre isso" sem dizer onde | Use [[00 - Guias/02 - Onde Registrar Cada Coisa]] |

## Se você perdeu o contexto no meio do trabalho
Releia **só** o [[14 - Projetos/Base Invaders/01 - Estado Atual]]. Ele diz o que estava sendo feito, o que está pendente e quais são os próximos passos.
