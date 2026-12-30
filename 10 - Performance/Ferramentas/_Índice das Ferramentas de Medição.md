---
tipo: índice
status: ativo
verificacao: n/a
criado: 2026-12-25
atualizado: 2026-12-25
resumo: Arquivos do kit de medição de fps da D-271: código do Studio, comparação de fotos, tabela da prova e uso da placa por programa
tags: [roblox, indice]
---
# _Índice das Ferramentas de Medição

Escritos por mim na rodada [[Otimização - Rodada D-271 (2026-12-25)]]. Como usar: [[Kit de Medição de FPS (Luau)]].

**Antes de rodar:** copiar para uma pasta de trabalho fora do Vault (os scripts gravam ao lado deles) e rodar com `PYTHONIOENCODING=utf-8`. Precisa de Python 3 com `numpy` e `Pillow`.

| Arquivo | O que faz |
|---|---|
| `kit_fps_cliente.luau` | As funções de medida (`ReplicatedStorage/TEMP_KIT`) |
| `kit_fps_servidor.luau` | Prepara o Play: carrega a base de teste e, com `Antes`, devolve a versão antiga (`ServerScriptService/TEMP_SERVIDOR`) |
| `kit_fps_base.luau` | A base de 131 itens da prova (`ServerStorage/TEMP_BASE`) |
| `tabela_prova.py` | Lê as linhas `PROVA` do log do Studio (e de `prova/*.txt`) e monta a tabela antes e agora, pela mediana dos Plays |
| `comparar_fotos.py` | Fotografa a janela do Studio, mesmo coberta, e compara ponto a ponto; o código de cores que o kit desenha diz qual foto é qual |
| `janela.ps1` | Mostra ou minimiza uma janela sem tirar o foco do usuário (`-Hwnd N -Modo 4` ou `7`) |
| `gpu_por_programa.ps1` | Uso da placa por programa, a cada segundo (`-Segundos N -Saida arquivo`). Não rodar durante uma medida: as consultas atrapalham |
| `kit_do_log.py` | Remonta um código que o Studio mandou ao log em pedaços (o log corta cada linha em 1.028 letras) |
