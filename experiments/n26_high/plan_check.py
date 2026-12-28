"""Independent recount of the end patterns of skeleton (b), from the definitions only: three windows (w..w+5 and antipodes) disjoint,
E = 2,4 or 6 ends on the 8 other lines with R(E) = exactly these 8 lines, all other ends of them in short corners of neighbours
(two lines meet in at most one corner).  Orbits under the dihedral group of the 52 ends are compared with plan26.json."""
import json, os, itertools as it
n=26; N=52
def span(E):
    S=set(E); return {l for l in range(n) if l in S or l+n in S or sum(l<e<l+n for e in E)%2}
def canon(ws,E):
    best=None
    for f in (0,1):
        a=[(-w-5)%N if f else w for w in ws]; b=[-e%N if f else e for e in E]
        for s in a:
            c=(tuple(sorted((w-s)%N for w in a)),tuple(sorted((e-s)%N for e in b)))
            if best is None or c<best: best=c
    return best
def corners(E,taken):
    rest=[e for e in range(N) if e not in taken and e not in E]; m={}
    R=set(rest)
    for e in rest:                       # maximal runs are never the whole circle, so the pairing is forced from the start of a run
        if (e-1)%N in R: continue
        run=[e]
        while (run[-1]+1)%N in R: run.append((run[-1]+1)%N)
        if len(run)%2: return False
        for a,b in zip(run[::2],run[1::2]):
            k=frozenset((a%n,b%n))
            if k in m: return False
            m[k]=1
    return True
mine=set()
for g1 in range(9):
    for g2 in range(9-g1):
        base=(0,6+g1,12+g1+g2); lines={x for b in base for x in range(b,b+6)}; free=set(range(n))-lines
        taken={x+d for x in lines for d in (0,n)}; fe=[e for e in range(N) if e not in taken]
        good=[E for r in (2,4,6) for E in it.combinations(fe,r) if corners(set(E),taken) and span(E)==free]
        for E in good:
            for d in it.product((0,1),repeat=2): mine.add(canon((0,base[1]+n*d[0],base[2]+n*d[1]),E))
P=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','n26_proof','plan26.json')))
plan=[canon((0+n*g[2][0],g[0]+n*g[2][1],g[1]+n*g[2][2]),E) for g in P for E,C in g[3]]
print('independent',len(mine),'plan',len(plan),'distinct in plan',len(set(plan)),'equal',mine==set(plan))
