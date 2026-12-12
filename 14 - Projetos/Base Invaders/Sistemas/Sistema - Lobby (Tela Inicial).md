---
tipo: sistema
status: implementado
verificacao: parcial
criado: 2026-12-12
atualizado: 2026-12-12
resumo: Tela do lobby (só interface, sem funções): ATTACK, BUILD BASE, LOADOUT, RANKED, painel da party, lista de jogadores, barra de status; copiada da imagem de referência; hover, intro e layout de celular com abas
tags: [roblox, sistema, base-invaders]
---
# Sistema - Lobby (Tela Inicial)

![Imagem de referência do lobby](<../Imagens/Lobby - Referência (ChatGPT).png>)

## O que o usuário pediu (2026-12-12, D-093)
- O lobby é **só uma tela** (D-039, D-084). Ele pediu um prompt para o ChatGPT desenhar a tela; depois pediu ao ChatGPT **formas de paralelogramo** e um botão **LOADOUT** (haverá habilidades e passivas, I-053), e gostou do resultado (imagem acima).
- Pediu para **replicar a imagem o mais fiel possível, sem mudar as cores**, responsiva em todos os aparelhos, **só a interface** (no máximo hover e outras animações), **sem funções** (nada de matchmaking, party ou loadout por enquanto).
- Pediu que eu treine e registre técnicas de UI no Vault (ver [[03 - Interface (UI)/Técnica - Formas Inclinadas e Tela Única]]).

## Resultado (2026-12-12)
**Sucesso:** o usuário viu a tela no Studio e disse que ficou **idêntica à imagem, muito boa e responsiva**, e que a IA ficou muito boa em montar UI (D-094). Ele já salvou o lugar. O método está em [[03 - Interface (UI)/Técnica - Formas Inclinadas e Tela Única]]: repetir em telas novas.

## Onde está
- Place do lobby: placeId `104096778273519` (mesma experiência). Tudo em `StarterGui`: `LobbyBackground` (fundo de tela cheia), `LobbyGui` (a tela) com `LobbyUIConfig` (valores) e `LobbyUIController` (só aparência e movimento).
- **Tela única de 1672x941** (o tamanho da imagem): `LobbyGui.Canvas` com `UIAspectRatioConstraint` 1,777; cada peça está nas **mesmas coordenadas da imagem**, convertidas para Scale. `ScreenInsets = CoreUISafeInsets`, então nada fica embaixo dos botões do Roblox no topo.

## Cores (tiradas da imagem, pixel a pixel)
Fundo 10,10,10 com grade 18 a cada 94 px; barra do topo e corpo do BUILD 37,37,37; amarelo 246,202,0; azul do LOADOUT 0,135,250; vermelho 222,44,36; RANKED 40,40,40 com borda 58; borda dos painéis 64; linhas 30; linhas de game pass 36; barra de status 57; diamante 8,46,49 com a faceta do meio 12,29,33. **Diferem da paleta D-069** (amarelo 255,194,32 etc.): no lobby vale a imagem (D-093).

## Fontes
Títulos inclinados (logo, ATTACK, LOADOUT, RANKED): **Kanit Heavy Italic**; BUILD BASE: Kanit Heavy; títulos de painel e botões pequenos: Oswald Bold; nomes, números e legendas: Roboto Mono. Testei 12 famílias; só Montserrat, Roboto, RobotoCondensed, TitilliumWeb e Kanit têm itálico de verdade.

## Animações (LobbyUIController, valores em LobbyUIConfig)
- **Hover** nos 4 botões grandes: o conteúdo sobe 14 px para a direita e clareia; a **sombra preta fica parada** atrás (dá profundidade). **Toque/clique**: afunda um pouco.
- Botões pequenos (KICK, INVITE, LEAVE PARTY, abas): clareiam no hover, escurecem ao apertar.
- **Entrada**: botões deslizam da esquerda em sequência, painéis da direita, topo de cima, status de baixo.
- Listras de alerta andando devagar; diamante flutuando; barra de rolagem da lista acompanha a rolagem.
- Nome e foto do jogador reais (só exibição). Moedas `1,250`, amigos e jogadores da lista são **texto de exemplo**.

## Celular
Em tela de toque com área útil abaixo de 560 pontos de altura: o diamante some, PARTY e ONLINE ficam **no mesmo lugar, 1,6x maiores**, trocados por **duas abas** (PARTY / ONLINE). Para testar no PC: atributo `ForcePhone = true` no `LobbyGui`.

## Testes (2026-12-12, Studio)
- Edição e Play: tela igual à imagem (fotos comparadas), sem erro de script; hover no ATTACK com mouse real; abas e rolagem da lista no modo celular (forçado, numa janela de 625x314, tamanho de celular deitado).
- **Não testado:** celular de verdade (nem o emulador de dispositivos), tablet, telas ultralargas, o usuário ainda não viu.
- Aviso no console no Play: `Font family Kanit failed to load: Temp read failed`, mas a fonte apareceu certa; ficar de olho.

## Não dito e pendências
- **Tamanho de toque no celular:** num celular deitado pequeno, KICK e INVITE ficam com uns 17 pontos de altura (o recomendado é 44); os 4 botões grandes passam de 50. Melhorar exige um layout próprio de celular.
- O que cada botão faz (ATTACK, BUILD BASE, LOADOUT, RANKED, KICK, INVITE, LEAVE) vem com a lógica da Fase 6 e 7.
- O place do lobby é **uma cópia inteira do place das ilhas** (mapa, scripts, BuildGui, SaveGui); falta decidir se limpo.
- A ponta direita da faixa de listras é reta (na imagem é inclinada).

## Prompt usado (primeira versão, antes das formas de paralelogramo e do LOADOUT)
Medidas propostas na época (tela 1920x1080): barra do topo 80 px; coluna esquerda 560 px com ATTACK 560x130, BUILD BASE 560x130 e RANKED 560x90; party à direita 520 px com 4 espaços de 84 px, 2 travados por game pass e LEAVE PARTY; lista de jogadores com INVITE; toque mínimo 44 px. O texto do prompt (em inglês, para o ChatGPT) pedia: estilo de placa de alerta industrial, cantos retos, cores sólidas sem degradê nem brilho, paleta grafite e amarelo, fontes Oswald e Roboto Mono, diamante ciano apagado ao centro, e os mesmos textos da tela.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
