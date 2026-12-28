"""Local SAT model of a boundary component C that contains one full 4-fold vertex H, no unused segment, no ray at a multiple vertex,
eps=0 and exactly two rays, both at TTNN simple vertices (the three parameter sets left by params.py).

Only the k=|R_C|=|L_C| lines of C are modelled.  Lines 0..k-1 = window of ends 0..k-1 on the left, top to bottom; C's rays are ends 0 and k-1.
tt[t] means: the triple t bounds a triangular face of the FULL arrangement; it implies a face of the restriction, not conversely.
Signs: for i<j<k  P=+ : on every line of the triple the smaller of the other two indices comes first; Z = common point."""
import itertools as it, sys, time
L,R=0,1
class Local:
    def __init__(s,k,words=True,corners=True,ends=True,high=True):
        s.k=k; s.nv=0; s.cl=[]; s.P={}; s.M={}; s.Z={}; s.E={}; s.tt={}; s.F={}; s.sec={}
        V=range(k); T=list(it.combinations(V,3)); add=s.cl.append
        for t in T:
            p,m,z=s.P[t],s.M[t],s.Z[t]=s.v(),s.v(),s.v()
            s.cl+=[[p,m,z],[-p,-m],[-p,-z],[-m,-z]]
        # 4 lines: no zero or one zero (either sign fits) with at most one sign change, or all zero
        def ok(w):
            z=w.count(0)
            if z==4: return True
            if z>1: return False
            for f in ((1,-1) if z else (1,)):
                u=[x or f for x in w]
                if sum(a!=b for a,b in zip(u,u[1:]))>1: return False
            return True
        bad=[w for w in it.product((1,-1,0),repeat=4) if not ok(w)]
        for q in it.combinations(V,4):
            S=[(q[0],q[1],q[2]),(q[0],q[1],q[3]),(q[0],q[2],q[3]),(q[1],q[2],q[3])]
            for w in bad: add([-(s.P if x==1 else s.M if x==-1 else s.Z)[t] for t,x in zip(S,w)])
            f=s.F[q]=s.v(); s.cl+=[[-f,s.Z[t]] for t in S]; add([f]+[-s.Z[t] for t in S])
        if high: add(list(s.F.values()))
        if high:                                                       # a single vertex of multiplicity >=4, and it is 4
            for f,g in it.combinations(s.F.values(),2): add([-f,-g])
        # E[a,x,y]: a^x and a^y are different and neighbours on a (within the k lines)
        for a in V:
            for x,y in it.combinations([c for c in V if c!=a],2):
                e=s.E[a,x,y]=s.v(); add([-e,-s.Z[tuple(sorted((a,x,y)))]])
                for z in V:
                    if z in (a,x,y): continue
                    add([-e,-s.bf(a,x,z),-s.bf(a,z,y)]); add([-e,-s.bf(a,y,z),-s.bf(a,z,x)])
        for t in T:
            v=s.tt[t]=s.v(); i,j,l=t; s.cl+=[[-v,s.E[i,j,l]],[-v,s.E[j,i,l]],[-v,s.E[l,i,j]]]
        # sec[a,sa,b,sb] (a<b): T-sector at a^b between the half-edge of a on side sa and the half-edge of b on side sb
        for a,b in it.combinations(V,2):
            for sa in (L,R):
                for sb in (L,R):
                    S=s.sec[a,sa,b,sb]=s.v(); al=[-S]
                    for y in V:
                        if y in (a,b): continue
                        w=s.v(); al.append(w); t=s.tt[tuple(sorted((a,b,y)))]
                        c1=s.bf(a,y,b) if sa==L else s.bf(a,b,y); c2=s.bf(b,y,a) if sb==L else s.bf(b,a,y)
                        s.cl+=[[-w,t],[-w,c1],[-w,c2],[w,-t,-c1,-c2],[-w,S]]
                    add(al)
        if words: s.words()
        if corners: s.corners()
        if ends: s.ends()
    def v(s): s.nv+=1; return s.nv
    def bf(s,a,x,y):
        t=tuple(sorted((a,x,y))); return s.P[t] if x<y else s.M[t]
    def S(s,h1,h2):
        (a,sa),(b,sb)=sorted((h1,h2)); return s.sec[a,sa,b,sb]
    def word(s,lines):
        h=[(x,L) for x in lines]+[(x,R) for x in lines]
        return [s.S(h[i],h[(i+1)%len(h)]) for i in range(len(h))]
    def words(s):
        V=range(s.k)
        for q,f in s.F.items(): s.cl+=[[-f,w] for w in s.word(q)]
        s.tri={}
        for t in it.combinations(V,3):
            g=[-s.Z[t]]+[s.F[tuple(sorted(t+(y,)))] for y in V if y not in t]; w=s.word(t)     # triple vertex: Z and in no 4-fold point
            for i in range(6):
                s.cl.append(g+[w[i],w[(i+1)%6]])                    # Z_C=u_C=0: no NN
                s.cl.append(g+[-w[i],w[i-1],w[(i+1)%6]])            # I=0: no isolated T
        for a,b in it.combinations(V,2):
            multi=[s.Z[tuple(sorted((a,b,y)))] for y in V if y not in (a,b)]; w=s.word((a,b))
            sp=[x for x in ((s.first(0,b) if a==0 else None),(s.first(s.k-1,a) if b==s.k-1 else None)) if x]
            for i in range(4):                                      # a simple vertex with a double half-edge is TTTN or TTTT, or one of the two ray vertices
                s.cl.append(multi+sp+[-w[i],-w[(i+1)%4],w[(i+2)%4],w[(i+3)%4]])
    def first(s,a,x):
        """variable: x is the first line met by a"""
        if not hasattr(s,'fi'): s.fi={}
        if (a,x) not in s.fi:
            v=s.fi[a,x]=s.v(); o=[s.bf(a,x,y) for y in range(s.k) if y not in (a,x)]
            s.cl+=[[-v,q] for q in o]; s.cl.append([v]+[-q for q in o])
        return s.fi[a,x]
    def ext(s,a,x,last):
        for y in range(s.k):
            if y not in (a,x): s.cl.append([s.bf(a,y,x) if last else s.bf(a,x,y)])
    def corners(s):
        """short corners (1,2),(3,4),.. on the left and (0,1),(2,3),.. on the right (argument of Lemma B.3.1)"""
        for i in range(1,s.k-1,2): s.ext(i,i+1,0); s.ext(i+1,i,0)
        for i in range(0,s.k,2): s.ext(i,i+1,1); s.ext(i+1,i,1)
    def ends(s):
        """first vertex of lines 0 and k-1: simple, TTNN, the double half-edge opposite to the ray"""
        for a in (0,s.k-1):
            o=[x for x in range(s.k) if x!=a]; s.cl.append([s.first(a,x) for x in o])
            for x in o: s.cl+=[[-s.first(a,x),s.S((a,R),(x,L))],[-s.first(a,x),s.S((a,R),(x,R))]]
def solve(m,ass=(),name='cadical195'):
    from pysat.solvers import Solver
    t=time.time()
    with Solver(name=name,bootstrap_with=m.cl) as S:
        r=S.solve(assumptions=list(ass)); return r,(S.get_model() if r else None),time.time()-t
def show(m,mod):
    M=set(mod); k=m.k; print('  H',[q for q,v in m.F.items() if v in M],'triples',[t for t in m.Z if m.Z[t] in M],'T',sum(v in M for v in m.tt.values()))
if __name__=='__main__':
    for k in map(int,sys.argv[1:] or ('8','14')):
        for kw in ({},dict(ends=False),dict(corners=False),dict(corners=False,ends=False),dict(words=False)):
            m=Local(k,**kw); r=solve(m); print('k',k,'dropped',[x for x in kw],'vars',m.nv,'clauses',len(m.cl),'SAT' if r[0] else 'UNSAT','%.1fs'%r[2],flush=True)
            if r[0]: show(m,r[1])
