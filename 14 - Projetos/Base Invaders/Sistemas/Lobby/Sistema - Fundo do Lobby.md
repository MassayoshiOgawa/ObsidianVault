---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2027-01-01
atualizado: 2027-01-01
resumo: Câmera girando em volta de uma base de exibição atrás da tela do lobby
tags: [roblox, sistema, base-invaders]
---
# Sistema - Fundo do Lobby

## Como funciona (D-356)
- `Workspace/LobbyScenery`: ilha principal, árvores, arbustos e `DisplayBase` (base vazia de madeira, pedra e vidro). Cópia sem scripts e sem colisão, sempre carregada (`Persistent`), a 12000 studs de altura, longe da mesa do LOADOUT (4000).
- `LobbyView` gira a câmera: volta de 16 s, distância 100, altura 60, blur 18. Os valores ficam no começo do script.
- `LobbyBackground/Fill` é o escuro: metade transparente no lobby e todo preto com o LOADOUT aberto.

## Testado (2027-01-01)
Volta medida em 16,0 s, 60 fps no PC do usuário, abrir e fechar o LOADOUT, abrir SETTINGS, 0 erros. Não testado em celular.

## Bonecos andando no cenário (D-380)

- 5 bonecos R6: 2 começam dentro da base e 3 fora; cada volta tem cerca de 10 s dentro e 10 s fora. Medido: 9,8 a 9,9 s dentro, 12,8 a 16,2 studs por segundo, nenhuma peça atravessada nas 5 rotas.
- As peças do cenário não respondem a raios (raycast): a altura do boneco sai da borda do piso, guardada na rota.
- Aparência: os 5 maiores doadores; enquanto faltar, as contas 156, 2, 3, 261 e 1.
- Rodam só no cliente (`SceneryBots`), sem colisão.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas - Planejado]]
