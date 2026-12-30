import re,glob,os,statistics as st
d=os.path.join(os.environ['LOCALAPPDATA'],'Roblox','logs')
L=[]
for f in sorted(glob.glob(d+'/*Studio*'),key=os.path.getmtime)[-8:]:
    for l in open(f,encoding='utf-8',errors='ignore'):
        m=re.search(r'PROVA\|(.*)',l)
        if m: L.append(m.group(1).strip())
for f in glob.glob(os.path.dirname(os.path.abspath(__file__))+'/prova/*.txt'):
    L+= [l.strip() for l in open(f,encoding='utf-8') if l.strip()]
T,C={},{}
vistos=set()
for l in L:
    if l in vistos: continue
    vistos.add(l); p=l.split()
    if p[1]=='cpu': C.setdefault((p[2]),{}).setdefault(p[0][0],{})[p[0]]=float(p[4])
    else:
        dois=p[0].endswith('dois'); T.setdefault((('dois ' if dois else '')+'q'+p[1],p[2]),{}).setdefault(p[0][0],{})[p[0]]=[float(x) for x in p[3:]]
def med(v): return st.median(v)
def mea(v): return sum(v)/len(v)
def par(a,b):
    e=((st.variance(a)/len(a) if len(a)>1 else 0)+(st.variance(b)/len(b) if len(b)>1 else 0))**.5
    return med(a),med(b),med(b)-med(a),e
ordem=['q1','dois q1','q10','q21']
for q in ordem:
    linhas=[(k,v) for k,v in T.items() if k[0]==q and 'A' in v and 'B' in v]
    if not linhas: continue
    print(f"== {q}   (antes -> agora, mediana dos Plays)")
    tot={'A':{}, 'B':{}}
    for (qq,vista),v in linhas:
        s=f"  {vista:8s}"
        for i,nome in [(0,'fps'),(1,'gpu'),(2,'cpu'),(3,'p95')]:
            a=[x[i] for x in v['A'].values()]; b=[x[i] for x in v['B'].values()]
            m=par(a,b); s+=f" | {nome} {m[0]:5.1f} -> {m[1]:5.1f} ({m[2]:+.1f}±{m[3]:.1f})"
        a=list(v['A'].values())[0]; b=list(v['B'].values())[0]
        s+=f" | des {int(a[4])}->{int(b[4])} tri {int(a[5])//1000}->{int(b[5])//1000}k"
        print(s)
        for g in 'AB':
            for pl,x in v[g].items(): tot[g].setdefault(pl,[]).append(x)
    s="  MÉDIA   "
    for i,nome in [(0,'fps'),(1,'gpu'),(2,'cpu'),(3,'p95')]:
        a=[mea([x[i] for x in t]) for t in tot['A'].values()]; b=[mea([x[i] for x in t]) for t in tot['B'].values()]
        m=par(a,b); s+=f" | {nome} {m[0]:5.1f} -> {m[1]:5.1f} ({m[2]:+.1f}±{m[3]:.1f})"
    print(s, '| Plays', len(tot['A']), 'x', len(tot['B']))
print("== processador, linha principal do jogo na q1 (ms corrigidos)")
for v,g in C.items():
    if 'A' in g and 'B' in g:
        m=par(list(g['A'].values()),list(g['B'].values())); print(f"  {v:8s} {m[0]:.2f} -> {m[1]:.2f} ({m[2]:+.2f}±{m[3]:.2f})")
