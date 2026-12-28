"""The remaining set (b=1,kappa=0,x=10,a=2,z=0,Q=10,|R|=14): add its exact counts to local.py.
 z=0: no TTTT;  s=20: ten N-sectors at triple vertices (they are isolated);  p=18 and a=2: eight TTTN vertices."""
import sys, itertools as it
from local import *
from pysat.card import CardEnc, EncType
class Case14(Local):
    def __init__(s,z0=True,ns=10,nt=8,k=14,**kw):
        super().__init__(k,**kw); V=range(k); N=[]; W=[]
        for t in it.combinations(V,3):
            fo=[s.F[tuple(sorted(t+(y,)))] for y in V if y not in t]; w=s.word(t)
            for i in range(6):
                n=s.v(); N.append(n); s.cl.append([-n,s.Z[t]]); s.cl+=[[-n,-f] for f in fo]; s.cl.append([-n,-w[i]]); s.cl.append([n,-s.Z[t],w[i]]+fo)
        for a,b in it.combinations(V,2):
            mu=[s.Z[tuple(sorted((a,b,y)))] for y in V if y not in (a,b)]; w=s.word((a,b))
            if z0: s.cl.append(mu+[-x for x in w])
            for i in range(4):
                n=s.v(); W.append(n); s.cl+=[[-n,-m] for m in mu]; s.cl+=[[-n,-w[i]],[-n,w[i-1]],[-n,w[i-2]],[-n,w[i-3]]]; s.cl.append([n,w[i],-w[i-1],-w[i-2],-w[i-3]]+mu)
        s.N,s.W=N,W
        for l,b,least in ((N,ns,0),(W,nt,1)):
            if b is None: continue
            c=(CardEnc.atleast if least else CardEnc.atmost)(l,b,top_id=s.nv,encoding=EncType.seqcounter); s.nv=max(s.nv,c.nv); s.cl+=c.clauses
def info(m,mod):
    M=set(mod); on=lambda v:v in M; print('  H',[q for q,v in m.F.items() if on(v)]); w={}
    for t in m.Z:
        if on(m.Z[t]) and not any(on(v) for q,v in m.F.items() if set(t)<=set(q)): w[t]=''.join('NT'[on(x)] for x in m.word(t))
    print('  triple words',w); print('  N sectors',sum(map(on,m.N)),'TTTN',sum(map(on,m.W)))
if __name__=='__main__':
    for kw in (dict(),dict(nt=6),dict(z0=False)):
        m=Case14(**kw); r=solve(m); print(kw,'clauses',len(m.cl),'SAT' if r[0] else 'UNSAT','%.1fs'%r[2],flush=True)
        if r[0]: info(m,r[1])
