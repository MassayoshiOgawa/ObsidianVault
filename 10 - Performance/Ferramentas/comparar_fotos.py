"""Fotografa a janela do Studio (mesmo coberta) e compara o otimizador desligado x ligado, pixel a pixel.
O cliente pinta um quadradinho no canto (R = indice, G = 255 - indice, B = 128) quando a cena esta pronta.
uso: comparar_fotos.py HWND SEGUNDOS NOMES(separados por virgula) SAIDA
indices: vista i (0..n-1) -> desligado = 10+3i, desligado de novo = 11+3i, ligado = 12+3i"""
import ctypes, sys, time, os
from ctypes import wintypes as w
import numpy as np
from PIL import Image

hwnd, seg, nomes, saida = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3].split(","), sys.argv[4]
os.makedirs(saida, exist_ok=True)
u, g = ctypes.windll.user32, ctypes.windll.gdi32
u.SetProcessDPIAware()
for f in (u.GetWindowDC, g.CreateCompatibleDC, g.CreateCompatibleBitmap, g.SelectObject): f.restype = ctypes.c_void_p
g.CreateCompatibleDC.argtypes = [ctypes.c_void_p]
g.CreateCompatibleBitmap.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int]
g.SelectObject.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
u.GetWindowDC.argtypes = [ctypes.c_void_p]
u.PrintWindow.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_uint]
g.GetDIBits.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_uint, ctypes.c_uint, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_uint]
u.GetWindowRect.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
r = w.RECT(); u.GetWindowRect(hwnd, ctypes.byref(r))
W, H = r.right - r.left, r.bottom - r.top
dc = u.GetWindowDC(hwnd); mem = g.CreateCompatibleDC(dc); bmp = g.CreateCompatibleBitmap(dc, W, H); g.SelectObject(mem, bmp)
class BI(ctypes.Structure):
    _fields_ = [("s", w.DWORD), ("w", w.LONG), ("h", w.LONG), ("p", w.WORD), ("b", w.WORD), ("c", w.DWORD), ("i", w.DWORD), ("x", w.LONG), ("y", w.LONG), ("u", w.DWORD), ("m", w.DWORD), ("q", w.DWORD * 3)]
bi = BI(); bi.s = 40; bi.w = W; bi.h = -H; bi.p = 1; bi.b = 32
buf = np.empty((H, W, 4), np.uint8)
def foto():
    u.PrintWindow(hwnd, mem, 2)
    g.GetDIBits(mem, bmp, 0, H, buf.ctypes.data, ctypes.byref(bi), 0)
    return buf[211:750, X0:X0 + 958, 2::-1].copy()   # so a tela do jogo, RGB
X0 = 0
def acha():   # a tela do jogo muda de lugar quando um painel do Studio abre ou fecha
    global X0
    foto()
    f = buf[215:745, :, :3].astype(int)
    fundo = f[200, 1450]
    x = 1450
    while x > 958 and (np.abs(f[:, x] - fundo).max(1) > 6).mean() < .5: x -= 1
    X0 = x - 957
acha(); print("tela do jogo em x =", X0)
F, t0, n, vistos = {}, time.time(), 0, set()
while time.time() - t0 < seg:
    f = foto(); n += 1
    c = f[526:532, 14:26].reshape(-1, 3).mean(0)
    i = int(round(c[0]))
    if abs(c[2] - 128) < 3 and abs(c[1] - (255 - i)) < 3:
        F.setdefault(i, []).append(f)
        if len(F[i]) > 3: F[i].pop(0)
        if i == 9: break
    time.sleep(.05)
print(f"{n} fotos em {time.time()-t0:.0f} s; estados vistos: {sorted(F)}")
def dif(a, b): return np.abs(a.astype(np.int16) - b.astype(np.int16)).max(2)
for k, nome in enumerate(nomes):
    a, b, c = (F.get(10 + 3 * k + j) for j in range(3))
    if not (a and b and c): print(f"  {nome}: faltou foto"); continue
    # ruido = qualquer diferenca entre as fotos com o otimizador desligado (e entre as do ligado)
    base = a[-1]
    ruido = np.zeros(base.shape[:2], np.int16)
    for x in a[:-1] + b: ruido = np.maximum(ruido, dif(base, x))
    for x in c[:-1]: ruido = np.maximum(ruido, dif(c[-1], x))
    d = np.minimum(dif(base, c[-1]), dif(b[-1], c[-1]))
    d[520:, :40] = 0; ruido[520:, :40] = 0
    r2 = ruido.copy()
    for dx in (-2, -1, 0, 1, 2):
        for dy in (-2, -1, 0, 1, 2): r2 = np.maximum(r2, np.roll(np.roll(ruido, dx, 1), dy, 0))
    novo = np.where(r2 > 6, 0, d)   # so onde a cena e parada
    ys, xs = np.nonzero(novo > 12)
    onde = f"x {xs.min()}-{xs.max()} y {ys.min()}-{ys.max()}" if len(xs) else "-"
    print(f"  {nome:9s} ruido: {int((ruido>12).sum()):6d} px (max {ruido.max():3d}) | desligado x ligado: {int((novo>12).sum()):6d} px > 12, {int((novo>4).sum()):6d} px > 4, max {novo.max():3d} | onde {onde}")
    if (novo > 12).sum() > 20:
        Image.fromarray(a[-1]).save(f"{saida}/{nome}_desligado.png"); Image.fromarray(c[-1]).save(f"{saida}/{nome}_ligado.png")
        Image.fromarray(np.clip(novo * 4, 0, 255).astype(np.uint8)).save(f"{saida}/{nome}_dif.png")
