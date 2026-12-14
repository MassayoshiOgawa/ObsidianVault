---
tipo: índice
status: ativo
verificacao: n/a
criado: 2026-12-13
atualizado: 2026-12-13
resumo: Scripts Python (OpenCV, FFmpeg) que medem câmera, bolinha roxa, tiros, passo e clarão nos vídeos de referência do combate
tags: [roblox, indice, base-invaders]
---
# _Índice das Ferramentas de Vídeo

Scripts que **eu** escrevi em 2026-12-13 para medir os vídeos de referência do combate. Usados no procedimento [[14 - Projetos/Base Invaders/Sistemas/Combate/Combate - Como Fazer (Procedimento)]]; resultados em [[14 - Projetos/Base Invaders/Sistemas/Combate/Combate - Análise dos Vídeos de Referência]].

**Precisa:** Python 3 com `opencv-python`, `numpy`, `matplotlib` (`pip install opencv-python numpy matplotlib`) e FFmpeg 9.1 (instalado pelo winget em `C:\Users\psnna\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\`). No FFmpeg 9.1 a opção `-vsync` não existe: use `-fps_mode passthrough`.

**Antes de rodar:** copie os `.py` para uma pasta de trabalho fora do Vault (os scripts gravam numa subpasta `vid\` ao lado deles) e rode com `python -I`.

| Arquivo | O que faz | Saída |
|---|---|---|
| `video_analyze.py` | Por quadro: tempo real (`POS_MSEC`, o vídeo tem taxa variável), giro da câmera (correlação de fase numa faixa da tela) e centro da **bolinha roxa** (cor HSV 122 a 142, saturação > 120, brilho > 70) | `vid\data_NN.csv` |
| `video_plot.py`, `video_plot2.py` | Gráficos: giro acumulado x posição da bolinha | `vid\cum_NN.png`, `vid\plot_NN.png` |
| `video_shots.py` | Acha cada tiro (salto da bolinha) e sobrepõe 0,7 s depois de cada um, contra o quadro de antes do tiro | `vid\shots_NN.png` e números (pico, tempo do pico, sobra) |
| `video_bob.py` | Balanço ao andar: roll, x e y por alinhamento ECC e a frequência dominante | números e gráfico |
| `video_motion.py` | Velocidade aproximada pelo fluxo óptico (embalo ao andar e parar) | gráfico |
| `video_flash.py` | Conta os clarões do cano (cadência) | tempos dos clarões |
| `video_fov3.py` | Tentativa de medir o campo de visão (**falhou**: granulado fixo e borrão; ficou de registro) | – |

**Cuidados aprendidos:**
- Medida **acumulada** de giro erra quando a fumaça do tiro cobre a faixa medida (parecia que a câmera subia a cada tiro; não sobe). Para tiros, use `video_shots.py` (antes x depois de cada tiro) e confira olhando quadros.
- Os vídeos têm quadros repetidos: use o tempo real de cada quadro, nunca "número do quadro / fps".
- Para ver quadro a quadro: `ffmpeg -ss INÍCIO -t DURAÇÃO -i VIDEO -fps_mode passthrough -q:v 3 pasta\f_%03d.jpg` e monte uma grade (contact sheet) com `-vf "fps=6,scale=380:-1,tile=4x4"`.
