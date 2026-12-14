#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
vault.py · ferramenta do Vault dos jogos Roblox: navegar gastando pouco, registrar sem erro, organizar.
Guia: "00 - Guias/11 - Ferramenta do Vault.md".  Lista de comandos: python vault.py ajuda
Só usa a biblioteca padrão do Python. Grava em UTF-8 com quebra de linha LF (como o resto do Vault).
Variáveis opcionais: VAULT_RAIZ (outra cópia do Vault, para testes), VAULT_JOGO (jogo padrão), VAULT_HOJE (data).
"""
import argparse
import datetime as dt
import io
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

RAIZ = Path(os.environ.get("VAULT_RAIZ") or Path(__file__).resolve().parent.parent).resolve()
PROJETOS = RAIZ / "14 - Projetos"
HOJE = os.environ.get("VAULT_HOJE") or dt.date.today().isoformat()
KB = 1024
LIM_AVISO, LIM_MAX, LIM_ENTRADA = 12 * KB, 16 * KB, 8 * KB
# arquivos de faixa (Decisões D-xxx a D-yyy, Ideias I-xxx a I-yyy) nunca são lidos inteiros: `vault id` tira só a linha
LIM_FAIXA_AVISO, LIM_FAIXA_MAX = 20 * KB, 24 * KB
RE_FAIXA = re.compile(r"^(Decisões|Ideias) [DI]-\d{3} a [DI]-\d{3}\.md$")
POR_ARQ = {"D": 10, "I": 15}  # faixas NOVAS; as que já existem (ex.: D-061 a D-080) valem pelo nome do arquivo
ORIGINAIS = "_originais"  # imagens originais que o `vault imagem` trocou e que nunca entraram no Git
IGNORAR = {".git", ".obsidian", ".trash", ORIGINAIS}
FRIA = "99 - Arquivo"
SEM_INDICE = {"00 - Guias"}  # pastas listadas em outra nota de entrada (00 - Início)
PARTES = {"Decisões", "Detalhes", "Histórico", "Handoff", "Prints", "Ideias"}
ENTRADA = {"README.md", "01 - Onboarding de IA.md", "Handoff.md", "00 - Início.md",
           "_LEIA-PRIMEIRO - Regras do Cofre.md"}
STATUS = ["planejado", "em-desenvolvimento", "implementado", "bloqueado", "descontinuado",
          "ativo", "rascunho", "desatualizado", "arquivado"]
SECO = False
JOGO_ARG = None


# ----------------------------------------------------------------- utilidades
def erro(msg, cod=2):
    print("ERRO: " + msg)
    sys.exit(cod)


def ler(p):
    # CRLF (nota criada por outro programa no Windows) vira LF: senão o cabeçalho YAML não é lido (resumo, datar)
    with io.open(p, encoding="utf-8", newline="") as f:
        return f.read().replace("\r\n", "\n")


def gravar(p, texto):
    p = Path(p)
    if SECO:
        antes = len(ler(p).encode("utf-8")) if p.exists() else 0
        verbo = "gravaria" if p.exists() else "criaria"
        print(f"[seco] {verbo} {rel(p)} ({len(texto.encode('utf-8')) - antes:+d} bytes)")
        return
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp~")
    with io.open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(texto)
    os.replace(tmp, p)


def rel(p):
    try:
        return Path(p).resolve().relative_to(RAIZ).as_posix()
    except ValueError:
        return str(p)


def sem_md(r):
    return r[:-3] if r.endswith(".md") else r


def link(p, alias=None, tabela=False):
    alvo = sem_md(rel(p))
    if alias:
        return "[[" + alvo + ("\\|" if tabela else "|") + alias + "]]"
    return "[[" + alvo + "]]"


def norm(s):
    s = unicodedata.normalize("NFKD", str(s))
    return "".join(c for c in s if not unicodedata.combining(c)).lower()


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", norm(s)).strip("-")


def celula(t):
    t = re.sub(r"\s*\r?\n\s*", " ", str(t)).strip()
    return t.replace("\\|", "\x00").replace("|", "\\|").replace("\x00", "\\|")


def cortar(t, n):
    t = str(t)
    return t if len(t) <= n else t[: n - 1] + "…"


def kb(b):
    return f"{b / KB:.1f} KB"


def limpar(t):
    t = re.sub(r"\[\[([^\]|\\]*)(?:\\?\|([^\]]*))?\]\]",
               lambda m: m.group(2) or m.group(1).split("/")[-1], str(t))
    return t.replace("**", "").replace("\\|", "|")


def em_historico(p):
    partes = Path(p).parts
    return "Histórico" in partes or FRIA in partes


def texto_arg(v):
    """'-' lê o texto da entrada padrão (bom para textos longos com aspas)."""
    if v == "-":
        if hasattr(sys.stdin, "reconfigure"):
            sys.stdin.reconfigure(encoding="utf-8")
        return sys.stdin.read().strip()
    return v


FM = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def meta(texto):
    d = {}
    m = FM.match(texto)
    if m:
        for linha in m.group(1).split("\n"):
            mm = re.match(r"^([^:#\s][^:]*):\s*(.*)$", linha)
            if mm:
                d[mm.group(1).strip()] = mm.group(2).strip()
    return d


def datar(texto, data=None):
    data = data or HOJE
    m = FM.match(texto)
    if not m:
        return texto
    bloco = m.group(1)
    if re.search(r"(?m)^atualizado:", bloco):
        novo = re.sub(r"(?m)^atualizado:.*$", "atualizado: " + data, bloco, count=1)
    else:
        novo = bloco + "\natualizado: " + data
    return texto[: m.start(1)] + novo + texto[m.end(1):]


def notas(base=None, frias=False):
    base = Path(base or RAIZ)
    for dirpath, dirs, files in os.walk(base):
        dirs[:] = sorted(d for d in dirs if d not in IGNORAR and (frias or d != FRIA))
        for f in sorted(files):
            if f.endswith(".md"):
                yield Path(dirpath) / f


def titulos_de(L):
    res, cerca = [], False
    for i, l in enumerate(L):
        if l.startswith("```"):
            cerca = not cerca
            continue
        if cerca:
            continue
        m = re.match(r"^(#{1,6})\s+(.*\S)\s*$", l)
        if m:
            res.append((i, len(m.group(1)), m.group(2)))
    return res


def secoes(L):
    ts, out = titulos_de(L), []
    for k, (i, n, t) in enumerate(ts):
        fim = len(L)
        for (j, n2, _) in ts[k + 1:]:
            if n2 <= n:
                fim = j
                break
        out.append((i, fim, n, t))
    return out


def tam_bloco(L, i, f):
    return len("\n".join(L[i:f]).encode("utf-8"))


# ------------------------------------------------------------------ tabelas
def partes_linha(l):
    corpo = l.strip()
    if corpo.startswith("|"):
        corpo = corpo[1:]
    if corpo.endswith("|") and not corpo.endswith("\\|"):
        corpo = corpo[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", corpo)]


def montar_linha(cells):
    return "| " + " | ".join(cells) + " |"


def limites_tabela(L, i):
    a = i
    while a > 0 and L[a - 1].startswith("|"):
        a -= 1
    b = i
    while b + 1 < len(L) and L[b + 1].startswith("|"):
        b += 1
    return a, b


def acha_tabela(L, pred, depois=0):
    """Primeira tabela (a partir da linha 'depois') cujo cabeçalho satisfaz pred. Devolve (cab, fim)."""
    for i in range(depois, len(L) - 1):
        if L[i].startswith("|") and L[i + 1].startswith("|---") and pred([norm(c) for c in partes_linha(L[i])]):
            _, b = limites_tabela(L, i)
            return i, b
    return None


def linhas_id(L, t):
    return [i for i, l in enumerate(L) if re.match(rf"^\| {t}-\d+ \|", l)]


def linha_do_id(L, t, n):
    alvo = f"| {t}-{n:03d} |"
    for i, l in enumerate(L):
        if l.startswith(alvo):
            return i
    return None


def max_id(texto, t, cabecalho="|"):
    pad = r"(?m)^\| %s-(\d+) \|" % t if cabecalho == "|" else r"(?m)^### %s-(\d+)\b" % t
    ns = [int(x) for x in re.findall(pad, texto)]
    return max(ns) if ns else 0


def norm_id(txt):
    m = re.fullmatch(r"\s*([DIPdip])\s*-?\s*0*(\d+)\s*", txt)
    if not m:
        erro(f"ID inválido: '{txt}' (use D-012, I-5, P-020)")
    return m.group(1).upper(), int(m.group(2))


def cabecalho_de(L, i):
    a, _ = limites_tabela(L, i)
    return partes_linha(L[a])


# -------------------------------------------------------------- jogos e notas
def lista_jogos():
    if not PROJETOS.exists():
        return []
    return sorted(d for d in PROJETOS.iterdir() if d.is_dir() and not d.name.startswith(("_", ".")))


def jogo_dir(nome=None, quieto=False):
    nome = nome or JOGO_ARG or os.environ.get("VAULT_JOGO")
    js = lista_jogos()
    if nome:
        c = [j for j in js if norm(j.name) == norm(nome)] or [j for j in js if norm(nome) in norm(j.name)]
        if len(c) == 1:
            return c[0]
        if quieto:
            return None
        erro(f"jogo '{nome}' não encontrado ou ambíguo. Jogos: " + ", ".join(j.name for j in js))
    if len(js) == 1:
        return js[0]
    marca = PROJETOS / ".jogo-atual"
    if marca.exists():
        atual = ler(marca).strip()
        c = [j for j in js if j.name == atual]
        if c:
            return c[0]
    if quieto:
        return None
    erro("há vários jogos e nenhum escolhido; use 'vault usar NOME' ou --jogo NOME. Jogos: "
         + ", ".join(j.name for j in js))


def cmd_usar(a):
    d = jogo_dir(a.nome)
    gravar(PROJETOS / ".jogo-atual", d.name + "\n")
    print(f"Jogo padrão agora: {d.name} (arquivo 14 - Projetos/.jogo-atual)")


class Jogo:
    def __init__(self, d):
        self.dir, self.nome = d, d.name
        self.estado = d / "01 - Estado Atual.md"
        self.indice_d = d / "03 - Decisões.md"
        self.mapa = d / "05 - Mapa do Projeto.md"
        self.perguntas = d / "Perguntas e Pendências.md"
        self.ideias = d / "Ideias" / "Ideias.md"
        self.hist_estado = d / "Histórico" / "Estado Atual - Histórico.md"
        self.handoff = d / "Handoff" / "Handoff.md"
        self.idx_handoff = d / "Handoff" / "_Índice dos Handoffs.md"
        self.handoff2 = d / "Handoff" / "Handoff - Detalhes Técnicos.md"
        self.hist_handoff = d / "Handoff" / "Histórico"

    def faixa(self, t, n):
        """Arquivo da faixa do ID: o existente que cobre n; senão uma faixa nova de POR_ARQ logo após a última."""
        fim_max = 0
        for f in self.arquivos_faixa(t):
            m = re.search(r"(\d+) a [DI]-(\d+)", f.name)
            if m:
                a0, b0 = int(m.group(1)), int(m.group(2))
                if a0 <= n <= b0:
                    return f, a0, b0
                fim_max = max(fim_max, b0)
        k = POR_ARQ[t]
        a = fim_max + 1 + (max(0, n - fim_max - 1) // k) * k
        b = a + k - 1
        if t == "D":
            return self.dir / "Decisões" / f"Decisões D-{a:03d} a D-{b:03d}.md", a, b
        return self.dir / "Ideias" / "Detalhes" / f"Ideias I-{a:03d} a I-{b:03d}.md", a, b

    def arquivos_faixa(self, t):
        pasta = self.dir / ("Decisões" if t == "D" else "Ideias/Detalhes")
        pad = "Decisões D-*.md" if t == "D" else "Ideias I-*.md"
        return sorted(pasta.glob(pad)) if pasta.exists() else []

    def tabelas(self, t):
        """Arquivos com linhas-resumo do tipo t: o índice principal e as partes antigas."""
        if t == "D":
            extra = sorted((self.dir / "Decisões").glob("Índice D-*.md")) if (self.dir / "Decisões").exists() else []
            return [self.indice_d] + extra
        if t == "I":
            extra = sorted((self.dir / "Ideias").glob("Resumo I-*.md")) if (self.dir / "Ideias").exists() else []
            return [self.ideias] + extra
        r = self.dir / "Histórico" / "Perguntas Respondidas.md"
        return [self.perguntas] + ([r] if r.exists() else [])

    def acha_linha(self, t, n):
        for f in self.tabelas(t):
            if f.exists():
                L = ler(f).split("\n")
                i = linha_do_id(L, t, n)
                if i is not None:
                    return f, L, i
        return None, None, None


def jogo():
    return Jogo(jogo_dir())


def achar_nota(q):
    q = q.strip().strip('"')
    jd = jogo_dir(quieto=True)
    bases = [RAIZ] + ([jd] if jd else [])
    for b in bases:
        for c in (b / q, b / (q + ".md")):
            if c.is_file():
                return c.resolve()
    nq = norm(q[:-3] if q.endswith(".md") else q)
    todas = list(notas(RAIZ, frias=norm(FRIA) in nq))

    def base_nome(p):  # "05 - Mapa do Projeto" -> "mapa do projeto"; "Sistema - Armas" -> "armas"
        return re.sub(r"^(\d+[a-z]?\s*-\s*|sistema\s*-\s*|_)", "", norm(p.stem))

    pool = [p for p in todas if norm(p.stem) == nq] or [p for p in todas if base_nome(p) == nq] \
        or [p for p in todas if nq in norm(p.stem)] or [p for p in todas if nq in norm(rel(p))]
    if len(pool) > 1 and jd:
        dentro = [p for p in pool if jd in p.parents]
        pool = dentro or pool
    if len(pool) > 1:
        pool = [p for p in pool if not em_historico(p)] or pool
    if len(pool) == 1:
        return pool[0]
    if not pool:
        erro(f"nenhuma nota com '{q}'. Tente: vault buscar {q}")
    erro("nome ambíguo; use mais palavras ou o caminho:\n  " + "\n  ".join(rel(p) for p in pool[:15]))


def resolver_pasta(q):
    q = q.strip().strip('"').rstrip("/\\")
    jd = jogo_dir(quieto=True)
    for b in [RAIZ] + ([jd] if jd else []):
        if (b / q).is_dir():
            return (b / q).resolve()
    nq = norm(q)
    pastas = [Path(dp) for dp, ds, _ in os.walk(RAIZ) if not (set(Path(dp).parts) & IGNORAR)]
    pool = [p for p in pastas if norm(p.name) == nq] or [p for p in pastas if nq in norm(rel(p))]
    if len(pool) > 1 and jd:
        pool = [p for p in pool if jd == p or jd in p.parents] or pool
    if len(pool) > 1:  # "Base Invaders/Sistemas" casa com as subpastas também: fica a que termina no pedido
        pool = [p for p in pool if norm(rel(p)).endswith(nq)] or pool
    if len(pool) == 1:
        return pool[0]
    if not pool:
        erro(f"pasta '{q}' não encontrada")
    erro("pasta ambígua:\n  " + "\n  ".join(rel(p) for p in pool[:15]))


def resolver_notas_lista(txt):
    """'Armas; Mapa do Projeto' -> '[[...Sistema - Armas]], [[...05 - Mapa do Projeto]]'. Texto com [[ fica igual."""
    if not txt:
        return ""
    if "[[" in txt:
        return txt
    sep = ";" if ";" in txt else ","
    return ", ".join(link(achar_nota(x)) for x in txt.split(sep) if x.strip())


def git(*args, entrada=None):
    r = subprocess.run(["git", "-C", str(RAIZ), *args], capture_output=True, input=entrada,
                       text=True, encoding="utf-8", errors="replace")
    return r.returncode, (r.stdout or "") + (r.stderr or "")


# ============================================================== NAVEGAR
def onde_estamos(j):
    d = {}
    if j.mapa.exists():
        for l in ler(j.mapa).split("\n"):
            m = re.match(r"^\|\s*\*{0,2}([^|*]+?)\*{0,2}\s*\|\s*(.*?)\s*\|\s*$", l)
            if m and m.group(1) in ("Fase atual", "Próximo passo", "Atualizado em"):
                d[m.group(1)] = m.group(2)
    return d


def historico_estado(L):
    h = next((i for i, l in enumerate(L) if re.match(r"^## Histórico", l)), None)
    if h is None:
        return None, []
    t = acha_tabela(L, lambda c: c and c[0] == "data", h)
    if not t:
        return None, []
    cab, fim = t
    return cab + 1, list(range(cab + 2, fim + 1))


def perguntas_abertas(j):
    if not j.perguntas.exists():
        return []
    L = ler(j.perguntas).split("\n")
    out = []
    for i in linhas_id(L, "P"):
        c = partes_linha(L[i])
        res = c[-1] if len(c) > 2 else ""
        if not (res.startswith("✅") or c[1].startswith("~~") or "Resolvida" in res[:40] or "**Resolvida" in c[1][:60]):
            out.append((c[0], c[1], res))
    return out


def cmd_inicio(a):
    j = jogo()
    print(f"# {j.nome} · situação em {HOJE}")
    o = onde_estamos(j)
    print("Fase atual: " + cortar(limpar(o.get("Fase atual", "?")), 300))
    print("Próximo passo: " + cortar(limpar(o.get("Próximo passo", "?")), 500))
    if j.estado.exists():
        L = ler(j.estado).split("\n")
        _, rows = historico_estado(L)
        if rows:
            print("Últimas mudanças (Estado Atual):")
            for i in rows[: a.n]:
                c = partes_linha(L[i])
                print(f"  - {c[0]}: {cortar(limpar(c[1]), 220)}")
    ids = []
    if j.indice_d.exists():
        ids.append(f"D-{max_id(ler(j.indice_d), 'D'):03d}")
    if j.ideias.exists():
        ids.append(f"I-{max_id(ler(j.ideias), 'I'):03d}")
    if j.perguntas.exists():
        ids.append(f"P-{max_id(ler(j.perguntas), 'P'):03d}")
    print(f"Últimos IDs: {' · '.join(ids)} ({len(perguntas_abertas(j))} perguntas abertas: vault perguntas)")
    if j.handoff.exists():
        m = meta(ler(j.handoff))
        print(f"Handoff: nº {m.get('numero', '?')} de {m.get('atualizado', '?')} (ler: vault handoff-ler; só reescrever quando o usuário pedir)")
    _, log = git("log", "-1", "--format=%h %ad %s", "--date=short")
    _, st = git("status", "--porcelain")
    pend = len([x for x in st.splitlines() if x.strip()])
    print(f"Git: último commit {log.strip() or '?'} · {pend} arquivo(s) sem commit")
    grandes = []
    for p in notas(j.dir):
        if not em_historico(p):
            s = p.stat().st_size
            lim = LIM_ENTRADA if p.name in ENTRADA else limites(p)[0]
            if s > lim:
                grandes.append(f"{p.stem} ({kb(s)})")
    if grandes:
        print("Notas grandes (dividir antes de crescer): " + ", ".join(grandes))
    print("Studio, antes de ler ou editar script: skill roblox-economia-studio. Cole assets/ler.luau no execute_luau (Edit) uma vez por sessão e use "
          "_G.ler.esboco/funcao/achar/onde; script_read só com intervalo. Sem isso, cada leitura inteira custa 3 a 10 mil tokens.")
    print("Mais: vault proximo · vault buscar <termo> · vault id D-0xx · vault titulos <nota>")


def cmd_proximo(a):
    j = jogo()
    L = ler(j.mapa).split("\n")
    o = onde_estamos(j)
    if a.fases:
        for (i, f, n, t) in secoes(L):
            if n == 2 and t.startswith("Fase"):
                bloco = L[i:f]
                feitos = sum(1 for l in bloco if l.startswith("- [x]"))
                total = sum(1 for l in bloco if re.match(r"^- \[[ x\-]\]", l))
                print(f"  {cortar(t, 70):70} {feitos}/{total}")
        return
    print("Fase atual: " + limpar(o.get("Fase atual", "?")))
    print("Próximo passo: " + limpar(o.get("Próximo passo", "?")))
    m = re.search(r"Fase (\d+[A-Z]?)", o.get("Fase atual", ""))
    if not m:
        return
    num = m.group(1)
    for (i, f, n, t) in secoes(L):
        if n == 2 and re.match(rf"^Fase {num}(?![0-9A-Za-z])", t):
            abertos = [l for l in L[i:f] if l.startswith("- [ ]")]
            feitos = sum(1 for l in L[i:f] if l.startswith("- [x]"))
            print(f"\n## {t}  ({feitos} feitos, {len(abertos)} abertos; L{i + 1})")
            for l in L[i + 1:f]:
                if l.startswith("Objetivo") or l.startswith("Ideia"):
                    print(cortar(limpar(l), 300))
            for l in abertos:
                print(cortar(limpar(l), a.largura))
            break


def cmd_buscar(a):
    termos = [norm(t) for t in a.termos if t.strip()]
    rx = re.compile(a.re, re.I) if a.re else None
    if not termos and not rx:
        erro("diga o que buscar")
    base = resolver_pasta(a.pasta) if a.pasta else RAIZ
    incluir_frio = a.tudo or em_historico(base / "x")
    res = []
    for p in notas(base, frias=incluir_frio or FRIA in base.parts):
        if not incluir_frio and em_historico(p):
            continue
        texto = ler(p)
        L = texto.split("\n")
        sec, cerca, hits, cobertos = "", False, [], set()
        for i, l in enumerate(L):
            if l.startswith("```"):
                cerca = not cerca
            elif not cerca:
                mh = re.match(r"^#{1,6}\s+(.*)", l)
                if mh:
                    sec = mh.group(1).strip()
            nl = norm(l)
            if rx:
                if rx.search(l) or rx.search(nl):
                    hits.append((1, i, sec, l))
                continue
            k = [t for t in termos if t in nl]
            if k:
                cobertos.update(k)
                hits.append((len(k), i, sec, l))
        nome, resumo = norm(p.stem), norm(meta(texto).get("resumo", ""))
        bonus = 0
        if termos and all(t in nome for t in termos):
            bonus = 100
        elif termos and all(t in nome + " " + resumo for t in termos):
            bonus = 40
        ok = bool(hits) if rx else (set(termos) <= cobertos or bonus > 0)
        if not ok:
            continue
        if not rx:
            completos = [h for h in hits if h[0] == len(termos)]
            hits = completos or sorted(hits, key=lambda h: (-h[0], h[1]))
        res.append((bonus + min(len(hits), 50), p, hits))
    res.sort(key=lambda r: (-r[0], rel(r[1])))
    if not res:
        print("Nada encontrado." + ("" if a.tudo else " (Histórico e 99 - Arquivo ficaram de fora: use --tudo)"))
        return
    if a.arquivos:
        for sc, p, h in res[: a.max]:
            print(f"{rel(p)} ({len(h)})")
        if len(res) > a.max:
            print(f"… mais {len(res) - a.max} arquivo(s)")
        return
    mostradas, total = 0, sum(len(h) for _, _, h in res)
    resto = []
    for sc, p, hits in res:
        if mostradas >= a.max:
            resto.append(p)
            continue
        print(f"== {rel(p)} ({len(hits)})")
        for (_, i, sec, l) in hits[: a.por]:
            onde = f" [{cortar(sec, 40)}]" if sec else ""
            print(f"  L{i + 1}{onde} {trecho(l, termos, a.largura)}")
            mostradas += 1
    if resto:
        print("Também em: " + ", ".join(f"{p.stem}" for p in resto[:12]) + (" …" if len(resto) > 12 else ""))
    print(f"({total} linha(s) em {len(res)} arquivo(s); --por N, --max N, --pasta P, --arquivos)")


def trecho(l, termos, largura=150):
    l = l.strip()
    nl = norm(l)
    pos = min([nl.find(t) for t in termos if t in nl] or [0])
    ini = max(0, pos - largura // 3)
    s = l[ini: ini + largura]
    return ("…" if ini > 0 else "") + s + ("…" if ini + largura < len(l) else "")


def cmd_titulos(a):
    p = achar_nota(a.nota)
    L = ler(p).split("\n")
    m = meta("\n".join(L))
    print(f"{rel(p)} · {kb(p.stat().st_size)} · {len(L)} linhas · {cortar(m.get('resumo', ''), 120)}")
    for (i, f, n, t) in secoes(L):
        print(f"  {'  ' * (n - 1)}L{i + 1} {'#' * n} {cortar(t, 90)} ({kb(tam_bloco(L, i, f))})")


def escolher_secao(L, q, n=None, rotulo=""):
    ss = secoes(L)
    nq = norm(q)
    c = [s for s in ss if norm(s[3]) == nq] or [s for s in ss if nq in norm(s[3])]
    if not c:
        erro(f"seção '{q}' não existe em {rotulo}. Títulos:\n  " + "\n  ".join(f"L{s[0] + 1} {s[3]}" for s in ss))
    if len(c) > 1 and not n:
        erro("várias seções combinam; use --n K:\n  " + "\n  ".join(f"{k + 1}) L{s[0] + 1} {s[3]}" for k, s in enumerate(c)))
    return c[(n or 1) - 1]


def cmd_secao(a):
    p = achar_nota(a.nota)
    L = ler(p).split("\n")
    i, f, n, t = escolher_secao(L, a.titulo, a.n, rel(p))
    print(f"--- {rel(p)} L{i + 1}-{f} ({kb(tam_bloco(L, i, f))})")
    print("\n".join(L[i:f]).rstrip())


def cmd_id(a):
    j = jogo()
    for txt in a.ids:
        t, n = norm_id(txt)
        print(mostrar_id(j, t, n))


def mostrar_id(j, t, n):
    cod = f"{t}-{n:03d}"
    if t == "D":
        arq, _, _ = j.faixa("D", n)
        for fonte in ([arq] if arq.exists() else []) + [j.indice_d]:
            L = ler(fonte).split("\n")
            i = linha_do_id(L, "D", n)
            if i is not None:
                cab, cel = cabecalho_de(L, i), partes_linha(L[i])
                linhas = [f"== {cod} ({rel(fonte)} L{i + 1})"]
                for h, c in zip(cab[1:], cel[1:]):
                    if c:
                        linhas.append(f"{h}: {c}")
                if len(cel) != len(cab):
                    linhas.append(f"(atenção: linha com {len(cel)} colunas; a tabela tem {len(cab)})")
                return "\n".join(linhas)
        return f"{cod}: não encontrada"
    if t == "I":
        out = []
        f0, L, i = j.acha_linha("I", n)
        if i is not None:
            c = partes_linha(L[i])
            out.append(f"== {cod} · {c[1]} · {c[2] if len(c) > 2 else ''}")
        arq, _, _ = j.faixa("I", n)
        if arq.exists():
            L = ler(arq).split("\n")
            ini = next((k for k, l in enumerate(L) if re.match(rf"^### {cod}\b", l)), None)
            if ini is not None:
                fim = next((k for k in range(ini + 1, len(L)) if re.match(r"^#{1,3} ", L[k])), len(L))
                out.append(f"({rel(arq)} L{ini + 1})")
                out.append("\n".join(L[ini:fim]).rstrip())
        return "\n".join(out) or f"{cod}: não encontrada"
    f0, L, i = j.acha_linha("P", n)
    if i is None:
        return f"{cod}: não encontrada"
    c = partes_linha(L[i])
    return f"== {cod} ({rel(f0)} L{i + 1})\nPergunta: {c[1]}\nResolução: {c[-1]}"


def cmd_ultimas(a):
    j = jogo()
    t = a.tipo.upper()[0]
    if t == "D":
        L = ler(j.indice_d).split("\n")
        for i in linhas_id(L, "D")[-a.n:]:
            c = partes_linha(L[i])
            print(f"{c[0]} {c[1]} {cortar(limpar(c[2]), a.largura)}")
    elif t == "I":
        L = ler(j.ideias).split("\n")
        rows = sorted((partes_linha(L[i]) for i in linhas_id(L, "I")), key=lambda c: c[0])
        for c in rows[-a.n:]:
            print(f"{c[0]} [{c[2]}] {cortar(limpar(c[1]), a.largura)}")
    else:
        cmd_perguntas(a)


def cmd_perguntas(a):
    j = jogo()
    ab = perguntas_abertas(j)
    for (pid, perg, res) in ab:
        print(f"{pid} {cortar(limpar(perg), a.largura)}\n      → {cortar(limpar(res), 120)}")
    print(f"({len(ab)} aberta(s); resposta completa: vault id P-0xx)")


def cmd_notas(a):
    base = resolver_pasta(a.pasta) if a.pasta else jogo_dir()
    print(f"{rel(base) or '.'}/")
    if not a.r:
        for d in sorted(x for x in base.iterdir() if x.is_dir() and x.name not in IGNORAR):
            md = list(notas(d, frias=True))
            print(f"  [{d.name}/] {len(md)} nota(s), {kb(sum(x.stat().st_size for x in md))}")
    arqs = list(notas(base, frias=FRIA in base.parts)) if a.r else sorted(base.glob("*.md"))
    for p in arqs:
        m = meta(ler(p))
        nome = rel(p)[len(rel(base)) + 1:] if a.r else p.name
        print(f"  {sem_md(nome)} · {kb(p.stat().st_size)} · {m.get('status', '-')} · "
              f"{cortar(m.get('resumo', '(sem resumo)'), a.largura)}")


def cmd_arvore(a):
    base = resolver_pasta(a.pasta) if a.pasta else RAIZ

    def visita(d, nivel):
        md = list(notas(d, frias=True))
        tam = sum(x.stat().st_size for x in md)
        marca = " (frio: não ler sem pedido)" if d.name == FRIA else ""
        nome = d.name if d != RAIZ else "Vault"
        print(f"{'  ' * nivel}{nome}/ {len(md)} nota(s), {kb(tam)}{marca}")
        if nivel + 1 < a.nivel:
            for s in sorted(x for x in d.iterdir() if x.is_dir() and x.name not in IGNORAR):
                visita(s, nivel + 1)

    visita(base, 0)


def cmd_jogos(a):
    for d in lista_jogos():
        j = Jogo(d)
        m = meta(ler(j.handoff)) if j.handoff.exists() else {}
        o = onde_estamos(j)
        print(f"{d.name}: handoff nº {m.get('numero', '?')} ({m.get('atualizado', '?')}) · "
              f"{cortar(limpar(o.get('Fase atual', '?')), 90)}")


# ============================================================== REGISTRAR
def modelo_faixa_d(j, a, b):
    return (f"---\ntipo: decisões\nstatus: ativo\nverificacao: n/a\ncriado: {HOJE}\natualizado: {HOJE}\n"
            f"resumo: Texto completo das decisões D-{a:03d} a D-{b:03d} do {j.nome} (data, decisão, motivo, notas afetadas)\n"
            f"tags: [roblox, decisões, {slug(j.nome)}]\n---\n# Decisões D-{a:03d} a D-{b:03d} · {j.nome}\n\n"
            f"Índice com todas as decisões: {link(j.indice_d)}. **Não reabra uma decisão sem o usuário pedir.** "
            f"Mais recente embaixo.\n\n| ID | Data | Decisão | Motivo | Notas afetadas |\n|---|---|---|---|---|\n")


def modelo_faixa_i(j, a, b):
    return (f"---\ntipo: ideias-detalhes\nstatus: ativo\nverificacao: n/a\ncriado: {HOJE}\natualizado: {HOJE}\n"
            f"resumo: Texto completo das ideias I-{a:03d} a I-{b:03d} do {j.nome} (tabela de campos de cada uma)\n"
            f"tags: [roblox, ideias, {slug(j.nome)}]\n---\n# Ideias I-{a:03d} a I-{b:03d} · detalhes · {j.nome}\n\n"
            f"Resumo de todas as ideias (ID, título, status): {link(j.ideias)}. **Nunca apague uma ideia**; "
            f"mude o status na tabela-resumo **e** aqui.\n")


def inserir_linha_tabela(L, t, linha, pred_cab):
    k = linhas_id(L, t)
    if k:
        L.insert(k[-1] + 1, linha)
        return k[-1] + 2
    tb = acha_tabela(L, pred_cab)
    if not tb:
        erro("tabela não encontrada para inserir a linha")
    L.insert(tb[1] + 1, linha)
    return tb[1] + 2


def cmd_decisao(a):
    j = jogo()
    idx = ler(j.indice_d)
    n = max([max_id(idx, "D")] + [max_id(ler(f), "D") for f in j.arquivos_faixa("D")]) + 1
    arq, ini, fim = j.faixa("D", n)
    novo = not arq.exists()
    texto = modelo_faixa_d(j, ini, fim) if novo else ler(arq)
    data = a.data or HOJE
    L = texto.rstrip("\n").split("\n")
    lin = inserir_linha_tabela(L, "D", montar_linha([f"D-{n:03d}", data, celula(texto_arg(a.texto)),
                                                     celula(a.motivo), celula(resolver_notas_lista(a.notas))]),
                               lambda c: c and c[0] == "id")
    gravar(arq, datar("\n".join(L) + "\n"))
    Li = idx.split("\n")
    titulo = celula(a.titulo)
    inserir_linha_tabela(Li, "D", montar_linha([f"D-{n:03d}", data, titulo,
                                                link(arq, f"D-{ini:03d} a D-{fim:03d}", tabela=True)]),
                         lambda c: c and c[0] == "id")
    gravar(j.indice_d, datar("\n".join(Li)))
    print(f"D-{n:03d} registrada: {rel(arq)} L{lin}{' (arquivo novo)' if novo else ''} + linha no índice.")
    aviso_tamanho(arq, extra=len(L[lin - 1].encode("utf-8")) if SECO else 0)
    if not SECO:
        auto_compactar(j, "D")


def limites(p):
    """(aviso, máximo) de uma nota: faixa de decisões/ideias tem limite próprio."""
    if RE_FAIXA.match(Path(p).name):
        return LIM_FAIXA_AVISO, LIM_FAIXA_MAX
    return LIM_AVISO, LIM_MAX


def aviso_tamanho(p, extra=0):
    if Path(p).exists():
        s = Path(p).stat().st_size + extra
        av, mx = limites(p)
        if s > mx:
            print(f"ATENÇÃO: {rel(p)} tem {kb(s)} (máximo {mx // KB} KB): divida (vault titulos / vault mover-secao)")
        elif s > av:
            print(f"aviso: {rel(p)} tem {kb(s)} (aviso em {av // KB} KB)")


def cmd_ideia(a):
    j = jogo()
    tab = ler(j.ideias)
    n = max([max_id(ler(f), "I") for f in j.tabelas("I") if f.exists()]
            + [max_id(ler(f), "I", "###") for f in j.arquivos_faixa("I")]) + 1
    arq, ini, fim = j.faixa("I", n)
    novo = not arq.exists()
    det = modelo_faixa_i(j, ini, fim) if novo else ler(arq)
    data = a.data or HOJE
    cod = f"I-{n:03d}"
    bloco = (f"### {cod} · {a.titulo}\n| Campo | Valor |\n|---|---|\n| Status | {celula(a.status)} |\n"
             f"| Origem | {celula(a.origem)} |\n| Registrada | {data} |\n| Concluída | |\n"
             f"| Relacionada a | {celula(a.rel or '')} |\n\n**Descrição:** {texto_arg(a.descricao)}\n\n"
             f"**Notas:** {data}: {a.notas or 'dito pelo usuário.'}\n")
    gravar(arq, datar(det.rstrip("\n") + "\n\n" + bloco))
    L = tab.split("\n")
    inserir_linha_tabela(L, "I", montar_linha([cod, celula(a.titulo), celula(a.status), data, ""]),
                         lambda c: c and c[0] == "id")
    if novo:
        for k, l in enumerate(L):
            if "Hoje:" in l and "Ideias I-" in l:
                L[k] = re.sub(r"\.?\s*$", "", l) + f" · {link(arq)}."
                break
        else:
            print("aviso: não achei a linha 'Hoje:' em Ideias.md; linke o arquivo novo à mão")
    gravar(j.ideias, datar("\n".join(L)))
    print(f"{cod} registrada: tabela de Ideias.md + bloco em {rel(arq)}{' (arquivo novo)' if novo else ''}.")
    if not SECO:
        auto_compactar(j, "I")


def cmd_ideia_status(a):
    j = jogo()
    t, n = norm_id(a.id)
    if t != "I":
        erro("use um ID de ideia (I-xxx)")
    cod = f"I-{n:03d}"
    f0, L, i = j.acha_linha("I", n)
    if i is None:
        erro(f"{cod} não está na tabela de Ideias.md nem nas partes antigas")
    c = partes_linha(L[i])
    c[2] = celula(a.status)
    if a.concluida:
        while len(c) < 5:
            c.append("")
        c[4] = a.concluida
    L[i] = montar_linha(c)
    gravar(f0, datar("\n".join(L)))
    arq, _, _ = j.faixa("I", n)
    if arq.exists():
        D = ler(arq).split("\n")
        ini = next((k for k, l in enumerate(D) if re.match(rf"^### {cod}\b", l)), None)
        if ini is not None:
            fim = next((k for k in range(ini + 1, len(D)) if re.match(r"^#{1,3} ", D[k])), len(D))
            for k in range(ini, fim):
                if D[k].startswith("| Status |"):
                    D[k] = f"| Status | {celula(a.status)} |"
                elif a.concluida and D[k].startswith("| Concluída |"):
                    D[k] = f"| Concluída | {a.concluida} |"
                elif a.nota and D[k].startswith("**Notas:**"):
                    D[k] = D[k].rstrip() + f" {a.data or HOJE}: {a.nota}"
            gravar(arq, datar("\n".join(D)))
    print(f"{cod}: status '{a.status}' na tabela e no bloco.")


def cmd_pergunta(a):
    j = jogo()
    L = ler(j.perguntas).split("\n")
    n = max(max_id(ler(f), "P") for f in j.tabelas("P") if f.exists()) + 1
    inserir_linha_tabela(L, "P", montar_linha([f"P-{n:03d}", celula(texto_arg(a.texto)), celula(a.resolucao)]),
                         lambda c: c and c[0] == "id")
    gravar(j.perguntas, datar("\n".join(L)))
    print(f"P-{n:03d} registrada em {rel(j.perguntas)}.")
    auto_compactar(j, "P")


def cmd_responder(a):
    j = jogo()
    t, n = norm_id(a.id)
    if t != "P":
        erro("use um ID de pergunta (P-xxx)")
    f0, L, i = j.acha_linha("P", n)
    if i is None:
        erro(f"P-{n:03d} não encontrada")
    c = partes_linha(L[i])
    c[-1] = celula(texto_arg(a.resolucao))
    L[i] = montar_linha(c)
    gravar(f0, datar("\n".join(L)))
    print(f"P-{n:03d}: resolução atualizada em {rel(f0)}.")
    auto_compactar(j, "P")


def cmd_estado(a):
    j = jogo()
    L = ler(j.estado).split("\n")
    sep, rows = historico_estado(L)
    if sep is None:
        erro("seção '## Histórico' com tabela 'Data | O que mudou' não encontrada no Estado Atual")
    L.insert(sep + 1, montar_linha([a.data or HOJE, celula(texto_arg(a.texto))]))
    _, rows = historico_estado(L)
    sobra = rows[a.manter:]
    movidas = [L[i] for i in sobra]
    for i in reversed(sobra):
        del L[i]
    gravar(j.estado, datar("\n".join(L)))
    print(f"Estado Atual: linha nova no topo do histórico ({min(len(rows), a.manter)} linhas ficam).")
    if movidas:
        H = ler(j.hist_estado).split("\n")
        tb = acha_tabela(H, lambda c: c and c[0] == "data")
        if not tb:
            erro("tabela do histórico antigo não encontrada")
        for k, linha in enumerate(movidas):
            H.insert(tb[0] + 2 + k, linha)
        gravar(j.hist_estado, datar("\n".join(H)))
        print(f"{len(movidas)} linha(s) antiga(s) foram para o topo de {rel(j.hist_estado)}.")


def mapa_onde(j, chave, valor):
    L = ler(j.mapa).split("\n")
    achou = False
    for k, l in enumerate(L):
        m = re.match(r"^\|\s*\*{0,2}([^|*]+?)\*{0,2}\s*\|", l)
        if m and m.group(1) == chave:
            rot = "| **%s** |" % chave if "**" in l.split("|")[1] else "| %s |" % chave
            L[k] = f"{rot} {celula(valor)} |"
            achou = True
        elif m and m.group(1) == "Atualizado em":
            L[k] = f"| Atualizado em | {HOJE} |"
    if not achou:
        erro(f"linha '{chave}' não encontrada na tabela 'Onde estamos' do Mapa")
    gravar(j.mapa, datar("\n".join(L)))
    print(f"Mapa: '{chave}' atualizado.")


def cmd_passo(a):
    mapa_onde(jogo(), "Próximo passo", texto_arg(a.texto))


def cmd_fase(a):
    mapa_onde(jogo(), "Fase atual", texto_arg(a.texto))


def cmd_marcar(a):
    j = jogo()
    L = ler(j.mapa).split("\n")
    de, para = ("- [x]", "- [ ]") if a.desmarcar else ("- [ ]", "- [-]" if a.adiar else "- [x]")
    if a.linha:
        cands = [a.linha - 1] if L[a.linha - 1].startswith(de) else []
    else:
        cands = [k for k, l in enumerate(L) if l.startswith(de) and norm(a.trecho) in norm(l)]
    if len(cands) != 1:
        lista = "\n  ".join(f"L{k + 1} {cortar(L[k], 140)}" for k in cands[:15]) or "(nenhuma)"
        erro(f"preciso de exatamente 1 item '{de}' com esse trecho; achei {len(cands)}:\n  {lista}\n"
             "Use um trecho mais longo ou --linha N.")
    k = cands[0]
    L[k] = para + L[k][len(de):]
    if a.desmarcar:
        L[k] = re.sub(r"\s\*\(\d{4}-\d{2}-\d{2}[^)]*\)\*\s*$", "", L[k])
    if not a.desmarcar and not a.sem_data:
        L[k] = L[k].rstrip() + (f" *({a.data or HOJE}, {a.nota})*" if a.nota else f" *({a.data or HOJE})*")
    gravar(j.mapa, datar("\n".join(L)))
    print(f"Mapa L{k + 1}: {cortar(L[k], 160)}")


def cmd_item(a):
    j = jogo()
    L = ler(j.mapa).split("\n")
    alvo = None
    for (i, f, n, t) in secoes(L):
        if n == 2 and re.match(rf"^Fase {re.escape(a.fase)}(?![0-9A-Za-z])", t):
            alvo = (i, f, t)
            break
    if not alvo:
        erro(f"fase '{a.fase}' não encontrada (veja: vault proximo --fases)")
    i, f, t = alvo
    itens = [k for k in range(i, f) if re.match(r"^- \[[ x\-]\]", L[k])]
    pos = (itens[-1] + 1) if itens else i + 1
    L.insert(pos, f"- [ ] {texto_arg(a.texto)}")
    gravar(j.mapa, datar("\n".join(L)))
    print(f"Mapa: item novo em '{t}' (L{pos + 1}).")


def area_de_sistemas(d):
    """Sistemas/<Área>/ (guia 10, regra 3): o _Índice dos Sistemas da pasta de cima lista tudo; a área não tem índice próprio."""
    return Path(d).parent.name == "Sistemas"


def achar_indice_pasta(pasta):
    for d in (pasta, pasta.parent):
        idx = sorted(d.glob("_*ndice*.md"))
        if idx:
            return idx[0]
        if d.parent == PROJETOS:
            vg = d / "00 - Visão Geral.md"
            if vg.exists():
                return vg
        if d.name not in PARTES and not area_de_sistemas(d):
            break
    return None


def registrar_no_indice(idx, nota, resumo, status):
    L = ler(idx).split("\n")
    pasta = sem_md(rel(nota.parent)) + "/"
    tab = [k for k, l in enumerate(L) if l.startswith("| [[") and pasta in l]
    bul = [k for k, l in enumerate(L) if re.match(r"^- \[\[", l) and pasta in l]
    if not tab:
        tb = acha_tabela(L, lambda c: c and c[0] in ("sistema", "nota", "notas", "arquivo"))
        if tb and tb[1] == tb[0] + 1:
            tab = [tb[1]]
    if tab:
        k = tab[-1]
        cab = [norm(c) for c in cabecalho_de(L, k)]
        alias = re.sub(r"^Sistema - ", "", nota.stem)
        cells = []
        for h in cab:
            if not cells:
                cells.append(link(nota, alias, tabela=True))
            elif h.startswith("status"):
                cells.append(f"{status} ({HOJE})")
            elif "resumo" in h or "descri" in h or "o que" in h:
                cells.append(celula(resumo))
            elif h.startswith("data"):
                cells.append(HOJE)
            else:
                cells.append("")
        L.insert(k + 1, montar_linha(cells))
        como = "linha na tabela"
    elif bul:
        k = bul[-1]
        tem_texto = bool(re.search(r"\]\]\s*\S", L[k]))
        L.insert(k + 1, f"- {link(nota)}" + (f": {resumo}" if tem_texto else ""))
        como = "item na lista"
    else:
        rel_k = next((k for k in range(len(L) - 1, -1, -1) if L[k].startswith("Relacionados")), len(L))
        L.insert(rel_k, f"- {link(nota)}: {resumo}")
        como = "item no fim (sem lista certa: confira)"
    gravar(idx, datar("\n".join(L)))
    return como


def cmd_nova_nota(a):
    pasta = resolver_pasta(a.pasta)
    if a.status not in STATUS:
        erro("status fora do vocabulário: " + ", ".join(STATUS))
    nome = a.titulo.strip()
    p = pasta / f"{nome}.md"
    if p.exists():
        erro(f"já existe: {rel(p)}")
    idx = achar_indice_pasta(pasta)
    jd = next((d for d in lista_jogos() if d == pasta or d in pasta.parents), None)
    tags = [x.strip() for x in a.tags.split(",")] if a.tags else ["roblox", slug(a.tipo)] + ([slug(jd.name)] if jd else [])
    corpo = texto_arg(a.corpo) if a.corpo else ""
    if not corpo and a.tipo == "sistema" and (RAIZ / "_Templates" / "Sistema de Jogo.md").exists():
        t = ler(RAIZ / "_Templates" / "Sistema de Jogo.md")
        corpo = FM.sub("", t).replace("{{title}}", re.sub(r"^Sistema - ", "", nome)).strip()
        corpo = re.sub(r"^# .*\n", "", corpo)
    corpo = re.sub(r"^# .*\n+", "", corpo.strip() + "\n")
    rodape = f"\n\nRelacionados: {link(idx)}" if idx and "Relacionados:" not in corpo else ""
    txt = (f"---\ntipo: {a.tipo}\nstatus: {a.status}\nverificacao: {a.verificacao}\ncriado: {HOJE}\n"
           f"atualizado: {HOJE}\nresumo: {a.resumo}\ntags: [{', '.join(tags)}]\n---\n# {nome}\n\n"
           f"{corpo.strip()}{rodape}\n")
    gravar(p, txt)
    print(f"Criada: {rel(p)} ({kb(len(txt.encode('utf-8')))})")
    if idx and not a.sem_indice:
        print(f"Índice {rel(idx)}: {registrar_no_indice(idx, p, a.resumo, a.status)}")
    elif not idx:
        print("aviso: a pasta não tem _Índice; linke a nota de algum lugar (senão vira órfã)")


def cmd_datar(a):
    for q in a.notas:
        p = achar_nota(q)
        gravar(p, datar(ler(p), a.data))
        print(f"atualizado: {a.data or HOJE} em {rel(p)}")


# ============================================================== ORGANIZAR
def sugestao(p, k=3):
    L = ler(p).split("\n")
    ss = sorted(((tam_bloco(L, i, f), t) for (i, f, n, t) in secoes(L) if n == 2), reverse=True)[:k]
    return ", ".join(f"{cortar(t, 40)} ({kb(b)})" for b, t in ss) or "sem seções ##"


def pula_indice(d):
    partes = set(d.relative_to(RAIZ).parts) if d != RAIZ else set()
    return d == RAIZ or d.parent == PROJETOS or bool(partes & PARTES) or "_Templates" in partes or area_de_sistemas(d)


def links_de(texto):
    return {x.strip().rstrip("\\") for x in re.findall(r"\[\[([^\]|#\\]+)", texto)}


def cmd_saude(a, resumido=False):
    erros, avisos, info = [], [], []
    todas = list(notas(RAIZ))
    for p in todas:
        if em_historico(p) or "_Templates" in p.parts:
            continue
        s = p.stat().st_size
        av, mx = limites(p)
        if p.name in ENTRADA:
            if s > LIM_ENTRADA:
                erros.append(f"{rel(p)}: {kb(s)}, porta de entrada acima de 8 KB: cortar")
        elif s > mx:
            erros.append(f"{rel(p)}: {kb(s)} (máx. {mx // KB} KB): dividir. Maiores seções: {sugestao(p)}")
        elif s > av:
            avisos.append(f"{rel(p)}: {kb(s)}. Maiores seções: {sugestao(p)}")
        # a linha de links fecha a nota; no meio, ela some entre seções acrescentadas depois (vault anexar já evita)
        Lr = ler(p).rstrip("\n").split("\n")
        rr = [i for i, l in enumerate(Lr) if _eh_rel(l)]
        if rr and rr[-1] != _ultima_util(Lr, 0, len(Lr)) - 1:
            info.append(f"{rel(p)}: linha 'Relacionados' no meio da nota (L{rr[-1] + 1}): levar para o fim")
    for dp, ds, fs in os.walk(RAIZ):
        ds[:] = [x for x in ds if x not in IGNORAR and x != FRIA]
        d = Path(dp)
        md = [d / f for f in fs if f.endswith(".md")]
        if not md or pula_indice(d):
            continue
        projeto = PROJETOS in d.parents
        limite = 30 if projeto else 15
        if len(md) > limite:
            avisos.append(f"{rel(d)}/: {len(md)} notas (mais de {limite}): agrupar em subpastas por assunto, "
                          "cada uma com _Índice (vault mover; guia 10, regra 5)")
        idx = [x for x in md if x.name.startswith("_") and "ndice" in x.name]
        if not idx:
            if d.name not in SEM_INDICE:
                avisos.append(f"{rel(d)}/: pasta sem _Índice")
            continue
        lk = links_de(ler(idx[0]))
        stems = {x.split("/")[-1] for x in lk}
        no_indice = [x for x in md if sem_md(rel(x)) in lk or x.stem in stems]
        lk2 = set()
        for x in no_indice:
            lk2 |= links_de(ler(x))
        stems2 = {x.split("/")[-1] for x in lk2}
        for x in md:
            if x in idx or x in no_indice:
                continue
            if sem_md(rel(x)) in lk2 or x.stem in stems2:
                continue  # parte de uma nota do índice: ok
            info.append(f"fora do índice da pasta (e não é parte de nota do índice): {rel(x)}")
    for jd in lista_jogos():
        j = Jogo(jd)
        ids_faixas = set()
        for f in j.arquivos_faixa("D"):
            m = re.search(r"D-(\d+) a D-(\d+)", f.name)
            L = ler(f).split("\n")
            rows = linhas_id(L, "D")
            if not rows:
                continue
            ncab = len(cabecalho_de(L, rows[0]))
            for i in rows:
                c = partes_linha(L[i])
                n = int(c[0][2:])
                ids_faixas.add(n)
                if m and not int(m.group(1)) <= n <= int(m.group(2)):
                    erros.append(f"{f.name}: {c[0]} fora da faixa do arquivo")
                if len(c) != ncab:
                    erros.append(f"{f.name}: {c[0]} tem {len(c)} colunas (a tabela tem {ncab})")
            cap = (int(m.group(2)) - int(m.group(1)) + 1) if m else POR_ARQ["D"]
            if len(rows) > cap:
                erros.append(f"{f.name}: {len(rows)} decisões (a faixa tem {cap})")
        if j.indice_d.exists():
            ids_idx = set()
            for f in j.tabelas("D"):
                ids_idx |= {int(x) for x in re.findall(r"(?m)^\| D-(\d+) \|", ler(f))}
            for n in sorted(ids_faixas - ids_idx):
                erros.append(f"{j.nome}: D-{n:03d} existe na faixa mas falta no índice 03 - Decisões")
            for n in sorted(ids_idx - ids_faixas):
                if j.faixa("D", n)[0].exists():
                    erros.append(f"{j.nome}: D-{n:03d} está no índice mas falta no arquivo da faixa")
        for f in j.arquivos_faixa("I"):
            m = re.search(r"I-(\d+) a I-(\d+)", f.name)
            ids = [int(x) for x in re.findall(r"(?m)^### I-(\d+)", ler(f))]
            cap = (int(m.group(2)) - int(m.group(1)) + 1) if m else POR_ARQ["I"]
            if len(ids) > cap:
                erros.append(f"{f.name}: {len(ids)} ideias (a faixa tem {cap})")
            for n in ids:
                if m and not int(m.group(1)) <= n <= int(m.group(2)):
                    erros.append(f"{f.name}: I-{n:03d} fora da faixa do arquivo")
        if j.estado.exists():
            _, rows = historico_estado(ler(j.estado).split("\n"))
            if len(rows) > 6:
                avisos.append(f"{j.nome}: Estado Atual com {len(rows)} linhas de histórico (máx. 6): use 'vault estado'")
        sem = [p.stem for p in notas(jd) if not em_historico(p) and "resumo" not in meta(ler(p))]
        if sem:
            info.append(f"{j.nome}: {len(sem)} nota(s) sem 'resumo:': " + ", ".join(sem[:10]) + (" …" if len(sem) > 10 else ""))
        if j.mapa.exists():
            L = ler(j.mapa).split("\n")
            for (i, f, n, t) in secoes(L):
                if n == 2 and t.startswith("Fase") and "conclu" not in norm(t):
                    itens = [l for l in L[i:f] if re.match(r"^- \[[ x\-]\]", l)]
                    if itens and all(not l.startswith("- [ ]") for l in itens):
                        info.append(f"{j.nome}: '{cortar(t, 50)}' está toda feita: compactar em uma linha (guia 10)")
    # mídia (imagens, vídeos, arquivos): é o que pode chegar a gigas e pesar no Git (guia 10, regra 6)
    midia, nmidia = 0, 0
    for dp, ds, fs in os.walk(RAIZ):
        ds[:] = [x for x in ds if x not in IGNORAR]
        for f in fs:
            if f.endswith(".md") or f.endswith(".tmp~"):
                continue
            p = Path(dp) / f
            s = p.stat().st_size
            midia, nmidia = midia + s, nmidia + 1
            ext = p.suffix.lower()
            if s > LIM_MIDIA_AVISO:
                avisos.append(f"{rel(p)}: {kb(s)}, arquivo pesado no Vault (máx. 2 MB): "
                              + ("vault imagem ... --substituir" if ext in IMAGENS else "guardar fora do Git (guia 10, regra 6)"))
            elif ext in IMAGENS and ext != ".webp" and s > LIM_IMAGEM_INFO:
                info.append(f"{rel(p)}: imagem {ext} de {kb(s)}: converter com vault imagem \"{rel(p)}\" --substituir")
    # tempo de ler todas as notas (é o custo de cada 'vault buscar'); passou de 2 s, criar índice de busca
    t0 = dt.datetime.now()
    total = 0
    for p in notas(RAIZ, frias=True):
        total += len(ler(p).encode("utf-8"))
    seg = (dt.datetime.now() - t0).total_seconds()
    if seg > 2:
        avisos.append(f"ler as notas levou {seg:.1f} s: a busca ficou lenta, criar índice de busca (guia 10, limites honestos)")
    nnotas = len(list(notas(RAIZ, frias=True)))
    if not resumido:
        for titulo, itens in (("ERROS", erros), ("AVISOS", avisos)):
            if itens:
                print(f"== {titulo}")
                for x in itens:
                    print("  - " + x)
        if info and a.v:
            print("== INFORMAÇÕES")
            for x in info:
                print("  - " + x)
        print(f"Vault: {nnotas} notas, {kb(total)} (~{total / 3.5 / 1000:.0f} mil tokens se lido inteiro; nunca ler inteiro)"
              f" · leitura de todas: {seg:.2f} s · mídia: {nmidia} arquivo(s), {midia / KB / KB:.1f} MB")
    print(f"Saúde: {len(erros)} erro(s), {len(avisos)} aviso(s), {len(info)} informação(ões)"
          + ("" if (a.v or not info) else " (detalhes: vault saude -v)"))
    return len(erros)


def cmd_auditar(a):
    ps = RAIZ / "00 - Guias" / "Auditoria-Vault.ps1"
    cmd = ("[Console]::OutputEncoding=[Text.Encoding]::UTF8; "
           f"& '{ps}' -Raiz '{RAIZ}'")
    r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", cmd],
                       capture_output=True)
    out = r.stdout.decode("utf-8", errors="replace").replace("\r", "")
    secao, achados, novos, avisos, final = "", [], 0, [], ""
    for l in out.split("\n"):
        if l.startswith("== "):
            secao = l[3:]
        elif l.startswith("  - "):
            esperado = l.strip().startswith("- README.md")
            novos += 0 if esperado else 1
            achados.append(f"[{secao}] {l.strip()[2:]}" + ("  (esperado)" if esperado else ""))
        elif l.startswith("  aviso:"):
            avisos.append(l.strip()[7:].strip())
        elif l.startswith("Arquivos:"):
            final = l.strip()
    print("Auditoria (PS): " + (final or "sem saída! " + cortar(r.stderr.decode("utf-8", "replace"), 300)))
    for x in achados:
        print("  - " + x)
    if avisos and a.v:
        print("  Tamanho (aviso 12 KB): " + "; ".join(avisos))
    elif avisos:
        print(f"  {len(avisos)} aviso(s) de tamanho (veja: vault saude)")
    print(f"Achados novos (além dos 2 esperados do README): {novos}")
    cmd_saude(a, resumido=True)


BLOCO_IDX = 60  # linhas de índice por parte (3 arquivos de decisões de 20)


def compactar_indice(j, t, forcar=False):
    """Move as linhas de blocos completos de 60 IDs do índice principal para partes; devolve mensagens."""
    if t == "D":
        principal, pasta, nome = j.indice_d, j.dir / "Decisões", "Índice D-{a:03d} a D-{b:03d}.md"
        oque = "decisões"
    else:
        principal, pasta, nome = j.ideias, j.dir / "Ideias", "Resumo I-{a:03d} a I-{b:03d}.md"
        oque = "ideias"
    if not principal.exists():
        return []
    texto = ler(principal)
    if not forcar and len(texto.encode("utf-8")) <= LIM_AVISO:
        return []
    L = texto.split("\n")
    rows = linhas_id(L, t)
    if not rows:
        return []
    maxn = max(int(partes_linha(L[i])[0][2:]) for i in rows)
    limite = (maxn - 1) // BLOCO_IDX * BLOCO_IDX
    mover = [i for i in rows if int(partes_linha(L[i])[0][2:]) <= limite]
    if not mover:
        return [f"{principal.name}: nenhum bloco completo de {BLOCO_IDX} {oque} para mover ainda"]
    cab_a, _ = limites_tabela(L, rows[0])
    cab, sep = L[cab_a], L[cab_a + 1]
    msgs, links_novos = [], []
    grupos = {}
    for i in mover:
        n = int(partes_linha(L[i])[0][2:])
        a = (n - 1) // BLOCO_IDX * BLOCO_IDX + 1
        grupos.setdefault(a, []).append(L[i])
    for a, linhas in sorted(grupos.items()):
        b = a + BLOCO_IDX - 1
        dest = pasta / nome.format(a=a, b=b)
        if dest.exists():
            D = ler(dest).split("\n")
            ult = linhas_id(D, t)
            pos = (ult[-1] + 1) if ult else acha_tabela(D, lambda c: c and c[0] == "id")[1] + 1
            D[pos:pos] = linhas
            novo = datar("\n".join(D))
        else:
            novo = (f"---\ntipo: índice\nstatus: ativo\nverificacao: n/a\ncriado: {HOJE}\natualizado: {HOJE}\n"
                    f"resumo: Parte antiga do índice: {oque} {t}-{a:03d} a {t}-{b:03d} do {j.nome}\n"
                    f"tags: [roblox, {oque}, índice, {slug(j.nome)}]\n---\n"
                    f"# Índice de {oque} {t}-{a:03d} a {t}-{b:03d} · {j.nome}\n\n"
                    f"Parte antiga de {link(principal)} (separada para o índice não passar de 16 KB). "
                    f"Buscar por ID: `vault id {t}-0xx`.\n\n{cab}\n{sep}\n" + "\n".join(linhas) + "\n")
            links_novos.append(link(dest, f"{t}-{a:03d} a {t}-{b:03d}"))
        gravar(dest, novo)
        msgs.append(f"{len(linhas)} linha(s) de {oque} foram para {rel(dest)}")
    for i in reversed(mover):
        del L[i]
    if links_novos:
        k = next((i for i, l in enumerate(L) if l.startswith("**Índices antigos:**")), None)
        if k is None:
            a_tab, _ = limites_tabela(L, linhas_id(L, t)[0]) if linhas_id(L, t) else (cab_a, 0)
            L[a_tab:a_tab] = ["**Índices antigos:** " + " · ".join(links_novos), ""]
        else:
            L[k] = L[k].rstrip() + " · " + " · ".join(links_novos)
    antes = len(rows)
    depois = len(linhas_id(L, t)) + len(mover)
    if antes != depois:
        erro("verificação da compactação falhou; nada mais foi gravado")
    gravar(principal, datar("\n".join(L)))
    msgs.append(f"{principal.name}: {len(linhas_id(L, t))} linha(s) ficaram no índice principal")
    return msgs


def compactar_perguntas(j, forcar=False):
    if not j.perguntas.exists():
        return []
    texto = ler(j.perguntas)
    if not forcar and len(texto.encode("utf-8")) <= LIM_AVISO:
        return []
    L = texto.split("\n")
    rows = linhas_id(L, "P")
    resp = [i for i in rows if partes_linha(L[i])[-1].startswith("✅")]
    if not resp:
        return ["Perguntas: nenhuma respondida (✅) para mover"]
    dest = j.dir / "Histórico" / "Perguntas Respondidas.md"
    linhas = [L[i] for i in resp]
    if dest.exists():
        D = ler(dest).split("\n")
        tb = acha_tabela(D, lambda c: c and c[0] == "id")
        D[tb[1] + 1:tb[1] + 1] = linhas
        novo = datar("\n".join(D))
    else:
        cab_a, _ = limites_tabela(L, rows[0])
        novo = (f"---\ntipo: histórico\nstatus: ativo\nverificacao: n/a\ncriado: {HOJE}\natualizado: {HOJE}\n"
                f"resumo: Perguntas já respondidas do {j.nome} (a resposta aponta a decisão)\n"
                f"tags: [roblox, perguntas, histórico, {slug(j.nome)}]\n---\n# Perguntas respondidas · {j.nome}\n\n"
                f"Saíram de {link(j.perguntas)} para ela ficar só com as abertas. Buscar: `vault id P-0xx`.\n\n"
                f"{L[cab_a]}\n{L[cab_a + 1]}\n" + "\n".join(linhas) + "\n")
    for i in reversed(resp):
        del L[i]
    if not any("Perguntas Respondidas" in l for l in L):
        tb = acha_tabela(L, lambda c: c and c[0] == "id")
        L[tb[0]:tb[0]] = [f"**Respondidas:** {link(dest)}", ""]
    gravar(dest, novo)
    gravar(j.perguntas, datar("\n".join(L)))
    return [f"{len(linhas)} pergunta(s) respondida(s) foram para {rel(dest)}"]


def cmd_compactar(a):
    j = jogo()
    msgs = compactar_indice(j, "D", a.forcar) + compactar_indice(j, "I", a.forcar) + compactar_perguntas(j, a.forcar)
    print("\n".join(msgs) if msgs else "Nada a compactar (índices abaixo de 12 KB; use --forcar para fazer mesmo assim).")


def auto_compactar(j, t):
    msgs = compactar_perguntas(j) if t == "P" else compactar_indice(j, t)
    for m in msgs:
        if "nenhum" not in m:
            print("compactado: " + m)


def cmd_mover_secao(a):
    p = achar_nota(a.nota)
    s = ler(p)
    L = s.split("\n")
    i, f, n, t = escolher_secao(L, a.titulo, a.n, rel(p))
    bloco = L[i:f]
    while bloco and not bloco[-1].strip():
        bloco.pop()
    dest = (RAIZ / a.destino) if "/" in a.destino else (p.parent / a.destino)
    if dest.suffix != ".md":
        dest = dest.with_name(dest.name + ".md")
    m = meta(s)
    if dest.exists():
        alvo = ler(dest).rstrip("\n") + "\n\n" + "\n".join(bloco) + "\n"
    else:
        alvo = (f"---\ntipo: {m.get('tipo', 'parte')}\nstatus: {m.get('status', 'ativo')}\n"
                f"verificacao: {m.get('verificacao', 'n/a')}\ncriado: {HOJE}\natualizado: {HOJE}\n"
                f"resumo: {a.resumo or ('Parte de ' + p.stem + ': ' + limpar(t))}\n"
                f"tags: {m.get('tags', '[roblox]')}\n---\n# {dest.stem}\n\n"
                f"Parte de {link(p)} (separada em {HOJE} para a nota principal não passar de 16 KB).\n\n"
                + "\n".join(bloco) + "\n")
    faltam = [x for x in bloco if x.strip() and x not in alvo.split("\n")]
    if faltam:
        erro(f"verificação falhou: {len(faltam)} linha(s) não chegariam ao destino; nada foi gravado")
    resto = L[:i] + [L[i], "", f"Movido para {link(dest)} em {HOJE}.", ""] + L[f:]
    novo = datar("\n".join(resto))
    gravar(dest, datar(alvo))
    gravar(p, novo)
    print(f"Seção '{t}' ({len(bloco)} linhas) movida para {rel(dest)}.")
    print(f"{p.name}: {kb(len(s.encode('utf-8')))} -> {kb(len(novo.encode('utf-8')))} · "
          f"{dest.name}: {kb(len(alvo.encode('utf-8')))}")
    if not dest.exists() or SECO:
        print("Lembre: a nota nova precisa de linha no _Índice da pasta, se a pasta tiver um.")


def cmd_mover(a):
    """Move ou renomeia uma nota e reescreve todos os wikilinks que apontam para ela (no Vault inteiro)."""
    p = achar_nota(a.nota)
    jd = jogo_dir(quieto=True)

    def base_de(caminho):  # relativo à raiz, ao jogo ou à pasta da nota, pelo primeiro trecho que existir
        primeiro = caminho.replace("\\", "/").split("/")[0]
        if "/" in caminho.replace("\\", "/"):
            if (RAIZ / primeiro).is_dir():
                return RAIZ
            if jd and (jd / primeiro).is_dir():
                return jd
        return p.parent

    d = a.destino.replace("\\", "/")
    if d.endswith("/") or (base_de(d) / d).is_dir():
        dest = (base_de(d) / d.rstrip("/")).resolve() / p.name
    else:
        alvo = d if d.endswith(".md") else d + ".md"
        dest = (base_de(alvo) / alvo).resolve()
    if dest.exists():
        erro(f"já existe: {rel(dest)}")
    if not dest.parent.exists() and not a.criar_pasta:
        erro(f"a pasta {rel(dest.parent)} não existe (use --criar-pasta; pasta nova precisa de _Índice)")
    velho, novo = sem_md(rel(p)), sem_md(rel(dest))
    pad_cam = re.compile(r"\[\[" + re.escape(velho) + r"(?=\]\]|\\?\||#)")
    mudou_nome = p.stem != dest.stem
    outros = [x for x in notas(RAIZ, frias=True) if x.stem == p.stem and x != p]
    pad_nome = re.compile(r"\[\[" + re.escape(p.stem) + r"(?=\]\]|\\?\||#)") if (mudou_nome and not outros) else None
    total, arquivos, conteudo = 0, 0, None
    for x in notas(RAIZ, frias=True):
        t = ler(x)
        t2, n1 = pad_cam.subn("[[" + novo, t)
        n2 = 0
        if pad_nome:
            t2, n2 = pad_nome.subn("[[" + dest.stem, t2)
        if n1 + n2:
            total += n1 + n2
            arquivos += 1
            if x != p:
                gravar(x, t2)
            else:
                conteudo = t2
    conteudo = conteudo if conteudo is not None else ler(p)
    if SECO:
        print(f"[seco] moveria {rel(p)} -> {rel(dest)}")
    else:
        dest.parent.mkdir(parents=True, exist_ok=True)
        gravar(dest, conteudo)
        os.remove(p)
    print(f"Movida: {rel(p)} -> {rel(dest)}; {total} link(s) reescrito(s) em {arquivos} nota(s).")
    if mudou_nome and outros:
        print("aviso: há outra nota com o mesmo nome; links só pelo nome ([[Nome]]) não foram trocados")
    print("Confira: vault auditar (links quebrados) e o _Índice da pasta nova.")


def _num_handoff(j):
    return int(re.sub(r"\D", "", meta(ler(j.handoff)).get("numero", "0")) or 0)


def cmd_handoff_guardar(a):
    """Depois de reescrever Handoff.md (e a parte 2): grava uma cópia de cada na pasta Histórico e atualiza o índice.
    A pasta Histórico guarda UM arquivo por handoff (nada é apagado); Handoff.md e a parte 2 têm só o atual."""
    j = jogo()
    if not j.handoff.exists():
        erro("não há Handoff/Handoff.md")
    s = ler(j.handoff)
    m = meta(s)
    num = _num_handoff(j)
    stamp = dt.datetime.now().strftime("%Y-%m-%d %H%M")
    j.hist_handoff.mkdir(parents=True, exist_ok=True)

    def copia(origem_texto, padrao, nome):
        # o mesmo handoff regravado (mesmo número) atualiza a cópia dele; nunca toca nos outros números
        achados = sorted(j.hist_handoff.glob(padrao))
        dest = achados[0] if achados else j.hist_handoff / nome
        t = re.sub(r"^status: .*$", "status: arquivado", origem_texto, count=1, flags=re.M)
        gravar(dest, t)
        return dest

    d1 = copia(s, f"Handoff {num:03d} - 20*.md", f"Handoff {num:03d} - {stamp}.md")
    partes = [link(d1)]
    if j.handoff2.exists():
        d2 = copia(ler(j.handoff2), f"Handoff {num:03d} - parte 2 - *.md", f"Handoff {num:03d} - parte 2 - {stamp}.md")
        partes.append(link(d2))
    frase = a.frase or m.get("resumo", "")
    linha = f"| {num:03d} | {HOJE} | {frase} | {' e '.join(partes)} · **atual**: {link(j.handoff)} |"
    if j.idx_handoff.exists():
        I = ler(j.idx_handoff)
        linhas = I.split("\n")
        feito = False
        for i, l in enumerate(linhas):
            if re.match(rf"\|\s*{num:03d}\s*\|", l):
                linhas[i] = linha
                feito = True
            elif l.startswith("|"):
                linhas[i] = re.sub(r" · \*\*atual\*\*: \[\[[^\]]*\]\]", "", re.sub(r"atual: (\[\[[^\]]*Handoff\]\])", r"\1", l))
        if not feito:
            # depois da última linha da tabela
            ult = max(i for i, l in enumerate(linhas) if l.startswith("| ") and re.match(r"\|\s*\d+\s*\|", l))
            linhas.insert(ult + 1, linha)
        gravar(j.idx_handoff, datar("\n".join(linhas)))
    print("Guardado no Histórico: " + " e ".join(partes))
    print(f"Índice dos handoffs atualizado (linha {num:03d}). Agora: vault auditar, e commit só se o usuário pedir.")


def cmd_handoff_arquivar(a):
    print("(o comando agora se chama handoff-guardar: ele grava o handoff NOVO no Histórico DEPOIS de reescrever o atual)")
    cmd_handoff_guardar(a)


def cmd_handoff_ler(a):
    """Imprime o handoff atual (e a parte 2); com um número, o daquele handoff no Histórico. Nunca o Histórico inteiro."""
    j = jogo()
    if a.numero is None:
        for p in (j.handoff, j.handoff2):
            if p.exists():
                print(f"===== {rel(p)} =====")
                print(ler(p))
        print("(Isto é o handoff ATUAL. Os antigos: vault handoff-ler N.)")
        return
    achados = sorted(j.hist_handoff.glob(f"Handoff {a.numero:03d} - *.md"))
    if not achados:
        erro(f"não há handoff nº {a.numero} no Histórico (vault handoff-ler sem número lê o atual)")
    for p in achados:
        print(f"===== {rel(p)} =====")
        print(ler(p))


def cmd_novo_jogo(a):
    nome = a.nome.strip()
    d = PROJETOS / nome
    if d.exists():
        erro(f"já existe: {rel(d)}")
    j = Jogo(d)
    sl = slug(nome)
    P = f"14 - Projetos/{nome}"

    def fm(tipo, resumo, tags, extra=""):
        return (f"---\ntipo: {tipo}\nstatus: ativo\nverificacao: n/a\ncriado: {HOJE}\natualizado: {HOJE}\n{extra}"
                f"resumo: {resumo}\ntags: [roblox, {tags}, {sl}]\n---\n")

    arquivos = {
        "00 - Visão Geral.md": fm("projeto", f"Porta de entrada do {nome}: conceito, lugar no Roblox e links de todas as notas", "projeto")
        + f"# {nome}\n\n## Conceito (o que o usuário disse)\n(não dito ainda)\n\n## Lugar no Roblox\nplaceId: (não dito) · nome no Studio: (não dito)\n\n"
          f"## Notas do projeto\n- [[{P}/01 - Estado Atual]] · [[{P}/02 - Arquitetura]] · [[{P}/03 - Decisões]] · [[{P}/04 - Design do Jogo]]\n"
          f"- [[{P}/05 - Mapa do Projeto]] · [[{P}/Perguntas e Pendências]] · [[{P}/Ideias/Ideias]]\n"
          f"- [[{P}/Sistemas/_Índice dos Sistemas]] · [[{P}/Sistemas/Mapa de Código]] · [[{P}/Handoff/Handoff]]\n\n"
          f"Relacionados: [[14 - Projetos/_Índice]]\n",
        "01 - Estado Atual.md": fm("estado", f"Onde o {nome} está agora: o que funciona, o que falta, problemas e últimas mudanças", "estado")
        + f"# Estado atual · {nome}\n\n## Em uma frase\nProjeto criado em {HOJE}; nada implementado.\n\n## Em desenvolvimento agora\n-\n\n"
          f"## Funcionando (verificado)\n| Sistema | Verificado como | Data |\n|---|---|---|\n\n## Problemas conhecidos\n-\n\n"
          f"## Próximas tarefas (em ordem)\n- Ver [[{P}/05 - Mapa do Projeto]]\n\n## Histórico\n| Data | O que mudou |\n|---|---|\n"
          f"| {HOJE} | Projeto criado no Vault (estrutura padrão) |\n\nLinhas mais antigas: [[{P}/Histórico/Estado Atual - Histórico]]. Regra: aqui ficam só as 6 últimas.\n",
        "02 - Arquitetura.md": fm("arquitetura", f"Como o {nome} é organizado no Studio (pastas, serviços, fluxo cliente/servidor)", "arquitetura")
        + f"# Arquitetura · {nome}\n\n(preencher quando o primeiro sistema existir)\n\nRelacionados: [[{P}/Sistemas/Mapa de Código]]\n",
        "03 - Decisões.md": fm("decisões", f"Índice das decisões do {nome} (título, data e onde está o texto completo)", "decisões")
        + f"# Decisões · {nome}\n\n**Índice.** O texto completo fica em arquivos de 20 decisões em `Decisões/` (o primeiro: "
          f"[[{P}/Decisões/Decisões D-001 a D-020]]). **Não reabra uma decisão sem o usuário pedir.** Registrar: `vault decisao`.\n\n"
          f"| ID | Data | Título | Texto |\n|---|---|---|---|\n\nRelacionados: [[{P}/05 - Mapa do Projeto]], [[{P}/Perguntas e Pendências]]\n",
        "04 - Design do Jogo.md": fm("design", f"Design do {nome}: loop, papéis, regras (só o que o usuário disse)", "design")
        + f"# Design do jogo · {nome}\n\n(só o que o usuário disse; o resto vira pergunta na hora de implementar)\n\nRelacionados: [[{P}/00 - Visão Geral]]\n",
        "05 - Mapa do Projeto.md": fm("roadmap", f"Roteiro linear do {nome} até o lançamento, com o próximo passo", "roadmap")
        + f"# Mapa do projeto · {nome}\n\n## Onde estamos\n| Item | Valor |\n|---|---|\n| **Fase atual** | **Fase 0 · Preparação** |\n"
          f"| **Próximo passo** | Ouvir o conceito do usuário e montar as fases |\n| Atualizado em | {HOJE} |\n\n"
          f"## Fase 0 · Preparação\n- [ ] Conceito descrito pelo usuário e registrado em [[{P}/04 - Design do Jogo]]\n"
          f"- [ ] Lugar criado no Roblox (placeId anotado na Visão Geral)\n- [ ] Fases seguintes escritas neste mapa\n\n"
          f"## Histórico do mapa\n- {HOJE}: mapa criado.\n\nRelacionados: [[{P}/01 - Estado Atual]]\n",
        "Perguntas e Pendências.md": fm("decisões", f"Perguntas e pendências de decisão do {nome} (P-001 em diante)", "perguntas")
        + f"# Perguntas e pendências · {nome}\n\nPergunte só na hora de implementar. Respondida: ✅ com a data e o ID da decisão; nunca apagar. "
          f"Decisões: [[{P}/03 - Decisões]].\n\n| ID | Pergunta | Resolução |\n|---|---|---|\n",
        "Ideias/Ideias.md": fm("ideias", f"Tabela-resumo das ideias do {nome} (ID, título, status); o texto completo está em Detalhes", "ideias")
        + f"# Ideias · {nome}\n\n> Regras em [[00 - Guias/06 - Padrão de Ideias]]. **Nunca apague uma ideia**; mude o status. Registrar: `vault ideia`.\n\n"
          "Legenda: 💡 ideia · 📌 planejada · 🛠️ em andamento · ✅ feita · ⏸️ pausada · ❌ descartada\n\n## Resumo\n"
          "| ID | Ideia | Status | Registrada | Concluída |\n|---|---|---|---|---|\n\n## Detalhes\n"
          f"O texto completo de cada ideia fica em `Ideias/Detalhes/` (15 por arquivo). Hoje: [[{P}/Ideias/Detalhes/Ideias I-001 a I-015]].\n",
        "Sistemas/_Índice dos Sistemas.md": fm("índice", f"Lista dos sistemas do {nome}, seus status e dependências", "sistemas")
        + f"# Índice dos sistemas · {nome}\n\nRegras: [[00 - Guias/04 - Como Adicionar um Sistema]]. Nota nova: `vault nova-nota`.\n\n"
          "## Sistemas\n| Sistema | Status | Verificação | Resumo |\n|---|---|---|---|\n\n"
          f"## Consulta\n- [[{P}/Sistemas/Mapa de Código]]\n",
        "Sistemas/Mapa de Código.md": fm("referência", f"Todos os scripts, remotos e pastas do {nome} no Studio, com a nota de cada um", "código")
        + f"# Mapa de código · {nome}\n\n| Caminho no Studio | Tipo | O que faz | Nota |\n|---|---|---|---|\n\nRelacionados: [[{P}/02 - Arquitetura]]\n",
        "Handoff/Handoff.md": fm("handoff", f"Handoff do {nome}: resumo para o próximo chat", "handoff", f"numero: 1\nprojeto: {nome}\n")
        + f"# Handoff · {nome}\n\n## Em uma frase\nProjeto criado em {HOJE}; nada implementado.\n\n## Próximo passo imediato\n"
          f"Ver [[{P}/05 - Mapa do Projeto]].\n\nProtocolo: [[00 - Guias/09 - Protocolo de Handoff]]\n",
        "Handoff/Handoff - Detalhes Técnicos.md": fm("handoff", f"Parte 2 do handoff do {nome} (só o que vale agora): como trabalhar, código, regras fixas, armadilhas", "handoff", f"numero: 1\nprojeto: {nome}\n")
        + f"# Handoff nº 1 · parte 2: detalhes técnicos · {nome}\n\nParte 1: [[{P}/Handoff/Handoff]]. Reescrita por inteiro a cada handoff, só com o AGORA (modelo `_Templates/Handoff - Detalhes Técnicos`).\n\n"
          "## 1. Como trabalhar\n(nada ainda)\n",
        "Handoff/_Índice dos Handoffs.md": fm("índice", f"Lista dos handoffs do {nome}", "handoff")
        + f"# Handoffs · {nome}\n\n**Estrutura (padrão de todos os projetos, D-175):** só o **atual** [[{P}/Handoff/Handoff]] e a parte 2 [[{P}/Handoff/Handoff - Detalhes Técnicos]] são lidos num chat novo (`vault handoff-ler`). Cada handoff já feito é **um arquivo** em `Histórico/`; não leia a pasta sem pedido. Como fazer: [[00 - Guias/09 - Protocolo de Handoff]].\n\n"
          f"| Nº | Data | Em uma frase | Arquivo |\n|---|---|---|---|\n| 001 | {HOJE} | Projeto criado | [[{P}/Handoff/Histórico/Handoff 001 - {HOJE} 0000]] · **atual**: [[{P}/Handoff/Handoff]] |\n",
        "Handoff/Histórico/Handoff 001 - " + HOJE + " 0000.md": fm("handoff", f"Handoff nº 1 do {nome} (cópia do histórico)", "handoff", f"numero: 1\nprojeto: {nome}\n").replace("status: ativo", "status: arquivado")
        + f"# Handoff nº 1 · {nome}\n\nProjeto criado em {HOJE}; nada implementado.\n",
        "Histórico/Estado Atual - Histórico.md": fm("histórico", f"Linhas antigas do histórico do Estado Atual do {nome} (mais recente em cima)", "histórico")
        + f"# Estado Atual · histórico antigo · {nome}\n\nLinhas que saíram de [[{P}/01 - Estado Atual]] (mais recente em cima).\n\n"
          "| Data | O que mudou |\n|---|---|\n",
    }
    arquivos["Decisões/Decisões D-001 a D-020.md"] = modelo_faixa_d(j, 1, 20)
    arquivos["Ideias/Detalhes/Ideias I-001 a I-015.md"] = modelo_faixa_i(j, 1, 15)
    for r, txt in arquivos.items():
        gravar(d / r, txt)
    idx = PROJETOS / "_Índice.md"
    if idx.exists():
        L = ler(idx).split("\n")
        k = next((i for i, l in enumerate(L) if l.startswith("(Ao criar um jogo novo")), None)
        if k is not None:
            L.insert(k, f"| {nome} | `{a.lugar or '(não dito)'}` | [[{P}/Handoff/Handoff]] | [[{P}/Handoff/_Índice dos Handoffs]] |")
        k = next((i for i, l in enumerate(L) if l.startswith("## Projetos ativos")), None)
        if k is not None:
            L.insert(k + 1, f"- [[{P}/00 - Visão Geral|{nome}]]: [[{P}/01 - Estado Atual|estado atual]] · "
                            f"[[{P}/05 - Mapa do Projeto|mapa]]")
        gravar(idx, datar("\n".join(L)))
    print(f"Jogo criado: {P} ({len(arquivos)} notas) e linhas em 14 - Projetos/_Índice.")
    print("Falta: conceito do usuário, placeId, e citar o jogo no README se for o principal. Use --jogo "
          f"\"{nome}\" nos comandos enquanto houver mais de um jogo.")


# ================================================================== GIT
def cmd_status(a):
    _, cab = git("status", "-sb")
    linhas = [l for l in cab.splitlines() if l.strip()]
    print(linhas[0] if linhas else "?")
    arqs = linhas[1:]
    for l in arqs[: a.max]:
        print("  " + l)
    if len(arqs) > a.max:
        print(f"  … mais {len(arqs) - a.max}")
    _, log = git("log", "-3", "--format=%h %ad %s", "--date=short")
    print("Últimos commits:\n  " + "\n  ".join(log.strip().splitlines()))


def cmd_commit(a):
    if not a.coautor:
        erro("passe --coautor com a atribuição da sessão, ex.: --coautor \"Claude Opus 5.5 <noreply@anthropic.com>\"")
    coautor = re.sub(r"(?i)^co-authored-by:\s*", "", a.coautor.strip())
    _, st = git("status", "--porcelain")
    if not st.strip():
        print("Nada para commitar.")
        return
    if SECO:
        print(f"[seco] commitaria {len(st.splitlines())} arquivo(s) e faria push")
        return
    c, out = git("add", "-A")
    if c:
        erro(out)
    msg = texto_arg(a.mensagem).strip() + "\n\nCo-Authored-By: " + coautor + "\n"
    c, out = git("commit", "-F", "-", entrada=msg)
    if c:
        erro(out)
    _, h = git("log", "-1", "--format=%h")
    _, stat = git("show", "--stat", "--format=", "HEAD")
    print(f"Commit {h.strip()}: {(stat.strip().splitlines() or ['?'])[-1].strip()}")
    if a.sem_push:
        return
    c, out = git("push", "origin", "main")
    print("Push: " + ("ok" if c == 0 else "FALHOU\n" + out.strip()))


# ======================================================== STUDIO E MÍDIA
# Linha do inventário da skill roblox-auditar-studio: "C|Caminho|linhas" ou "C|Pasta/*/Nome|linhas|xN" (C = S/L/M, "!" desligado)
RE_INV = re.compile(r"^([SLM])(!?)\|([^|]+)\|(\d+)(?:\|x(\d+))?\s*$")
CLASSE_INV = {"S": "Script", "L": "LocalScript", "M": "ModuleScript"}
TIPOS_SCRIPT = ("script", "localscript", "modulescript")


def mapas_de_codigo(j):
    return [p for p in notas(j.dir) if p.stem.startswith("Mapa de Código") and not em_historico(p)]


def caminhos_documentados(j):
    """(regex, caminho, é_script, nota) de cada `caminho` na 1ª coluna das tabelas dos Mapas de Código.
    `*` vale um nível de pasta; caminho curto ('LobbyGui/X', 'PartyServer') casa com o fim do caminho do Studio."""
    out = []
    for p in mapas_de_codigo(j):
        for l in ler(p).split("\n"):
            if not l.startswith("| `"):
                continue
            c = partes_linha(l)
            tipo = norm(c[1]) if len(c) > 1 else ""
            for cam in re.findall(r"`([^`]+)`", c[0]):
                cam = cam.strip().strip("/")
                if not cam:
                    continue
                rx = re.compile(r"(?:^|/)" + re.escape(cam).replace(r"\*", r"[^/]+") + r"$", re.I)
                out.append((rx, cam, any(t in tipo.replace(" ", "") for t in TIPOS_SCRIPT), p))
    return out


def cmd_conferir_studio(a):
    """Compara o inventário do Studio (saída de assets/inventario.luau, skill roblox-auditar-studio) com os Mapas de Código."""
    j = jogo()
    txt = texto_arg("-") if a.arquivo == "-" else ler(Path(a.arquivo))
    studio = []
    for l in txt.replace("\r", "").split("\n"):
        m = RE_INV.match(l.strip())
        if m:
            studio.append((m.group(1), m.group(2) == "!", m.group(3).strip(), int(m.group(4)), int(m.group(5) or 1)))
    if not studio:
        erro("nenhuma linha de script no formato 'C|Caminho|linhas' (rode o inventario.luau da skill roblox-auditar-studio)")
    doc = caminhos_documentados(j)
    filtro = [norm(x) for x in (a.notas or "").split(";") if x.strip()]
    fora = [norm(x) for x in (a.sem or "").split(";") if x.strip()]

    def vale(p):
        n = norm(p.stem)
        return (not filtro or any(x in n for x in filtro)) and not any(x in n for x in fora)

    sem_doc = [s for s in studio if not any(rx.search(s[2]) for rx, _, _, _ in doc)]
    caminhos = [s[2] for s in studio]
    faltam = []
    for rx, cam, eh_script, p in doc:
        if eh_script and vale(p) and not any(rx.search(c) for c in caminhos):
            faltam.append((cam, p))
    copias = sum(s[4] for s in studio if s[4] > 1)
    print(f"Studio: {len(studio)} linha(s) de script ({copias} cópias agrupadas). "
          f"Mapas de Código: {len(mapas_de_codigo(j))} nota(s), {len(doc)} caminho(s) documentado(s).")
    print(f"SEM DOCUMENTAÇÃO (está no Studio, falta nos Mapas de Código): {len(sem_doc)}")
    for cl, off, cam, n, x in sem_doc:
        print(f"  {CLASSE_INV[cl]}{' (desligado)' if off else ''} {cam} · {n} linhas" + (f" · x{x}" if x > 1 else ""))
    rot = (" (notas: " + "; ".join(filtro) + ")" if filtro else "") + (" (sem: " + "; ".join(fora) + ")" if fora else "")
    print(f"DOCUMENTADO COMO SCRIPT, NÃO ACHADO NESTE PLACE{rot}: {len(faltam)}")
    for cam, p in faltam:
        print(f"  `{cam}` · {p.stem}")
    if not sem_doc and not faltam:
        print("Tudo confere.")
    elif sem_doc:
        print("Corrija: linha nova no 'Mapa de Código - <Área>' certo (caminho, tipo, onde roda, o que faz, nota).")


IMAGENS = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tif", ".tiff", ".webp"}
LIM_MIDIA_AVISO = 2 * KB * KB      # qualquer arquivo que não é nota
LIM_IMAGEM_INFO = 400 * KB         # imagem acima disso que não é webp: converter


def cmd_imagem(a):
    """Converte uma imagem para webp (largura máxima), grava na pasta do Vault e mostra o link para embutir."""
    try:
        from PIL import Image
    except ImportError:
        erro("precisa do Pillow: python -m pip install pillow")
    src = Path(a.arquivo.strip('"')).expanduser()
    if not src.is_absolute() and not src.exists():
        src = RAIZ / src
    if not src.is_file():
        erro(f"arquivo não encontrado: {a.arquivo}")
    pasta = resolver_pasta(a.pasta) if a.pasta else src.parent.resolve()
    if RAIZ not in pasta.parents and pasta != RAIZ:
        erro("a pasta de destino precisa estar dentro do Vault (use --pasta)")
    nome = (a.nome or src.stem)
    nome = nome[:-5] if nome.lower().endswith(".webp") else nome
    dest = pasta / (nome + ".webp")
    if dest.exists() and dest.resolve() != src.resolve():
        erro(f"já existe: {rel(dest)} (use --nome)")
    antes = src.stat().st_size
    im = Image.open(src)
    im.load()
    if im.mode not in ("RGB", "RGBA"):
        im = im.convert("RGBA" if "A" in im.getbands() or im.mode == "P" else "RGB")
    if im.width > a.largura:
        im = im.resize((a.largura, round(im.height * a.largura / im.width)), Image.LANCZOS)
    if SECO:
        print(f"[seco] criaria {rel(dest)} ({im.width}x{im.height}, q{a.qualidade}) de {src.name} ({kb(antes)})")
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    im.save(dest, "WEBP", quality=a.qualidade, method=6)
    depois = dest.stat().st_size
    print(f"{rel(dest)}: {im.width}x{im.height}, {kb(antes)} -> {kb(depois)} ({100 - depois * 100 // max(antes, 1)}% menor)")
    dentro = RAIZ in src.resolve().parents
    if a.substituir and dentro and src.resolve() != dest.resolve():
        trocas = 0
        # troca o nome do arquivo em qualquer forma de link: ![[x.png]], ![](<../x.png>), ](x%20y.png), `x.png`
        for p in notas(RAIZ, frias=True):
            t = ler(p)
            novo = t.replace(src.name, dest.name).replace(src.name.replace(" ", "%20"), dest.name.replace(" ", "%20"))
            if novo != t:
                gravar(p, novo)
                trocas += 1
        # nunca perder um original: só apaga se ele já está no Git (recuperável pelo histórico)
        rastreado = subprocess.run(["git", "-C", str(RAIZ), "ls-files", "--error-unmatch", str(src.resolve())],
                                   capture_output=True).returncode == 0
        if rastreado:
            src.unlink()
            print(f"Original removido (fica no histórico do Git); links trocados em {trocas} nota(s).")
        else:
            guarda = RAIZ / ORIGINAIS
            guarda.mkdir(exist_ok=True)
            alvo, n = guarda / src.name, 2
            while alvo.exists():
                alvo, n = guarda / f"{src.stem} ({n}){src.suffix}", n + 1
            src.replace(alvo)
            gi = RAIZ / ".gitignore"
            atual = gi.read_text(encoding="utf-8") if gi.exists() else ""
            if f"{ORIGINAIS}/" not in atual.splitlines():
                gi.write_text(atual + ("" if atual.endswith("\n") or not atual else "\n") + f"{ORIGINAIS}/\n", encoding="utf-8")
            print(f"Original nunca entrou no Git: guardado em {ORIGINAIS}/ (fora do Git, não some); links trocados em {trocas} nota(s).")
    print(f"Embutir: ![[{dest.name}]]")


# ======================================================= EDITAR NOTAS (2026-12-12)
# O que antes eu fazia à mão (Python/Edit): acrescentar seção, trocar um trecho, pôr linha no Mapa de Código.
# Todos datam a nota, avisam tamanho e respeitam --seco. Nenhum apaga texto (regra do Vault).
def _ultima_util(L, ini, fim):
    """Índice (exclusivo) logo depois da última linha com texto em L[ini:fim]."""
    k = fim
    while k > ini and not L[k - 1].strip():
        k -= 1
    return k


def _eh_rel(l):
    """Linha de links que fecha a nota: 'Relacionados:' ou 'Relacionadas:'."""
    return l.startswith("Relacionad")


def _tipo_linha(l):
    l = l.lstrip()
    return "lista" if re.match(r"^([-*+]|\d+\.)\s", l) else "tabela" if l.startswith("|") else "texto"


def cmd_anexar(a):
    """Acrescenta texto ao FIM de uma seção que já existe (mesmo título) ou cria a seção no fim da nota
    (antes da linha 'Relacionados:' final, se houver)."""
    p = achar_nota(a.nota)
    L = ler(p).rstrip("\n").split("\n")
    corpo = texto_arg(a.texto).strip("\n")
    if not corpo.strip():
        erro("texto vazio")
    novas = corpo.split("\n")
    exatas = [s for s in secoes(L) if norm(s[3]) == norm(a.titulo.lstrip("# "))]
    if len(exatas) > 1 and not a.n:
        erro("várias seções com esse título; use --n K:\n  " + "\n  ".join(f"{k + 1}) L{s[0] + 1} {s[3]}" for k, s in enumerate(exatas)))
    if exatas and not a.nova:
        i, f, n, t = exatas[(a.n or 1) - 1]
        k = _ultima_util(L, i + 1, f)
        if k > i + 1 and _eh_rel(L[k - 1]):  # a linha de links fica por último
            k = _ultima_util(L, i + 1, k - 1)
        junto = k > i + 1 and _tipo_linha(L[k - 1]) == _tipo_linha(novas[0]) != "texto"
        bloco = ([] if junto else [""]) + novas
        if k < len(L) and L[k].strip():
            bloco += [""]
        L[k:k] = bloco
        onde = f"fim da seção '{t}' (L{k + 1 + (0 if junto else 1)})"
    else:
        nivel = "#" * max(1, min(a.nivel, 6))
        k = _ultima_util(L, 0, len(L))
        bloco = ["", f"{nivel} {a.titulo.lstrip('# ').strip()}", ""] + novas
        if k and _eh_rel(L[k - 1]):
            L[k - 1:k - 1] = bloco[1:] + [""]
            onde = f"seção nova antes de 'Relacionados' (L{k + 1})"
        else:
            L[k:] = bloco
            onde = f"seção nova no fim (L{k + 2})"
    gravar(p, datar("\n".join(L) + "\n"))
    print(f"{rel(p)}: {len(novas)} linha(s) · {onde}.")
    aviso_tamanho(p)


def cmd_trocar(a):
    """Troca um trecho que aparece UMA vez (ou --todas). Não aceita texto novo vazio: o Vault não apaga."""
    p = achar_nota(a.nota)
    s = ler(p)
    velho, novo = texto_arg(a.velho), texto_arg(a.novo)
    if a.velho == "-" and a.novo == "-":
        erro("só um dos dois textos pode vir da entrada ('-')")
    if not novo.strip():
        erro("texto novo vazio: o Vault não apaga conteúdo (risque com ~~texto~~, mude o status ou mova com mover-secao)")
    n = s.count(velho)
    if n == 0:
        erro(f"o trecho não existe em {rel(p)} (espaços, acentos e crases contam; ache a linha com vault buscar)")
    if n > 1 and not a.todas:
        linhas = [str(i + 1) for i, l in enumerate(s.split("\n")) if velho in l][:10]
        erro(f"o trecho aparece {n} vezes (linhas {', '.join(linhas)}); use mais texto ou --todas")
    gravar(p, datar(s.replace(velho, novo)))
    print(f"{rel(p)}: {n} troca(s).")
    aviso_tamanho(p)


def _coluna(nome_cab, valores):
    """Valor de uma coluna do Mapa de Código pelo nome do cabeçalho."""
    c = norm(nome_cab)
    for chave, v in valores:
        if c.startswith(chave):
            return v
    return ""


def cmd_script(a):
    """Linha na tabela de scripts do 'Mapa de Código - <Área>' (é a 1ª coluna que o conferir-studio confere)."""
    j = jogo()
    cam = a.caminho.strip().strip("`").strip("/")
    if "/" not in cam and "." in cam:  # 'game.ServerScriptService.X' (como o Studio mostra) vira 'ServerScriptService/X'
        cam = cam.replace(".", "/")
    cam = re.sub(r"^game/", "", cam)
    mapas = mapas_de_codigo(j)
    alvo = [p for p in mapas if norm(p.stem) == norm("Mapa de Código - " + a.area)] \
        or [p for p in mapas if norm(a.area) in norm(p.stem) and "(" not in p.stem]
    if len(alvo) != 1:
        erro(f"área '{a.area}' não achada ou ambígua. Mapas: " + "; ".join(p.stem for p in mapas))
    alvo = alvo[0]
    existe = []
    for p in mapas:
        for i, l in enumerate(ler(p).split("\n")):
            if l.startswith("| `") and any(x.strip().strip("/") == cam for x in re.findall(r"`([^`]+)`", partes_linha(l)[0])):
                existe.append((p, i))
    if existe and not a.substituir:
        erro(f"`{cam}` já tem linha em {existe[0][0].stem} L{existe[0][1] + 1} (use --substituir para trocar a linha)")
    nota = link(achar_nota(a.nota)) if a.nota else ""
    valores = [("caminho", f"`{cam}`"), ("tipo", celula(a.tipo)), ("roda", celula(a.roda)),
               ("o que faz", celula(texto_arg(a.faz))), ("detalhe", nota), ("nota", nota)]
    if existe:
        p, i = existe[0]
        L = ler(p).split("\n")
        antigas = partes_linha(L[i])  # o que não foi passado agora (ex.: --nota) continua como estava
        L[i] = montar_linha([_coluna(h, valores) or (antigas[k] if k < len(antigas) else "")
                             for k, h in enumerate(cabecalho_de(L, i))])
        gravar(p, datar("\n".join(L)))
        print(f"Linha de `{cam}` trocada em {rel(p)} L{i + 1}.")
        return
    L = ler(alvo).split("\n")
    tb = None
    if a.tabela:
        i, f, n, t = escolher_secao(L, a.tabela, None, rel(alvo))
        tb = acha_tabela(L, lambda c: bool(c) and c[0].startswith("caminho"), i)
        if tb and tb[0] >= f:
            tb = None
    else:
        tb = acha_tabela(L, lambda c: bool(c) and c[0].startswith("caminho"))
    if not tb:
        erro(f"nenhuma tabela com a 1ª coluna 'Caminho' em {alvo.stem}" + (f", seção '{a.tabela}'" if a.tabela else ""))
    cab, fim = tb
    L.insert(fim + 1, montar_linha([_coluna(h, valores) for h in partes_linha(L[cab])]))
    gravar(alvo, datar("\n".join(L)))
    print(f"`{cam}` na tabela de {rel(alvo)} (L{fim + 2}).")
    aviso_tamanho(alvo)


def cmd_codigo(a):
    """'O que o script X faz?' sem abrir nota: a linha dele nos Mapas de Código e onde mais é citado."""
    j = jogo()
    mapas = mapas_de_codigo(j)
    for nome in a.nomes:
        alvo = nome.strip().strip("`").strip("/")
        na = norm(alvo)
        print(f"== {alvo}")
        achou = False
        for p in mapas:
            L = ler(p).split("\n")
            for i, l in enumerate(L):
                if not l.startswith("| `"):
                    continue
                c = partes_linha(l)
                cams = [x.strip().strip("/") for x in re.findall(r"`([^`]+)`", c[0])]
                if any(norm(x) == na or norm(x).endswith("/" + na) for x in cams):
                    achou = True
                    cab = [limpar(h) for h in cabecalho_de(L, i)]
                    print(f"  {p.stem} L{i + 1}: {cams[0]}")
                    for h, v in list(zip(cab, c))[1:]:
                        if v.strip():
                            print(f"    {h}: {cortar(limpar(v), a.largura)}")
        if not achou:
            print("  sem linha nos Mapas de Código (se for script, falta documentar: vault script ...)")
        rx = re.compile(r"(?<!\w)" + re.escape(alvo.split("/")[-1]) + r"(?!\w)")
        cont = []
        for p in notas(RAIZ):
            if em_historico(p) or "_Templates" in p.parts:
                continue
            k = sum(1 for l in ler(p).split("\n") if rx.search(l))
            if k:
                cont.append((k, p))
        cont.sort(key=lambda x: (-x[0], x[1].stem))
        if cont:
            print("  citado em: " + " · ".join(f"{p.stem} ({k})" for k, p in cont[:a.max])
                  + (f" · +{len(cont) - a.max} nota(s)" if len(cont) > a.max else ""))


# ================================================================= AJUDA
AJUDA = """vault · ferramenta do Vault (guia: 00 - Guias/11 - Ferramenta do Vault)
NAVEGAR (gasta pouco; use antes de abrir nota)
  inicio [-n 3]              situação do jogo: fase, próximo passo, últimas mudanças, IDs, git
  proximo [--fases]          itens abertos da fase atual / placar de todas as fases
  buscar TERMOS [--pasta P] [--tudo] [--re R] [--arquivos] [--max 25] [--por 4]
                             busca sem acento, por linha, com a seção; sem Histórico/Arquivo
  titulos NOTA               títulos com linha e tamanho (para ler só um trecho)
  secao NOTA "TÍTULO"        imprime só aquela seção
  id D-074 I-047 P-004       texto completo de decisão, ideia ou pergunta
  ultimas d|i [-n 10]        últimas decisões ou ideias · perguntas: as abertas
  notas [PASTA] [-r]         notas da pasta com tamanho, status e resumo
  arvore [PASTA] [--nivel 2] pastas com quantidade e tamanho
  jogos · usar "NOME"        lista os jogos · escolhe o jogo padrão (quando houver mais de um)
  codigo NOME [NOME...]      o que um script/remoto faz: a linha dele nos Mapas de Código e onde mais é citado
REGISTRAR (atualiza índice, faixa (decisões 10, ideias 15) e data 'atualizado' sozinho; texto '-' = ler da entrada)
  decisao "TÍTULO" "TEXTO" [--motivo Usuário] [--notas "Armas; Mapa do Projeto"]
  ideia "TÍTULO" "DESCRIÇÃO" [--status "💡 ideia"] [--rel "D-071"] [--notas "..."]
  ideia-status I-005 "📌 planejada" [--concluida DATA] [--nota "..."]
  pergunta "TEXTO" [--resolucao Aberta] · responder P-004 "✅ ... (D-080)"
  estado "TEXTO"             linha no topo do histórico do Estado Atual; >6 vão para Histórico/
  marcar "TRECHO" [--nota D-079] [--linha N] [--desmarcar] [--adiar] · item FASE "TEXTO"
  passo "TEXTO" · fase "TEXTO"   (tabela 'Onde estamos' do Mapa)
  nova-nota PASTA "TÍTULO" --tipo sistema --resumo "..." [--corpo -]  (entra no _Índice)
  datar NOTA...              põe a data de hoje em 'atualizado:'
EDITAR NOTAS (no lugar de editar à mão; datam a nota, avisam tamanho, nunca apagam)
  anexar NOTA "TÍTULO" TEXTO|- [--nova] [--nivel 2] [--n K]
                             texto no fim da seção com esse título; sem ela, seção nova no fim (antes de 'Relacionados')
  trocar NOTA "VELHO" "NOVO"|- [--todas]   troca um trecho que aparece uma vez (novo vazio é recusado)
  script CAMINHO TIPO "RODA EM" "O QUE FAZ"|- --area Construção [--nota "Sistema - X"] [--tabela "seção"] [--substituir]
                             linha na tabela de scripts do 'Mapa de Código - <Área>' (recusa caminho já documentado)
ORGANIZAR
  saude [-v]                 escala: tamanhos, pastas >15, índices, faixas, colunas, histórico
  auditar [-v]               auditoria PS resumida + saude
  mover-secao NOTA "TÍTULO" "NOTA DESTINO" [--resumo R]   divide nota grande sem perder texto
  compactar [--forcar]       índices >12 KB: blocos de 60 IDs vão para partes; perguntas ✅ para Histórico/
                             (decisao, ideia e responder já fazem isso sozinhos)
  mover NOTA DESTINO [--criar-pasta]   move/renomeia e reescreve os links do Vault inteiro
  novo-jogo "NOME" [--lugar "Nome no Studio"]             estrutura completa de um jogo novo
  handoff-ler [N]            lê o handoff ATUAL (e a parte 2); com N, o handoff nº N do Histórico
  handoff-guardar ["frase"]  (só quando o usuário pedir handoff) depois de reescrever Handoff.md e a parte 2:
                             grava uma cópia de cada no Histórico (um arquivo por handoff) e atualiza o índice
STUDIO E MÍDIA
  conferir-studio - [--notas Lobby] [--sem Lobby]   inventário do Studio (skill roblox-auditar-studio) x Mapas de Código
  imagem ARQUIVO [--pasta P] [--nome N] [--largura 1600] [--qualidade 80] [--substituir]
                             converte para webp, grava na pasta e dá o link (imagem entra no Vault só assim)
GIT (só quando o usuário pedir commit)
  status · commit "MENSAGEM" --coautor "Claude Opus 5.5 <noreply@anthropic.com>" [--sem-push]
GERAL: --jogo NOME (se houver mais de um jogo) · --seco (mostra o que mudaria, sem gravar)"""


def main():
    global SECO, JOGO_ARG
    comum = argparse.ArgumentParser(add_help=False)
    comum.add_argument("--jogo")
    comum.add_argument("--seco", action="store_true")
    ap = argparse.ArgumentParser(prog="vault", description="Ferramenta do Vault (vault ajuda)")
    ap.add_argument("--jogo", dest="jogo_g")
    ap.add_argument("--seco", dest="seco_g", action="store_true")
    sp = ap.add_subparsers(dest="cmd")

    def c(nome, f, *aliases):
        p = sp.add_parser(nome, parents=[comum], aliases=list(aliases))
        p.set_defaults(f=f)
        return p

    c("ajuda", lambda a: print(AJUDA), "help")
    p = c("inicio", cmd_inicio, "situar"); p.add_argument("-n", type=int, default=3)
    p = c("proximo", cmd_proximo); p.add_argument("--fases", action="store_true"); p.add_argument("--largura", type=int, default=260)
    p = c("buscar", cmd_buscar, "b"); p.add_argument("termos", nargs="*"); p.add_argument("--pasta")
    p.add_argument("--tudo", action="store_true"); p.add_argument("--re"); p.add_argument("--arquivos", action="store_true")
    p.add_argument("--max", type=int, default=25); p.add_argument("--por", type=int, default=4); p.add_argument("--largura", type=int, default=150)
    p = c("titulos", cmd_titulos, "t"); p.add_argument("nota")
    p = c("secao", cmd_secao, "s"); p.add_argument("nota"); p.add_argument("titulo"); p.add_argument("--n", type=int)
    p = c("id", cmd_id); p.add_argument("ids", nargs="+")
    p = c("ultimas", cmd_ultimas); p.add_argument("tipo", nargs="?", default="d"); p.add_argument("-n", type=int, default=10)
    p.add_argument("--largura", type=int, default=130)
    p = c("perguntas", cmd_perguntas); p.add_argument("--largura", type=int, default=150)
    p = c("notas", cmd_notas, "ls"); p.add_argument("pasta", nargs="?"); p.add_argument("-r", action="store_true")
    p.add_argument("--largura", type=int, default=110)
    p = c("arvore", cmd_arvore); p.add_argument("pasta", nargs="?"); p.add_argument("--nivel", type=int, default=2)
    c("jogos", cmd_jogos)
    p = c("usar", cmd_usar); p.add_argument("nome")
    p = c("decisao", cmd_decisao, "d"); p.add_argument("titulo"); p.add_argument("texto")
    p.add_argument("--motivo", default="Usuário"); p.add_argument("--notas", default=""); p.add_argument("--data")
    p = c("ideia", cmd_ideia, "i"); p.add_argument("titulo"); p.add_argument("descricao")
    p.add_argument("--status", default="💡 ideia"); p.add_argument("--origem", default="usuário"); p.add_argument("--rel")
    p.add_argument("--notas"); p.add_argument("--data")
    p = c("ideia-status", cmd_ideia_status); p.add_argument("id"); p.add_argument("status")
    p.add_argument("--concluida"); p.add_argument("--nota"); p.add_argument("--data")
    p = c("pergunta", cmd_pergunta, "p"); p.add_argument("texto"); p.add_argument("--resolucao", default="Aberta")
    p = c("responder", cmd_responder); p.add_argument("id"); p.add_argument("resolucao")
    p = c("estado", cmd_estado, "e"); p.add_argument("texto"); p.add_argument("--data"); p.add_argument("--manter", type=int, default=6)
    p = c("marcar", cmd_marcar); p.add_argument("trecho", nargs="?", default=""); p.add_argument("--nota")
    p.add_argument("--linha", type=int); p.add_argument("--data"); p.add_argument("--desmarcar", action="store_true")
    p.add_argument("--adiar", action="store_true", help="marca [-] (movido/adiado; diga para onde em --nota)")
    p.add_argument("--sem-data", action="store_true")
    p = c("item", cmd_item); p.add_argument("fase"); p.add_argument("texto")
    p = c("passo", cmd_passo); p.add_argument("texto")
    p = c("fase", cmd_fase); p.add_argument("texto")
    p = c("nova-nota", cmd_nova_nota); p.add_argument("pasta"); p.add_argument("titulo")
    p.add_argument("--tipo", required=True); p.add_argument("--resumo", required=True)
    p.add_argument("--status", default="ativo"); p.add_argument("--verificacao", default="n/a"); p.add_argument("--tags")
    p.add_argument("--corpo"); p.add_argument("--sem-indice", action="store_true")
    p = c("datar", cmd_datar); p.add_argument("notas", nargs="+"); p.add_argument("--data")
    p = c("anexar", cmd_anexar, "acrescentar"); p.add_argument("nota"); p.add_argument("titulo"); p.add_argument("texto")
    p.add_argument("--nova", action="store_true", help="sempre cria seção nova, mesmo que exista uma com o título")
    p.add_argument("--nivel", type=int, default=2); p.add_argument("--n", type=int)
    p = c("trocar", cmd_trocar, "substituir"); p.add_argument("nota"); p.add_argument("velho"); p.add_argument("novo")
    p.add_argument("--todas", action="store_true")
    p = c("script", cmd_script); p.add_argument("caminho"); p.add_argument("tipo"); p.add_argument("roda"); p.add_argument("faz")
    p.add_argument("--area", required=True); p.add_argument("--nota"); p.add_argument("--tabela"); p.add_argument("--substituir", action="store_true")
    p = c("codigo", cmd_codigo, "cod"); p.add_argument("nomes", nargs="+"); p.add_argument("--largura", type=int, default=300)
    p.add_argument("--max", type=int, default=6)
    p = c("saude", cmd_saude, "escala"); p.add_argument("-v", action="store_true")
    p = c("auditar", cmd_auditar, "auditoria"); p.add_argument("-v", action="store_true")
    p = c("mover-secao", cmd_mover_secao); p.add_argument("nota"); p.add_argument("titulo"); p.add_argument("destino")
    p.add_argument("--resumo"); p.add_argument("--n", type=int)
    p = c("novo-jogo", cmd_novo_jogo); p.add_argument("nome"); p.add_argument("--lugar")
    p = c("handoff-guardar", cmd_handoff_guardar); p.add_argument("frase", nargs="?", default="")
    p = c("handoff-arquivar", cmd_handoff_arquivar); p.add_argument("frase", nargs="?", default="")
    p = c("handoff-ler", cmd_handoff_ler); p.add_argument("numero", nargs="?", type=int)
    p = c("mover", cmd_mover); p.add_argument("nota"); p.add_argument("destino"); p.add_argument("--criar-pasta", action="store_true")
    p = c("compactar", cmd_compactar); p.add_argument("--forcar", action="store_true")
    p = c("status", cmd_status); p.add_argument("--max", type=int, default=20)
    p = c("commit", cmd_commit); p.add_argument("mensagem"); p.add_argument("--coautor"); p.add_argument("--sem-push", action="store_true")
    p = c("conferir-studio", cmd_conferir_studio, "studio"); p.add_argument("arquivo", nargs="?", default="-")
    p.add_argument("--notas", help="só os Mapas de Código com este nome (ex.: Lobby)"); p.add_argument("--sem", help="ignora estes Mapas (ex.: Lobby)")
    p = c("imagem", cmd_imagem, "img"); p.add_argument("arquivo"); p.add_argument("--pasta"); p.add_argument("--nome")
    p.add_argument("--largura", type=int, default=1600); p.add_argument("--qualidade", type=int, default=80)
    p.add_argument("--substituir", action="store_true", help="troca os links e remove o original (só imagem de dentro do Vault)")

    a = ap.parse_args()
    if not getattr(a, "f", None):
        print(AJUDA)
        return
    SECO, JOGO_ARG = (a.seco or a.seco_g), (a.jogo or a.jogo_g)
    a.f(a)


if __name__ == "__main__":
    main()
