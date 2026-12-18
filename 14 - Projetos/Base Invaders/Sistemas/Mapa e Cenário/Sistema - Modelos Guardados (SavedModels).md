---
tipo: sistema
status: ativo
verificacao: n/a
criado: 2026-12-17
atualizado: 2026-12-18
resumo: Pasta ReplicatedStorage/SavedModels: modelos da Vitrine que o usuário achou interessantes, guardados para skin ou outro uso; como guardar e usar (D-209).
tags: [roblox, sistema, base-invaders]
---
# Sistema - Modelos Guardados (SavedModels)

## Regra do usuário (2026-12-17)
Quando o usuário pedir **"salvar um modelo"** (da Vitrine), o modelo vai para `ReplicatedStorage/SavedModels`. Serve para usar como skin ou outro uso depois. Os originais **continuam** na Vitrine (nada é apagado).

## Estrutura
`ReplicatedStorage/SavedModels/<Categoria>/<Modelo>`. Uma subpasta por categoria (`EscapeDoors`, `Trapdoors`; nova categoria = nova subpasta).
Cada cópia é um `Model` limpo: sem scripts, sem tags, sem placa/número (`Sign`, `SignFoot` removidos) e com atributos:
- `Source`: caminho do original na Vitrine.
- `Concept`: a ideia do Vault (I-069 portas de fuga, I-071 alçapões).
- `Number`: o número do candidato na Vitrine.
- `SavedOn`: data (2026-12-17).

## Catálogo (2026-12-17)
| Categoria | Modelo | Peças |
|---|---|---|
| EscapeDoors | EscapeDoor8 | 142 |
| EscapeDoors | EscapeDoor5 | 115 |
| EscapeDoors | EscapeDoor2 | 112 |
| Trapdoors | Trapdoor3 | 77 |
| Trapdoors | Trapdoor4 | 93 |
| Trapdoors | Trapdoor6 | 64 |
| Trapdoors | Trapdoor7 | 60 |
| Trapdoors | Trapdoor10 | 71 |
| Dispensers | Dispenser8 | 43 |
O alçapão 1 não está aqui: virou o item do jogo (`Templates/Trapdoor`, ver [[Sistema - Alçapão]]). A porta 9 virou parte da [[Sistema - Porta de Segurança Deslizante]].

## Como guardar um modelo novo (receita)
1. Achar o modelo na Vitrine (`Workspace/VitrineCandidatos/<Pasta>/<Nome>`).
2. Clonar para `ReplicatedStorage/SavedModels/<Categoria>/` (criar a subpasta se não existir), remover `Sign`/`SignFoot` e o que for só de exibição, pôr os atributos acima.
3. Registrar a linha na tabela acima (`vault anexar` ou `vault trocar`).
Para usar como skin: clonar de `SavedModels` para onde for preciso; nunca mexer no guardado.

## Dispensers (2026-12-18, D-233)

`Dispensers/Dispenser8`: o desenho 8 (Ice) do dispenser, guardado para a variação que dá lentidão em vez de dano (I-104). O 2 (Stone Brick) virou o molde oficial; os outros 8 seguem só na Vitrine (`Workspace/VitrineDispensers`). Atributos: `Source`, `Concept`, `Number` = 8, `SavedOn`.

Relacionados: [[Mapa de Código - Mapa e Cenário]]
