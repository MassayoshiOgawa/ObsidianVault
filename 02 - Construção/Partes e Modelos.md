---
tipo: técnica
status: rascunho
verificacao: não-verificado
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox]
---
# Partes e Modelos

- Agrupe peças em **Model** com nome claro (ex.: `Casa_Principal`).
- Use **PrimaryPart** em modelos que serão movidos com `PivotTo`.
- Ancore peças de cenário (`Anchored = true`), exceto as que devem cair ou se mover.
- Evite milhares de partes pequenas: prefira MeshParts e modelos unidos com cuidado.
- Use **Union / Negate** só quando precisar; para cortes em runtime, ver GeometryService no skill `roblox-world-building`.

Relacionados: [[02 - Construção/_Índice]]
