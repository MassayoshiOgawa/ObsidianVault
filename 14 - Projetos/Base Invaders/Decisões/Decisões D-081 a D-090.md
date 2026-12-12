---
tipo: decisões
status: ativo
verificacao: n/a
criado: 2026-12-12
atualizado: 2026-12-12
resumo: Texto completo das decisões D-081 a D-090 do Base Invaders (data, decisão, motivo, notas afetadas)
tags: [roblox, decisões, base-invaders]
---
# Decisões D-081 a D-090 · Base Invaders

Índice com todas as decisões: [[14 - Projetos/Base Invaders/03 - Decisões]]. **Não reabra uma decisão sem o usuário pedir.** Mais recente embaixo.

| ID | Data | Decisão | Motivo | Notas afetadas |
|---|---|---|---|---|
| D-081 | 2026-12-12 | **Usuário disse (2026-12-12):** o máximo é **5 bases por jogador, por enquanto**; haverá uma **aba de Saves**, onde o jogador **escolhe o nome e a cor de cada save** para achar o que quer carregar; ao carregar uma base, **todas as portas ficam fechadas e as armas recarregadas**. Sobre o que conta como inventário hoje ele não soube dizer e pediu para eu seguir com o que achar melhor, pensando no ponto final. **Eu escolhi:** guardar as armas que o jogador tem agora (por nome), sem munição; salvar também a cor e o nome do save; tela e detalhes visuais seguem o estilo aprovado (D-069). **Não dito:** qual save carrega ao entrar (proposta: o último usado); se o jogador pode apagar e renomear depois (proposta: sim). | Usuário | [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]] |
| D-082 | 2026-12-12 | **Eu escolhi (a partir de D-080 e D-081):** um DataStore (`BaseSaves_v1`) com uma chave de resumo por jogador e uma chave por save; o save em uso é gravado sozinho a cada 60 s (só se mudou), ao sair e ao fechar o servidor; ao entrar carrega o **último save em uso**; antes de carregar outro save a base atual vai para o save em uso; apagar o save em uso não o recria até a base mudar; nada é gravado se o resumo não pôde ser lido; carregar confere só o formato (sem as regras de colocação) e pula o que for inválido; nome com filtro de texto do Roblox; a janela SAVES usa o estilo D-069 (módulo `UIStyle`) e pede **dois toques** para carregar, salvar por cima ou apagar. Números a 0,001 stud e orientação em 24 giros (substitui o `yaw` de D-037). **Testado** só em memória (acesso às APIs do Studio desligado); falta o DataStore real, o sair e voltar e o celular. **Não dito:** trava de sessão entre servidores (Fase 7) e plataforma própria por jogador (lobby). | Eu escolhi | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Salvar e Carregar Bases]], [[14 - Projetos/Base Invaders/Sistemas/Construção - Regras e Dados]] |
