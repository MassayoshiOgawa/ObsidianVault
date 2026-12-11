---
tipo: decisões
status: arquivado
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox, decisões, place2-testes]
---
> 📦 **ARQUIVADO (2026-12-10).** Este é o projeto de **testes** `Place2` (fase de estudo). **Não é o jogo Base Invaders**, que é um projeto novo e separado ([[14 - Projetos/Base Invaders/00 - Visão Geral]]). Mantido só como referência de técnicas e sistemas já testados; nada daqui vale para o Base Invaders sem o usuário pedir.

# Decisões · Place2 (testes)

Registro das decisões importantes (mais recente embaixo). **Não reabra uma decisão sem o usuário pedir.** Nova decisão: próximo ID, mesma tabela.

| ID | Data | Decisão | Motivo | Notas afetadas |
|---|---|---|---|---|
| D-001 | 2026-12-10 | Um único Vault para todos os jogos Roblox, com projetos em `14 - Projetos` | Conhecimento geral é reaproveitado entre jogos | [[README]] |
| D-002 | 2026-12-10 | Toda UI usa Scale (nunca Offset), `UIAspectRatioConstraint` e `AnchorPoint` 0.5,0.5 quando centralizada | Responsividade em celular | [[03 - Interface (UI)/Regra de Ouro - Responsividade Mobile]] |
| D-003 | 2026-12-10 | Servidor decide colocação de blocos, dano e combo; cliente só envia intenção | Segurança e consistência | [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Construção em Grid]] |
| D-004 | 2026-12-10 | Todo sistema deve funcionar em PC **e** celular; adaptar um dispositivo sem alterar o fluxo que já funciona | O usuário viu outras IAs quebrarem o PC ao adaptar o mobile | [[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]] |
| D-005 | 2026-12-10 | Dispositivo decidido por `PreferredInput` (não `TouchEnabled`) | Notebooks com tela de toque | idem |
| D-006 | 2026-12-10 | Combate usa `Tool.Activated` no servidor, sem RemoteEvent nem LocalScript | Mais simples; serve a mouse e toque | [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Combate]] |
| D-007 | 2026-12-10 | Hitbox é uma caixa visível, parada no mundo, que nasce no marcador "Hit" da animação e detecta por ~0.15 s | Pedido do usuário (estilo Forsaken); janela curta evita dano repetido | idem |
| D-008 | 2026-12-10 | Todos os personagens são R6 (`StarterCharacter`) | Pedido do usuário: melhor para animações e sistemas | [[99 - Arquivo/Place2 (fase de testes)/02 - Arquitetura]] |
| D-009 | 2026-12-10 | Animação é uma animação real publicada; código só a toca | Pedido do usuário: movimento do corpo não é feito por código | [[05 - Animação/Animações de Combate (KeyframeSequence, IDs e Marcadores)]] |
| D-010 | 2026-12-10 | Todas as configurações de um sistema ficam em um ModuleScript `<Sistema>Config` | Pedido do usuário: ajustar dano, cooldown etc. em um só lugar | [[00 - Guias/07 - Convenções de Código]] |
| D-011 | 2026-12-10 | Vault em duas camadas: conhecimento geral (`01`–`13`) e projetos (`14`); guias em `00 - Guias`; nada é apagado nem movido | Memória autossuficiente para trocas de IA | [[README]], [[00 - Guias/02 - Onde Registrar Cada Coisa]] |
| D-012 | 2026-12-10 | Ideias ficam em um arquivo por projeto, com IDs e status, e nunca são apagadas | Pedido do usuário | [[00 - Guias/06 - Padrão de Ideias]] |
| D-013 | 2026-12-10 | O Vault **não** guarda cópia do código dos scripts; descreve os sistemas e o código vive só no Studio (resolve P-001) | Escolha do usuário; evita duplicação e cópia desatualizada | [[00 - Guias/04 - Como Adicionar um Sistema]] |
| D-014 | 2026-12-10 | `Place2` continua sendo o nome do projeto: o usuário está só testando e **avisará** quando for criar o jogo de verdade (resolve P-002) | Escolha do usuário; não renomear nem inventar nome antes disso | [[99 - Arquivo/Place2 (fase de testes)/00 - Visão Geral]] |
| D-015 | 2026-12-10 | O lugar está salvo **localmente** (arquivo no computador), não publicado (resolve P-003) | Resposta do usuário | [[99 - Arquivo/Place2 (fase de testes)/01 - Estado Atual]] |
| D-016 | 2026-12-10 | Todo texto que o jogador vê é em **inglês**, sem exceção; português só como tradução à parte, quando o usuário pedir uma tradução completa de um jogo terminado | Pedido do usuário | [[12 - Boas Práticas/Idioma dos Jogos (Tudo em Inglês)]] |
| D-017 | 2026-12-10 | **Anulada.** O nome Place2 (testes) não pertence a este projeto: o Place2 (testes) é um jogo novo, em outro lugar (projeto próprio em `14 - Projetos`). Este projeto foi arquivado | Esclarecimento do usuário | [[14 - Projetos/Base Invaders/03 - Decisões]] |

## Pendências de decisão (do usuário)
Nenhuma aberta. Resolvidas em 2026-12-10 (mantidas aqui como registro):

| ID | Pergunta | Resolução |
|---|---|---|
| P-001 | O Vault deve guardar uma cópia do código dos scripts? | ✅ Não. Ver D-013. Risco aceito: o código só existe dentro do arquivo do Studio, então vale manter cópias do arquivo |
| P-002 | Nome do jogo (hoje `Place2`) | ✅ Sem nome ainda; o usuário avisa. Ver D-014 (o jogo Place2 (testes) acabou sendo um projeto novo, D-017) |
| P-003 | O lugar será salvo local ou publicado? | ✅ Salvo local. Ver D-015 |
