---
tipo: sistema
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-30
atualizado: 2026-12-31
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
Guardar tudo em `ServerStorage/RobuxImages` (D-333): é o modelo das próximas Game Passes. Só os pedestais e o script podem sair.

## Testado
As 10 abrem no pedestal certo, círculo 918 x 918, X fecha, 230 a 446 peças visíveis em cada.

O aviso `E VIEW IMAGE` foi visto na janela do Studio.

## Imagens da doação de 25.000 (D-327)

Mais 5 pedestais na mesma vitrine, verdes, com o número e o símbolo de Robux à direita: 1 BANKNOTES, 2 EMERALD, 3 ROYAL CROWN, 4 TREASURE CHEST, 5 GREEN RAYS (`ServerStorage/RobuxImages/Donation1` a `Donation5`). O usuário escolhe, fotografa e põe no produto.

## Guardar sempre: receita do estilo (D-333)

`ServerStorage/RobuxImages` **fica no jogo** (pedido do usuário): as próximas Game Passes seguem este estilo.
- **Anel:** 4 discos, um dentro do outro (100%, 98,8%, 96,4% e 92% do círculo): linha escura, anel claro em degradê, anel escuro em degradê, linha escura. O desenho ocupa 90,6%.
- **Desenho:** tudo na mesma grade de pixels (80 x 80 nas capas de doação); fundo em degradê; contorno escuro em volta de cada objeto; três tons por objeto.
- **Capas de doação:** `RobuxImages/CoverMaker` desenha as 5: notas em cima, faixa no meio com o símbolo do Robux colado à esquerda do número, maço em 45 graus embaixo. Verdes tirados do símbolo verde do Robux (`14b314`). Cabe até 100,000. Uso: `require(CoverMaker:Clone()).draw(circulo, estilo, "25,000")`.
- **Pedestais:** `Workspace/VitrineImagensRobux`; a tecla E abre, o X fecha. As capas antigas estão em `OldTemplates_Backup/CapasDoacao_D317`.
- **Na SHOP (D-331):** item vendido por produto mostra a imagem do produto; os outros, a do passe.

## Capa final das doações (D-340, 2026-12-31)

Escolhida a nº 4 (torres) com o fundo da nº 5 e bordas lisas. Seis imagens `DonationFinal1` a `DonationFinal6` (10, 50, 250, 1.000, 25.000 e 100.000 Robux) em pedestais separados em `Workspace/VitrineImagensRobux`. Os seis abriram com E no Play.

**D-341:** aprovada, com a pilha crescendo por valor: 10 = 2 moedas, 50 = 4, 250 = 7, 1.000 = 14, 25.000 = 20, 100.000 = 28. Tabela `PILES` no `RobuxCoverMaker`; `draw(círculo, 11, "250", 3)`: o último número é o tamanho da pilha (1 a 6).

## Arquivado (D-343, 2026-12-31)

As imagens saíram da Vitrine para `ServerStorage/OldTemplates_Backup/Vitrine_antes_D343`, com o `RobuxImagesServer`. As capas guardadas em `ServerStorage/RobuxImages` continuam lá.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas - Planejado]]
