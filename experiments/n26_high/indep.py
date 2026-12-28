"""Second encoding of skeleton (a) (four pairs + one unused segment), written without the frame of Prop. B.4.4.
Uses only: multiplicity <=3; the short corners given by the end pattern; every bounded segment is a side of a triangular face,
except the one between lines 0 and 1;
the triple points have the sector word TTNTTN and there are at most two per pair (B.2.3).  usage: indep.py n sides  (n=26: free lines 0,1; n=18: no free lines, control)"""
import sys, itertools as it, time
from local import *
class Indep(Local):
    def __init__(s,n,sd,off,words=True,path=True):
        super().__init__(n,words=False,corners=False,ends=False,high=False); add=s.cl.append; V=range(n); N=2*n
        for f in s.F.values(): add([-f])
        E=set(); ap=set()
        for i,d in enumerate(sd):
            w=off+6*i+n*d; E|={w,w+5}
        if off: E|={0,1}
        rest=[e for e in range(N) if e not in E]; pr=[]; i=0
        while i<len(rest):
            a,b=rest[i],rest[i+1]; assert b==a+1,(a,b); pr.append((a,b)); i+=2
        s.pairs=pr
        for a,b in pr: s.ext(a%n,b%n,a>=n); s.ext(b%n,a%n,b>=n)
        for e in E:                                       # the ray of C starts at a simple vertex: some other line is strictly extreme
            a=e%n; add([s.end(a,x,e>=n) for x in V if x!=a])
        for a in V:
            for x in V:
                if x==a: continue
                for side in (L,R):                        # the segment of a leaving a^x towards side
                    c=[s.end(a,x,side==R)]
                    for sx in (L,R): c.append(s.S((a,side),(x,sx)))
                    for z in V:
                        if z in (a,x): continue
                        w=s.v(); add([-w,s.Z[tuple(sorted((a,x,z)))]]); add([-w,s.S((a,side),(z,L)),s.S((a,side),(z,R))]); c.append(w)
                    if off and x in (0,1) and a not in (0,1): c.append(s.E[a,0,1])
                    add(c)
        # every triple point has exactly two double half-edges, opposite to each other (TTNTTN up to rotation), and there are at most 2 per pair
        if words:
            from pysat.card import CardEnc,EncType
            for t in it.combinations(V,3):
                g=-s.Z[t]; w=s.word(t); s.cl+=[[g,w[i],w[(i+1)%3]] for i in range(3)]+[[g,-w[0],-w[1],-w[2]]]
                for i in range(3): s.cl+=[[g,-w[i],w[i+3]],[g,w[i],-w[i+3]]]
            c=CardEnc.atmost(list(s.Z.values()),2*len(sd),top_id=s.nv,encoding=EncType.seqcounter); s.nv=max(s.nv,c.nv); s.cl+=c.clauses
        # path of a pair (Prop. B.2.3 only): ray - S1 - T1 - S - T2 - S2 - ray along the axes = lines of the ends w and w+5 (Lemma B.3.1).
        # Which of the four inner lines are C1,C2,d1,d2 is left free (Lemma B.4.2 and Prop. B.4.4 are NOT used).
        if path:
            allowed={}
            for i,d in enumerate(sd):
                b0=off+6*i; A=(b0,b0+5); inn=range(b0+1,b0+5); out=[x for x in V if not b0<=x<b0+6]
                role={(r,q):s.v() for r in ('C1','C2','d1','d2') for q in inn}; base={x:s.v() for x in out}
                def one(l): add(l); s.cl.extend([-p,-q] for p,q in it.combinations(l,2))
                for r in ('C1','C2','d1','d2'): one([role[r,q] for q in inn])
                for q in inn: one([role[r,q] for r in ('C1','C2','d1','d2')])
                one(list(base.values()))
                for a,o,C,D in ((A[0],A[1],'C1','d1'),(A[1],A[0],'C2','d2')):
                    for q in inn:
                        add([-role[D,q],s.end(a,q,bool(d))])
                        for q2 in inn:
                            if q2!=q: add([-role[D,q],-role[C,q2],s.E[(a,)+tuple(sorted((q,q2)))]])
                        add([-role[C,q],s.E[(a,)+tuple(sorted((q,o)))]])
                        for x in out:
                            z=s.Z[tuple(sorted((a,q,x)))]; add([-role[C,q],-base[x],z]); s.cl+=[[-z,role[C,q]],[-z,base[x]]]; allowed[tuple(sorted((a,q,x)))]=1
            for t in s.Z:
                if t not in allowed: add([-s.Z[t]])
        # faces that exist must be allowed to exist: tt is free downwards, so no converse is needed
    def end(s,a,x,last):
        if not hasattr(s,'en'): s.en={}
        k=(a,x,bool(last))
        if k not in s.en:
            v=s.en[k]=s.v()
            for y in range(s.k):
                if y not in (a,x): s.cl.append([-v,s.bf(a,y,x) if last else s.bf(a,x,y)])
        return s.en[k]
if __name__=='__main__':
    n=int(sys.argv[1])
    for w in sys.argv[2:]:
        sd=[int(c) for c in w]; m=Indep(n,sd,2 if n==26 else 0); r=solve(m); print('n',n,'sides',w,'vars',m.nv,'clauses',len(m.cl),'SAT' if r[0] else 'UNSAT','%.1fs'%r[2],flush=True)
