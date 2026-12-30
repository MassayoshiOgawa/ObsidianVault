"""Tira do log do Studio o codigo que um print mandou em pedacos: KITPARTE|NOME|N|TEXTO|FIM (820 letras cada; o log corta em 1028)."""
import glob, os, re, sys
log = max(glob.glob(os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "logs", "*Studio*_last.log")), key=lambda f: ("104096778273519" and os.path.getmtime(f)))
achado = None
for f in sorted(glob.glob(os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "logs", "*Studio*_last.log")), key=os.path.getmtime, reverse=True)[:4]:
    b = open(f, "rb").read()
    if b"KITPARTE|TEMP_KIT|1|" in b: achado = b; print("log:", os.path.basename(f)); break
P = {}
for m in re.finditer(rb"KITPARTE\|(\w+)\|(\d+)\|([^\r\n]*?)\|FIM", achado, re.S):
    P.setdefault(m[1].decode(), {})[int(m[2])] = m[3]   # a ultima vez vale
for nome, p in P.items():
    e = b"".join(p[i] for i in sorted(p))
    e = e.replace(b"\r", b"").replace(b"\n", b"")
    s = re.sub(rb"\\(.)", lambda m: {b"n": b"\n", b"t": b"\t", b"\\": b"\\"}[m[1]], e)
    soma = 0
    for c in s: soma = (soma * 31 + c) % 4294967296
    open(f"kit/{nome}.luau", "wb").write(s)
    print(nome, len(s), "bytes em", len(p), "partes, soma", soma)
