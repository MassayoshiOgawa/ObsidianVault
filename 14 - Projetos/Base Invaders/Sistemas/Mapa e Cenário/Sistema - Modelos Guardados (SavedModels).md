---
tipo: sistema
status: ativo
verificacao: n/a
criado: 2026-12-17
atualizado: 2026-12-27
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

## Estações e câmeras (2026-12-22, D-245)

| Categoria | Modelo | Objetos |
|---|---|---|
| WatchStations | WatchStation2 | 206 |
| WatchStations | WatchStation3 | 198 |
| WatchStations | WatchStation4 | 251 |
| SecurityCameras | SecurityCamera4 | 38 |
| SecurityCameras | SecurityCamera8 | 42 |
| SecurityCameras | SecurityCamera10 | 35 |

Pedidos pelo usuário para talvez virarem skins (ideia de origem: I-107). Os originais continuam na Vitrine.

## Medkits (2026-12-27)

| Categoria | Modelo | Peças |
|---|---|---|
| Medkits | Medkit7 (Frozen) | 77 |
| Medkits | Medkit9 (Field Pack) | 62 |

O modelo 1 (Classic Case) não está aqui: foi o escolhido para o item do jogo (I-120), já com o ajuste do usuário na Vitrine (sem as quatro linguetas dos fechos).

## Sons (2026-12-27, D-287)

Os três candidatos do som do medkit que o usuário pediu para guardar "para usar depois, caso precise". São objetos `Sound` prontos (trecho e volume já ajustados), na subpasta `Sounds`.

| Categoria | Som | Id | Trecho (s) | Volume |
|---|---|---|---|---|
| Sounds | Sound18_SoftChimeA | 9114301515 | 0,15 a 0,90 | 2,08 |
| Sounds | Sound19_SoftChimeB | 9114302200 | 0,14 a 1,14 | 1,12 |
| Sounds | Sound20_SoftChimeC | 9114302474 | 0,14 a 0,92 | 1,18 |

Atributos próprios: `FadeSeconds` = 0,35 (tempo em que o volume desce no fim; o campo `fade` do `SoundKit`, D-284) e `Peak` (altura do som medida na onda). Os originais saíram da Vitrine: aqui está a única cópia.

Relacionados: [[Mapa de Código - Mapa e Cenário]]
