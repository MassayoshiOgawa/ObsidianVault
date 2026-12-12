---
tipo: decisões
status: ativo
verificacao: n/a
criado: 2026-12-12
atualizado: 2026-12-12
resumo: Texto completo das decisões D-091 a D-100 do Base Invaders (data, decisão, motivo, notas afetadas)
tags: [roblox, decisões, base-invaders]
---
# Decisões D-091 a D-100 · Base Invaders

Índice com todas as decisões: [[14 - Projetos/Base Invaders/03 - Decisões]]. **Não reabra uma decisão sem o usuário pedir.** Mais recente embaixo.

| ID | Data | Decisão | Motivo | Notas afetadas |
|---|---|---|---|---|
| D-091 | 2026-12-12 | **Usuário disse (2026-12-12):** a **cor do diamante está boa como está** (ciana, 0,1,1); variações virão depois por skins e por uma ferramenta de trocar cor (ideia I-056); os **baús de riqueza (I-055) ficam só como conceito**, sem responder as perguntas agora. | Usuário | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Salvar e Carregar Bases]] |
| D-092 | 2026-12-12 | **Usuário disse (2026-12-12):** criou o place novo para o lobby; o Studio não deixou trocar o nome e ele aparece como "Local de napoleandrouw: 12122026_1". **Conferi:** o place do lobby tem **placeId 104096778273519** e está na **mesma experiência** (universeId 10784126123) do place das ilhas (placeId 78887852201083), então o teleporte entre os dois funciona e os dois compartilham o DataStore (`BaseSaves_v1`). Studio do lobby: id `243fc73e-0322-4ba2-8f50-76eb39adf433`. O nome é só visual; pode ser trocado depois no site do Roblox (Creator Hub, Places), sem pressa. **Não dito:** se o lobby será o place inicial da experiência (o que abre primeiro quando alguém entra); isso se muda nas configurações da experiência. | Usuário | [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]] |
| D-093 | 2026-12-12 | **Usuário disse (2026-12-12):** a tela do lobby segue a **imagem gerada pelo ChatGPT** (formas de paralelogramo; guardada em `Imagens/Lobby - Referência (ChatGPT).png`), **o mais fiel possível e sem mudar as cores**; tem um botão **LOADOUT** (por causa das habilidades e passivas, I-053); a tela tem de ser **responsiva em todos os aparelhos**; por enquanto **só interface** (hover e animações permitidos), **sem funções** de matchmaking, party ou loadout; e pediu que eu registre o que aprender de UI. **Eu escolhi:** as cores medidas na imagem valem para o lobby (diferentes da paleta D-069 do SaveGui); tela única de 1672x941 com proporção fixa e `CoreUISafeInsets`; fontes Kanit Heavy Italic, Oswald Bold e Roboto Mono; no celular, PARTY e ONLINE viram duas abas num painel 1,6x maior e o diamante some; nome e foto do jogador reais, moedas e listas com texto de exemplo. **Não dito:** o que cada botão faz; se o place do lobby (cópia do das ilhas) deve ser limpo; layout próprio de celular para toques de 44 pontos. | Usuário | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Lobby (Tela Inicial)]], [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código - Lobby]] |
| D-094 | 2026-12-12 | **Usuário disse (2026-12-12):** a tela do lobby ficou **idêntica à imagem de referência, "muito boa" e responsiva**; foi um **sucesso** e ele notou que a IA **ficou muito boa em montar UI**; ele já **salvou o jogo (Ctrl+S)**. **Registrado como boa prática:** o método que funcionou foi medir a imagem com Python (cores e posições exatas), tela única de 1672x941 em Scale, paralelogramos com recorte e fontes itálicas reais (técnica em `03 - Interface (UI)`). Repetir esse método em toda tela copiada de imagem. **Continua aberto:** o que cada botão faz, limpar o place do lobby (cópia das ilhas) e o layout próprio de celular para toques de 44 pontos. **Amanhã:** continuar o lobby (dar função aos botões). | Usuário | [[14 - Projetos/Base Invaders/Sistemas/Sistema - Lobby (Tela Inicial)]], [[03 - Interface (UI)/Técnica - Formas Inclinadas e Tela Única]] |
