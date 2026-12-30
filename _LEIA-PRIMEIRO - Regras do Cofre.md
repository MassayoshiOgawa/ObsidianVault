---
tipo: regras
resumo: Regras gerais do cofre: onde colocar cada coisa e regras de ouro
tags: [roblox, regras, leia-primeiro]
status: ativo
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-25
---
# LEIA PRIMEIRO: regras do cofre

Esta nota é a referência de como o cofre funciona. Quem for adicionar ou mudar conteúdo (você ou uma IA) deve seguir estas regras antes de criar qualquer nota.

> **Atenção:** a árvore de decisão oficial de onde registrar está em [[00 - Guias/02 - Onde Registrar Cada Coisa]] e vale sobre a tabela abaixo (que é um resumo da primeira versão do Vault). Porta de entrada para IAs: [[00 - Guias/01 - Onboarding de IA]].

## 1. Onde colocar cada coisa (resumo)

| Se for... | Vai para |
|-----------|----------|
| Conceito ou técnica do Roblox | a seção temática (01 a 12) |
| Regra transversal de boa prática | [[12 - Boas Práticas/_Índice|12 · Boas Práticas]] |
| Passo a passo de uma técnica | nota na seção, usando o template *Nota de Técnica* |
| Imagem de referência | `13 - Referências Visuais/Prints/<categoria>/` + nota com o template *Print de Referência* |
| Código reutilizável já testado | `06 - Código/Snippets/` |
| Algo de um jogo específico | `14 - Projetos/<Jogo>/` (ver guia 02) |
| Conteúdo obsoleto | `99 - Arquivo/` (mover, nunca apagar) |

> **Handoff:** o resumo das últimas conversas fica em `14 - Projetos/<Jogo>/Handoff/Handoff.md` (**um por jogo**); um chat novo lê o do seu jogo primeiro ([[00 - Guias/09 - Protocolo de Handoff]]).

## 2. Regras de ouro
1. **Fonte única.** Cada regra existe em uma nota só. As outras notas apenas linkam para ela. A regra de UI está em [[03 - Interface (UI)/Regra de Ouro - Responsividade Mobile]].
2. **Procure antes de criar.** Busque no cofre (Ctrl+Shift+F) para não duplicar uma nota.
3. **Toda nota nova** usa template, entra no `_Índice` da seção e tem pelo menos um link de volta.
4. **Não apague conteúdo do usuário.** Mova para `99 - Arquivo`.
5. **Confirme APIs antes de codar.** O Roblox muda com frequência. Use as best practices do Roblox ou a documentação oficial antes de escrever código que use uma API.
6. **Nomes.** Pastas numeradas no formato `NN - Nome`. Notas com título descritivo em português.
7. **Skills citadas** (ex.: `roblox-ui`) dependem das skills instaladas. Se não existirem, use a documentação oficial.

## 2b. Todo sistema interativo precisa prever mobile
Qualquer sistema em que o jogador aponta para o mundo (construir, selecionar, mirar, interagir) deve ter fluxo de toque desde o início. Siga [[12 - Boas Práticas/Mobile - Input por Toque em Sistemas Interativos]] e o checklist dela antes de dar o sistema por pronto. Ao adaptar para outro dispositivo, **não altere o fluxo que já funciona**: crie o novo ao lado, com estado e guarda de modo próprios, e teste os dois ([[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]]).

## 3. Exceções à regra de UI
A regra "todo elemento de UI tem UIAspectRatioConstraint e Size só com Scale" não deve ser aplicada cegamente. Desde a D-273 (2026-12-25) o Claude **não coloca** a constraint: quem coloca é o usuário, e o Claude o lembra. Exceções e cuidados:
- **Filhos de UIListLayout / UIGridLayout:** o layout controla posição e tamanho.
- **Frames de tela cheia** (Size 1, 1 em Scale): normalmente não precisam de constraint de proporção.
- **Textos:** use TextScaled ou UITextSizeConstraint. A constraint só se o texto estiver dentro de uma caixa de proporção fixa.
- **Elementos com AutomaticSize:** podem conflitar com a constraint. Decida caso a caso.
- **Ícones de tamanho fixo por design:** use UISizeConstraint para limitar o tamanho.
- Em caso de dúvida, teste no Device Simulator.

## 4. Status de verificação

**Verificado nas best practices e docs do Roblox (2026-12-10):**
- Regra de UI: Scale, AnchorPoint, UIAspectRatioConstraint
- Server Authority, Input Action System, Procedural Models
- UI Styling, Audio API, Animation Graphs, Character Controller Library
- Itens aleatórios pagos (PolicyService)
- Sistema de construção em grid e painel preto e branco (testados no Studio em 2026-12-10)

**Escrito de conhecimento geral, confirmar antes de usar:**
- Atalhos do Studio, atalho do MicroProfiler
- Iluminação, terreno, padrões Luau, ferramentas (Selene, Luau-LSP)
- DataStore, Versionamento, Thumbnail, Checklist de lançamento

Ao confirmar um item da segunda lista, mova-o para a primeira e registre a data.

- **Sistema de combate (versão simples):** arquitetura em [[06 - Código/Sistema de Combate - Arquitetura Base]], testado em Play e validado pelo usuário (2026-12-10). Animações de combate: [[05 - Animação/Animações de Combate (KeyframeSequence, IDs e Marcadores)]]. Ferramentas externas de animação: só planejado ([[05 - Animação/Animação com Ferramentas Externas (Plano)]]), nada verificado.
- **Regra do usuário:** todo sistema deve funcionar em PC **e** celular; teste os dois.
- **Regra do usuário:** todo jogo é feito **inteiramente em inglês**, sem exceção; português só como tradução à parte, quando o usuário pedir. Ver [[12 - Boas Práticas/Idioma dos Jogos (Tudo em Inglês)]].

## Relacionados
- [[00 - Início]]
- [[12 - Boas Práticas/Convenções de Nomes]]