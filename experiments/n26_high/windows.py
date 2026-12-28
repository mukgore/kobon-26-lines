"""Skeleton (b): three pairs + one component D with |R_D|=8.  One formula per position of the three windows; the ends of D are left completely free
(any end of the eight lines may be a ray of D or lie in a short corner), so no list of end patterns is needed.
placements(): the positions of three windows w..w+5 on the 2n=52 ends with disjoint line sets, up to rotation and reflection of the ends (35).
usage: windows.py [index ..]   prints the list, or solves the given ones with CaDiCaL (PySAT)"""
import sys, itertools as it
from indep_b import *
def placements(n=26):
    N=2*n; lines=lambda w:{(w+i)%n for i in range(6)}; seen=set(); out=[]
    for a,b in it.combinations(range(1,N),2):              # rotation puts one window at the ends 0..5
        if lines(0)&lines(a) or lines(0)&lines(b) or lines(a)&lines(b): continue
        orb=set()
        for r in range(N):
            t=[(w+r)%N for w in (0,a,b)]; orb.add(tuple(sorted(t))); orb.add(tuple(sorted((-w-5)%N for w in t)))
        if orb&seen: continue
        seen|=orb; out.append(tuple(sorted((w%n,w//n) for w in (0,a,b))))
    return out
def free_ends(n,blocks): return [e for e in range(2*n) if not any(b<=e%n<b+6 for b,_ in blocks)]
def model(blocks,n=26,maxu=2,cls=IndepB,**kw): return cls(n,blocks,free_ends(n,blocks),[],maxu=maxu,**kw)
if __name__=='__main__':
    P=placements(); print(len(P),'placements')
    for i in map(int,sys.argv[1:]):
        m=model(P[i]); r=solve(m); print(i,P[i],'vars',m.nv,'clauses',len(m.cl),'SAT' if r[0] else 'UNSAT','%.1fs'%r[2],flush=True)
    if len(sys.argv)==1:
        for i,b in enumerate(P): print(i,b)
