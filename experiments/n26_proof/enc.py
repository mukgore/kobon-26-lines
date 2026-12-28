"""SAT model of pseudoline arrangements (multiplicity <=3) that contain given 'pair' blocks.
Lines 0..n-1 = left ends top to bottom. x before y on a  <=> sign(sorted(a,x,y)) = + if x<y else -."""
import itertools as it, sys, time
ROLE=['A1','d2','C1','C2','d1','A2']
ORD=dict(A1='d1 C1 A2 C2 d2',A2='d2 C2 A1 C1 d1',C1='d2 d1 A1 A2 C2',C2='d1 d2 A2 A1 C1',d1='C2 d2 C1 A1 A2',d2='C1 d1 C2 A2 A1')
class Enc:
    def __init__(s,n,blocks,exempt=None,maxu=0,free=(),maxt=None,limit=True):
        """blocks: list of (base line, side); exempt(a,x,y)->bool: segment allowed to be unused; maxu: total cap on free unused segments"""
        s.n=n; s.nv=0; s.cl=[]; s.P={}; s.M={}; s.Z={}; s.blocks=blocks
        T=list(it.combinations(range(n),3)); pot=set(); s.B=[]
        s.fr=[]
        for b,sd in blocks:
            f={r:b+i for i,r in enumerate(ROLE)}; s.fr.append(f)
            for x in range(n):
                if not b<=x<b+6: pot|={tuple(sorted((f['A1'],f['C1'],x))),tuple(sorted((f['A2'],f['C2'],x)))}
        base=set(pot); pot|={t for t in T if sum(x in free for x in t)>=2}
        for t in T:
            s.P[t]=s.v()
            if t in pot: s.M[t]=s.v(); s.Z[t]=s.v(); s.cl+=[[s.P[t],s.M[t],s.Z[t]],[-s.P[t],-s.M[t]],[-s.P[t],-s.Z[t]],[-s.M[t],-s.Z[t]]]
            else: s.M[t]=-s.P[t]
        # 4-tuples: sequence ijk ijl ikl jkl; at most one zero, every filling of the zero monotone
        for q in it.combinations(range(n),4):
            S=[(q[0],q[1],q[2]),(q[0],q[1],q[3]),(q[0],q[2],q[3]),(q[1],q[2],q[3])]
            for a,b,c in it.combinations(S,3):     # forbid + - + and - + -, where a zero may stand for either sign
                s.cl.append([s.M[a],s.P[b],s.M[c]]); s.cl.append([s.P[a],s.M[b],s.P[c]])
            z=[s.Z[t] for t in S if t in s.Z]
            for a,b in it.combinations(z,2): s.cl.append([-a,-b])
        # E[a,x,y] (x<y): different vertices of a with nothing strictly between
        s.E={}
        bt={}
        for a in range(n):
            o=[x for x in range(n) if x!=a]
            for x,y in it.combinations(o,2):
                e=s.E[a,x,y]=s.v(); aux=[]; t=tuple(sorted((a,x,y)))
                if t in s.Z: s.cl.append([-e,-s.Z[t]]); aux.append(s.Z[t])
                for z in o:
                    if z in(x,y): continue
                    for u,w in((x,y),(y,x)):
                        l1,l2=s.bf(a,u,z),s.bf(a,z,w)
                        s.cl.append([-e,-l1,-l2]); b=s.v(); aux.append(b); s.cl+=[[-b,l1],[-b,l2]]
                s.cl.append([e]+aux)
        s.t={}
        for t in T:
            v=s.t[t]=s.v(); i,j,k=t; e=[s.E[i,j,k],s.E[j,i,k],s.E[k,i,j]]
            s.cl+=[[-v,q] for q in e]+[[v]+[-q for q in e]]
        s.G={}
        if free and limit:
            for x in range(n):
                if x not in free: s.G[x]=s.v()
            for a,b in it.combinations(s.G.values(),2): s.cl.append([-a,-b])
            for t in pot-base:
                x=[q for q in t if q not in free]
                if x: s.cl.append([-s.Z[t],s.G[x[0]]])
                for a in t:                         # a double segment at this triple point ends on a line of the component
                    x1,x2=[q for q in t if q!=a]
                    for y in s.G:
                        if y not in t: s.cl.append([-s.Z[t],-s.t[tuple(sorted((a,x1,y)))],-s.t[tuple(sorted((a,x2,y)))],s.G[y]])
        # every segment used
        part={}
        for t in pot:
            if t not in base:
                for a,x,z in it.permutations(t): part.setdefault((a,x),[]).append((z,t))
                continue
            for f in s.fr:
                for A,C in((f['A1'],f['C1']),(f['A2'],f['C2'])):
                    if A in t and C in t:
                        x=[q for q in t if q not in(A,C)][0]
                        part.setdefault((A,x),[]).append((C,t)); part.setdefault((x,A),[]).append((C,t))
                        part.setdefault((C,x),[]).append((A,t)); part.setdefault((x,C),[]).append((A,t))
        s.un=[]
        for (a,x,y),e in s.E.items():
            if exempt and exempt(a,x,y): continue
            c=[-e,s.t[tuple(sorted((a,x,y)))]]
            for X,tx in part.get((a,x),[])+[(x,None)]:
                for Y,ty in part.get((a,y),[])+[(y,None)]:
                    if (tx is None and ty is None) or X==Y: continue
                    v=s.v(); s.cl.append([-v,s.t[tuple(sorted((a,X,Y)))]]); c.append(v)
                    if tx: s.cl.append([-v,s.Z[tx]])
                    if ty: s.cl.append([-v,s.Z[ty]])
            out=[q for q in(a,x,y) if free and limit and q not in free]
            if maxu and len(out)<2:
                u=s.v(); s.un.append(u); c.append(u)
                if out: s.cl.append([-u,s.G[out[0]]])
            s.cl.append(c)
        if maxu: s.amk(s.un,maxu)
        s.ft=[s.Z[t] for t in sorted(pot-base)]
        if maxt is not None: s.amk(s.ft,maxt)
        for (b,sd),f in zip(blocks,s.fr):
            for r,w in ORD.items():
                w=[f[q] for q in w.split()]; w=w[::-1] if sd else w
                for x,y in zip(w,w[1:]): s.cl.append([s.bf(f[r],x,y)])
                s.ext(f[r],w[0],0); s.ext(f[r],w[-1],1)
            sel=[]
            for x in range(n):
                if b<=x<b+6: continue
                z1,z2=s.Z[tuple(sorted((f['A1'],f['C1'],x)))],s.Z[tuple(sorted((f['A2'],f['C2'],x)))]
                s.cl+=[[-z1,z2],[z1,-z2]]; sel.append(z1)
            s.cl.append(sel); s.cl+=[[-a,-b] for a,b in it.combinations(sel,2)]; s.B.append(sel)
            Ft=lambda *r: s.t[tuple(sorted(f[q] for q in r))]
            s.cl+=[[Ft('d1','A1','C1')],[Ft('d2','A2','C2')],[Ft('C1','d1','d2')],[Ft('C2','d1','d2')],[Ft('A1','A2','C1')],[Ft('A1','A2','C2')]]
            for x in range(n):   # triangles S T1 T2, S1 T1 Y1', S2 T2 Y2'
                if b<=x<b+6: continue
                z=s.Z[tuple(sorted((f['A1'],f['C1'],x)))]
                for p,q in(('A1','A2'),('A1','d1'),('A2','d2')): s.cl.append([-z,s.t[tuple(sorted((f[p],f[q],x)))]])
    def v(s): s.nv+=1; return s.nv
    def bf(s,a,x,y): t=tuple(sorted((a,x,y))); return s.P[t] if x<y else s.M[t]
    def ext(s,a,x,last):  # x is first/last on a (simple extreme vertex)
        for y in range(s.n):
            if y not in(a,x): s.cl.append([s.bf(a,y,x) if last else s.bf(a,x,y)])
    def amk(s,l,k):
        prev=None
        for x in l:
            r=[s.v() for _ in range(k)]; s.cl.append([-x,r[0]])
            if prev:
                for i in range(k): s.cl.append([-prev[i],r[i]])
                for i in range(1,k): s.cl.append([-x,-prev[i-1],r[i]])
                s.cl.append([-x,-prev[-1]])
            prev=r
def solve(e,ass=[],name='cadical195'):
    from pysat.solvers import Solver
    t=time.time()
    with Solver(name=name,bootstrap_with=e.cl) as S:
        r=S.solve(assumptions=ass); m=S.get_model() if r else None
    return r,m,time.time()-t
