"""Second encoding of skeleton (b): three pairs + the component D with Q=6, |R|=8.  The frame of Prop. B.4.4 is not used.  windows.py builds the 35 formulas of the proof.
Rays of D may start at simple or at triple vertices (method tip).  usage: indep_b.py LIMIT_SECONDS item..   solves single end patterns of ../n26_proof/plan26.json.
Controls that the clauses are not contradictory by themselves: ctl_free.py."""
import sys, os, json, itertools as it, time
from local import *
from pysat.card import CardEnc,EncType
PLAN=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','n26_proof','plan26.json')
class IndepB(Local):
    def __init__(s,n,blocks,E,C,maxu=2,used=True,near=2,near3=2):
        """blocks: (first line b, side); E,C: ends and short corners of the free lines.  For controls only: used=False drops the clause on used
        segments; near, near3: an unused segment, a further triple point must involve at least that many free lines"""
        super().__init__(n,words=False,corners=False,ends=False,high=False); add=s.cl.append; V=range(n)
        for f in s.F.values(): add([-f])
        inb={x for b,_ in blocks for x in range(b,b+6)}; free=[x for x in V if x not in inb]; pr=list(map(tuple,C)); rays=list(E); allowed=set()
        for b,d in blocks:
            w=b+n*d; o=b+n*(1-d); rays+=[w,w+5]; pr+=[(w+1,w+2),(w+3,w+4),(o,o+1),(o+2,o+3),(o+4,o+5)]
        for a,b in pr: s.ext(a%n,b%n,a>=n); s.ext(b%n,a%n,b>=n)
        assert len({e for p in pr for e in p}|set(rays))==2*n
        for i,(b0,d) in enumerate(blocks):
            A=(b0,b0+5); inn=range(b0+1,b0+5); out=[x for x in V if not b0<=x<b0+6]
            role={(r,q):s.v() for r in ('C1','C2','d1','d2') for q in inn}; base={x:s.v() for x in out}
            def one(l): add(l); s.cl.extend([-p,-q] for p,q in it.combinations(l,2))
            for r in ('C1','C2','d1','d2'): one([role[r,q] for q in inn])
            for q in inn: one([role[r,q] for r in ('C1','C2','d1','d2')])
            one(list(base.values()))
            for a,o,Cc,D in ((A[0],A[1],'C1','d1'),(A[1],A[0],'C2','d2')):
                for q in inn:
                    add([-role[D,q],s.end(a,q,bool(d))]); add([-role[Cc,q],s.E[(a,)+tuple(sorted((q,o)))]])
                    for q2 in inn:
                        if q2!=q: add([-role[D,q],-role[Cc,q2],s.E[(a,)+tuple(sorted((q,q2)))]])
                    for x in out:
                        t=tuple(sorted((a,q,x))); z=s.Z[t]; allowed.add(t); s.cl+=[[-role[Cc,q],-base[x],z],[-z,role[Cc,q]],[-z,base[x]]]
        for t in s.Z:
            w=s.word(t)
            if t in allowed:                              # TTNTTN
                g=-s.Z[t]; s.cl+=[[g,w[i],w[(i+1)%3]] for i in range(3)]+[[g,-w[0],-w[1],-w[2]]]
                for i in range(3): s.cl+=[[g,-w[i],w[i+3]],[g,w[i],-w[i+3]]]
            elif sum(x in free for x in t)<near3: add([-s.Z[t]])       # |L_C - R_C| <= 1
        U={}
        if maxu:
            for (a,x,y),e in s.E.items():
                if sum(q in free for q in (a,x,y))>=near: U[a,x,y]=s.v(); add([-U[a,x,y],e])
            c=CardEnc.atmost(list(U.values()),maxu,top_id=s.nv,encoding=EncType.seqcounter); s.nv=max(s.nv,c.nv); s.cl+=c.clauses
        if used:
            for a in V:
                for x in V:
                    if x==a: continue
                    for side in (L,R):
                        c=[s.tip(a,x,side==R),s.S((a,side),(x,L)),s.S((a,side),(x,R))]
                        for y in V:
                            if y in (a,x): continue
                            z=s.v(); add([-z,s.Z[tuple(sorted((a,x,y)))]]); add([-z,s.S((a,side),(y,L)),s.S((a,side),(y,R))]); c.append(z)
                            k=(a,)+tuple(sorted((x,y)))
                            if k in U: z=s.v(); add([-z,U[k]]); add([-z,s.bf(a,y,x) if side==L else s.bf(a,x,y)]); c.append(z)
                        add(c)
    def tip(s,a,x,last):
        """a^x is the extreme vertex of a, possibly a triple point: no crossing of a lies strictly beyond it (ray of D at a multiple vertex, Z=1)"""
        if not hasattr(s,'tp'): s.tp={}
        k=(a,x,bool(last))
        if k not in s.tp:
            v=s.tp[k]=s.v()
            for y in range(s.k):
                if y not in (a,x): s.cl.append([-v,-(s.bf(a,x,y) if last else s.bf(a,y,x))])
        return s.tp[k]
    def end(s,a,x,last):
        """a^x is the extreme vertex of a and is simple"""
        if not hasattr(s,'en'): s.en={}
        k=(a,x,bool(last))
        if k not in s.en:
            v=s.en[k]=s.v()
            for y in range(s.k):
                if y not in (a,x): s.cl.append([-v,s.bf(a,y,x) if last else s.bf(a,x,y)])
        return s.en[k]
def items():
    return [(((0,g[2][0]),(g[0],g[2][1]),(g[1],g[2][2])),E,C) for g in json.load(open(PLAN)) for E,C in g[3]]
def limited(m,lim):
    from pysat.solvers import Solver
    from threading import Timer
    t=time.time()
    with Solver(name='glucose4',bootstrap_with=m.cl) as S:
        T=Timer(lim,lambda:S.interrupt()); T.start(); r=S.solve_limited(expect_interrupt=True); T.cancel(); return r,time.time()-t
if __name__=='__main__':
    J=items(); lim=float(sys.argv[1])
    for q in map(int,sys.argv[2:]):
        m=IndepB(26,*J[q]); r=limited(m,lim); print('item',q,J[q][0],J[q][1],'vars',m.nv,'clauses',len(m.cl),{True:'SAT',False:'UNSAT',None:'timeout'}[r[0]],'%.1fs'%r[1],flush=True)
