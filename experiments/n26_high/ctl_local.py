"""Control for local.py: random real arrangements with exactly one 4-fold point and no higher one.
Signs and faces are fixed from geometry; the base clauses must be SAT and every sector word must equal the geometric one."""
import random, itertools as it
from local import *; from known import signs, unused; from identity import arrangement
rng=random.Random(5); done=0; tries=0; words=0
while done<25:
    tries+=1; A=arrangement(rng)
    if A is None or not 6<=len(A)<=10: continue
    n,S=signs(A); four=[q for q in it.combinations(range(n),4) if all(S[t]==0 for t in it.combinations(q,3))]
    if len(four)!=1: continue
    m=Local(n,words=False,corners=False,ends=False)
    bf=lambda a,x,y:(S[tuple(sorted((a,x,y)))]*(1 if x<y else -1))
    face={}
    for t in S:                                   # face test independent of E: no line enters the closed triangle except at a vertex
        face[t]=S[t]!=0 and all(not any((bf(a,x,z)>0 and bf(a,z,y)>0) or (bf(a,y,z)>0 and bf(a,z,x)>0) for a,x,y in((t[0],t[1],t[2]),(t[1],t[0],t[2]),(t[2],t[0],t[1]))) for z in range(n) if z not in t)
    ass=[(m.P if s>0 else m.M if s<0 else m.Z)[t] for t,s in S.items()]+[m.tt[t]*(1 if face[t] else -1) for t in S]
    r=solve(m,ass); assert r[0]; M=set(r[1])
    # geometric sectors via triangles: vertex v of face t lies between the two half-edges pointing into t
    geo=set()
    for t in S:
        if face[t]:
            for a,b in it.combinations(t,2):
                y=[c for c in t if c not in (a,b)][0]; geo.add((a,L if bf(a,y,b)>0 else R,b,L if bf(b,y,a)>0 else R))
    assert geo=={k for k,v in m.sec.items() if v in M}; words+=len(geo); done+=1
    assert sum(face.values())==unused(n,S)[0]
print('ok',done,'arrangements,',words,'T-sectors match')
