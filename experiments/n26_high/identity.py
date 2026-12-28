"""Numerical check of the draft on random straight-line arrangements with concurrences (exact integer arithmetic).
For even n checks: 2w = sum Q + 2 sum_offseam m(m-2) (6.8); the covering lemma (7.1); |R| even; |R|-Q = 3-Delta (7.5)-(7.6);
Q>=2U, kappa>=0 (6.5),(6.7); Lambda>=3 and, with a high vertex and U=0, Lambda>=4 (B.2.7); identity (B.1.1).  argv: seed count"""
import sys, random
from fractions import Fraction as Fr
from itertools import combinations
from math import gcd
def arrangement(rng):
    n=rng.choice((4,6,8,10,12)); g=rng.choice((1,2,2,3,3,4)); L=set(); tries=0
    P=[(x,y) for x in range(-g,g+1) for y in range(-g,g+1)]
    while len(L)<n:
        tries+=1
        if tries>4000: return None
        p,q=rng.sample(P,2); a,b=q[1]-p[1],p[0]-q[0]; c=a*p[0]+b*p[1]
        # shear-free slopes must be distinct
        h=gcd(gcd(a,b),c); a,b,c=a//h,b//h,c//h
        if (a,b)<(0,0): a,b,c=-a,-b,-c
        if any(a*y-b*x==0 for x,y,_ in L): continue
        L.add((a,b,c))
    return sorted(L)
def check(L):
    n=len(L); pt={}; on=[{} for _ in L]
    for i,j in combinations(range(n),2):
        a,b,c=L[i]; d,e,f=L[j]; D=a*e-b*d; p=(Fr(c*e-b*f,D),Fr(a*f-c*d,D)); pt.setdefault(p,set()).update((i,j))
    dirs=[(-b,a) if (-b,a)>(0,0) else (b,-a) for a,b,_ in L]
    def key(i,p): return dirs[i][0]*p[0]+dirs[i][1]*p[1]
    seq=[sorted((p for p in pt if i in pt[p]),key=lambda p:key(i,p)) for i in range(n)]
    pos=[{p:k for k,p in enumerate(s)} for s in seq]
    # half-edges at v: (line, +-1); cyclic order by angle
    import functools
    def ang(u,v):
        hu=(u[1]<0 or (u[1]==0 and u[0]<0)); hv=(v[1]<0 or (v[1]==0 and v[0]<0))
        if hu!=hv: return -1 if hu<hv else 1
        c=u[0]*v[1]-u[1]*v[0]; return -1 if c>0 else 1 if c<0 else 0
    AK=functools.cmp_to_key(ang); vec=lambda h:(dirs[h[0]][0]*h[1],dirs[h[0]][1]*h[1])
    def other(p,h):
        k=pos[h[0]][p]+h[1]; s=seq[h[0]]; return s[k] if 0<=k<len(s) else None
    star={p:sorted([(i,s) for i in pt[p] for s in(1,-1)],key=lambda h:AK(vec(h))) for p in pt}
    adj={}
    for i in range(n):
        for p,q in zip(seq[i],seq[i][1:]): adj[p,q]=adj[q,p]=i
    word={}
    for p in pt:
        w=[]; st=star[p]
        for k,h in enumerate(st):
            q,r=other(p,h),other(p,st[(k+1)%len(st)])
            w.append(q is not None and r is not None and (q,r) in adj and adj[q,r] not in (h[0],st[(k+1)%len(st)][0]))
        word[p]=w
    a3=sum(map(sum,word.values())); assert a3%3==0; a3//=3
    typ={}
    for p in pt:
        w=word[p]
        for k,h in enumerate(star[p]): typ[p,h]=w[k-1]+w[k]          # sector k lies between half-edge k and k+1
    # seam components
    par={p:p for p in pt}
    def find(x):
        while par[x]!=x: x=par[x]
        return x
    inseam=set()
    for (p,h),t in typ.items():
        q=other(p,h)
        if q is not None: assert typ[q,(h[0],-h[1])]==t
        if t!=1:
            inseam.add(p)
            if q is not None: par[find(p)]=find(q)
    comp={}
    for p in inseam: comp.setdefault(find(p),[]).append(p)
    # circular order of ends
    E=sorted([(i,s) for i in range(n) for s in(1,-1)],key=lambda h:AK(vec(h))); num={h:k for k,h in enumerate(E)}
    assert all((num[i,1]-num[i,-1])%(2*n)==n for i in range(n))
    w=n*(n-2)-3*a3; m=lambda p:len(pt[p]); tot=0; cover=0; lhs=0; hist=[]
    for C in comp.values():
        he=[(p,h,typ[p,h],other(p,h)) for p in C for h in star[p]]
        u2=sum(1 for p,h,t,q in he if t==0 and q is not None); d2=sum(1 for p,h,t,q in he if t==2); u,d=u2//2,d2//2
        Q=2*u-2*d+2*sum(m(p)*(m(p)-2) for p in C); tot+=Q
        mult=[x for x in he if m(x[0])>=3]; s_=sum(x[2]==1 for x in mult); Z=sum(x[2]==0 for x in mult); U=sum(x[2]==0 and x[3] is not None for x in mult)
        for p,h,t,q in he: assert not(t==2 and m(p)==2 and m(q)==2)
        pp=sum(1 for p,h,t,q in he if t==2 and m(p)==2)
        PV={p:sum(1 for k in range(2*m(p)) if word[p][k] and typ[p,star[p][k]]==2 and typ[p,star[p][(k+1)%(2*m(p))]]==2) for p in C}
        PH=sum(PV[p] for p in C if m(p)>=4); kap2=s_+2*PH-2*pp; assert kap2>=0 and kap2%2==0; kap=kap2//2
        assert Q%2==0 and Q>=2*U and Q>0-1
        ends=sorted(num[h] for p,h,t,q in he if q is None)
        if not ends: assert Q>0; lhs+=Fr(3*Q,2)-U; continue
        LC=set().union(*(pt[p] for p in C)); RC=set()
        for i in range(n):
            e=min(num[i,1],num[i,-1])
            if e in ends or e+n in ends or sum(e<x<e+n for x in ends)%2: RC.add(i)
        assert RC<=LC and len(RC)%2==0
        P=sum(PV.values()); tr={}
        for p in C:
            for k in range(2*m(p)):
                h,g=star[p][k],star[p][(k+1)%(2*m(p))]
                if word[p][k]: tr.setdefault(frozenset((p,other(p,h),other(p,g))),[]).append(typ[p,h]==2 and typ[p,g]==2)
        m3=sum(1 for v in tr.values() if sum(v)==3); m2=sum(1 for v in tr.values() if sum(v)==1); assert P==m2+3*m3
        h_=u+d-len(C)+1-m3; rho=sum(m(p) for p in C)-u-d-m2-len(LC); assert h_>=0 and rho>=0
        s4=sum(1 for p in C if m(p)==2 and sum(typ[p,h]!=1 for h in star[p])==4); sUU=sum(1 for p in C if m(p)==2 and sum(word[p])==1)
        I=sum(1 for p in C if m(p)>=3 for k in range(2*m(p)) if word[p][k] and not word[p][k-1] and not word[p][(k+1)%(2*m(p))])
        Th=sum((m(p)-3)*(2*m(p)-1) for p in C if m(p)>=4)
        D=s4+3*h_+sUU+I+rho+len(LC)-len(RC)+Z+kap+Th-PH
        assert len(RC)-Q==3-D, (len(RC),Q,D)
        if len(C)==1 and m(C[0])==2 and len(ends)==2: assert Q==0; continue           # short corner
        cover+=len(RC); Lam=D+Fr(Q,2)-U; assert Lam>=3, Lam
        hi=any(m(p)>=4 for p in C)
        if hi and U==0: assert Lam>=4
        lhs+=Lam-3; hist.append((hi,U>0,int(Lam)))
        cov=RC
        hist[-1]+=(frozenset(RC),)
    off=sum(m(p)*(m(p)-2) for p in pt if p not in inseam); assert 2*w==tot+2*off
    assert set().union(*[h[3] for h in hist])==set(range(n))
    Ut=sum(1 for (p,h),t in typ.items() if t==0 and m(p)>=3 and other(p,h) is not None)
    assert 3*w-n-Ut==lhs+(cover-n)+3*off
    return [(a,b,c) for a,b,c,_ in hist],n,w
if __name__=='__main__':
    from collections import Counter
    rng=random.Random(int(sys.argv[1])); H=Counter(); N=0; Bt={}
    while N<int(sys.argv[2]):
        L=arrangement(rng)
        if L is None: continue
        r,n,w=check(L); N+=1; Bt[n]=min(w,Bt.get(n,99)); H.update(r)
    print('arrangements',N,'all identities hold; smallest w by n',dict(sorted(Bt.items())))
    for hi in(0,1):
        for U in(0,1): print('high' if hi else 'low ','U>0' if U else 'U=0','components by Lambda',{l:c for (a,b,l),c in sorted(H.items()) if a==hi and b==U and l<=8},'larger',sum(c for (a,b,l),c in H.items() if a==hi and b==U and l>8))
