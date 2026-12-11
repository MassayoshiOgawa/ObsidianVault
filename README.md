# Roblox Studio Vault

Memória técnica de longo prazo dos jogos Roblox do usuário. Serve a humanos e a IAs: uma IA **sem nenhum contexto anterior** deve conseguir assumir o desenvolvimento lendo apenas este repositório.

> **Chat novo?** leia primeiro o **handoff do jogo** (um por jogo; lista em [14 - Projetos](14%20-%20Projetos/_%C3%8Dndice.md); hoje: [Base Invaders](14%20-%20Projetos/Base%20Invaders/Handoff/Handoff.md)).
>
> **Se você é uma IA:** comece por [Onboarding de IA](00%20-%20Guias/01%20-%20Onboarding%20de%20IA.md). É o único documento que você precisa abrir primeiro.

## Como o Vault está organizado

O Vault tem **duas camadas**:

| Camada | Pastas | Conteúdo |
|---|---|---|
| **Conhecimento geral de Roblox** | `01` a `13` | Técnicas, boas práticas e referências reaproveitáveis em qualquer jogo |
| **Projetos** | `14 - Projetos/<Jogo>/` | Tudo de um jogo específico: sistemas, estado atual, decisões e ideias |
| **Guias do Vault** | `00 - Guias/` | Como ler, registrar, atualizar e auditar o Vault |
| **Apoio** | `_Templates/`, `99 - Arquivo/` | Modelos de nota e conteúdo descontinuado |

## Navegação

**Guias**
- [Onboarding de IA](00%20-%20Guias/01%20-%20Onboarding%20de%20IA.md)
- [Onde Registrar Cada Coisa](00%20-%20Guias/02%20-%20Onde%20Registrar%20Cada%20Coisa.md)
- [Padrão de Documentação](00%20-%20Guias/03%20-%20Padr%C3%A3o%20de%20Documenta%C3%A7%C3%A3o.md)
- [Como Adicionar um Sistema](00%20-%20Guias/04%20-%20Como%20Adicionar%20um%20Sistema.md)
- [Como Atualizar a Documentação](00%20-%20Guias/05%20-%20Como%20Atualizar%20a%20Documenta%C3%A7%C3%A3o.md)
- [Padrão de Ideias](00%20-%20Guias/06%20-%20Padr%C3%A3o%20de%20Ideias.md)
- [Convenções de Código](00%20-%20Guias/07%20-%20Conven%C3%A7%C3%B5es%20de%20C%C3%B3digo.md)
- [Auditoria do Vault](00%20-%20Guias/08%20-%20Auditoria%20do%20Vault.md)
- [Escala e Economia de Tokens](00%20-%20Guias/10%20-%20Escala%20e%20Economia%20de%20Tokens.md) (regras para o Vault crescer sem gastar tokens)
- [Protocolo de Handoff](00%20-%20Guias/09%20-%20Protocolo%20de%20Handoff.md) (resumo para o próximo chat; **um handoff por jogo**, em `14 - Projetos/<Jogo>/Handoff/Handoff.md`)

**Outros**
- [Conhecimento geral de Roblox](00%20-%20In%C3%ADcio.md): mapa das seções 01 a 13
- [Regras gerais do cofre](_LEIA-PRIMEIRO%20-%20Regras%20do%20Cofre.md)
- [Índice de projetos](14%20-%20Projetos/_%C3%8Dndice.md)

## Projetos ativos

| Projeto | Visão geral | Estado atual | Sistemas | Ideias |
|---|---|---|---|---|
| **Base Invaders** (jogo principal) | [Visão Geral](14%20-%20Projetos/Base%20Invaders/00%20-%20Vis%C3%A3o%20Geral.md) | [Estado Atual](14%20-%20Projetos/Base%20Invaders/01%20-%20Estado%20Atual.md) | [Sistemas](14%20-%20Projetos/Base%20Invaders/Sistemas/_%C3%8Dndice%20dos%20Sistemas.md) | [Ideias](14%20-%20Projetos/Base%20Invaders/Ideias/Ideias.md) |
| Place2 (testes, arquivado) | [Visão Geral](99%20-%20Arquivo/Place2%20(fase%20de%20testes)/00%20-%20Vis%C3%A3o%20Geral.md) | [Estado Atual](99%20-%20Arquivo/Place2%20(fase%20de%20testes)/01%20-%20Estado%20Atual.md) | [Sistemas](99%20-%20Arquivo/Place2%20(fase%20de%20testes)/Sistemas/_%C3%8Dndice%20dos%20Sistemas.md) | [Ideias](99%20-%20Arquivo/Place2%20(fase%20de%20testes)/Ideias/Ideias.md) |

## Princípios

1. **O estado real manda.** A documentação reflete o que existe no Studio, não o que foi planejado.
2. **Uma informação, um lugar.** Os demais documentos apenas linkam para ela.
3. **Nada é apagado.** O que sai de uso vai para `99 - Arquivo` ou ganha status `desatualizado` ou `descontinuado`.
4. **Incerteza é declarada.** O que não foi verificado é marcado como tal.
