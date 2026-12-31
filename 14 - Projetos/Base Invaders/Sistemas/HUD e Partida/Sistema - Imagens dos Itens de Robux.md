---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-30
atualizado: 2026-12-30
resumo: 10 imagens redondas na Vitrine para o usuário fotografar e usar nos itens de Robux (D-317)
tags: [roblox, sistema, base-invaders]
---
# Sistema - Imagens dos Itens de Robux

## O que é (D-317, 2026-12-30)
- 2 imagens para cada item: SAVE RECOVERY, CUSTOM KILL SOUND, EXTRA SAVE SLOT, MORE RECOVERY STORAGE, BIGGER PARTY.
- Pedestais em `Workspace/VitrineImagensRobux`; E abre, X (direita, no meio) fecha. Telas em `ServerStorage/RobuxImages`; `ServerScriptService/RobuxImagesServer` copia só para quem apertou.
- Borda igual em todas: cinza, azul com rebites, amarelo dourado. Círculo = 85% da altura da tela (918 px em 1080).

| Item | Imagem 1 | Imagem 2 |
|---|---|---|
| SAVE RECOVERY | Boia com disquete | Disquete saindo da lixeira |
| CUSTOM KILL SOUND | Caveira com fones | Caixa de som com caveira |
| EXTRA SAVE SLOT | Pilha de disquetes e + | Lista de saves com linha nova |
| MORE RECOVERY STORAGE | Baú com disquetes e + | Discos de dados com setas e + |
| BIGGER PARTY | Três amigos, coroa e + | Quatro no muro, o quarto dourado |

## Depois de escolher
Não faz parte do jogo: apagar os pedestais, o script e `ServerStorage/RobuxImages`.

## Testado
As 10 abrem no pedestal certo, círculo 918 x 918, X fecha, 230 a 446 peças visíveis em cada.

O aviso `E VIEW IMAGE` foi visto na janela do Studio.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas - Planejado]]
