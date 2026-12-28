"""Positive control for the skeleton (b) model on known n=28 arrangements with 239 triangles that contain exactly three pairs.   ctl_known.py WORDS [count]
1. With the signs fixed the model (ends of D prescribed, and left free as in windows.py) must accept exactly when the allowed number of unused
   segments reaches the true one.
2. None of these arrangements has a ray at a triple point; for that see ctl_rays.py (no pairs) and ctl_pairs.py (with a pair).
WORDS: counterexamples/28.txt of parpalak/kobon-even-draft."""
import sys, itertools as it
from indep_b import *; from known import unused
from windows import model, free_ends
def signs(word):
    let=[(int(t.rstrip('*')),2+t.count('*')) for t in word.split()]; n=max(g+m for g,m in let); lev=list(range(n)); T={}
    for k,(g,m) in enumerate(let):
        for a,b in it.combinations(lev[g:g+m],2): T[min(a,b),max(a,b)]=k
        lev[g:g+m]=lev[g:g+m][::-1]
    return n,{(a,b,c):(T[a,b]<T[b,c])-(T[a,b]>T[b,c]) for a,b,c in it.combinations(range(n),3)}
def rot(n,S): return {tuple(sorted((x-1)%n for x in t)):(-v if t[0]==0 else v) for t,v in S.items()}
def first(n,S,e):
    """lines through the first vertex met from end e"""
    a=e%n; o=[x for x in range(n) if x!=a]; b=lambda x,y:S[tuple(sorted((a,x,y)))]*(1 if x<y else -1)*(1 if e<n else -1)
    return [x for x in o if all(b(x,y)>=0 for y in o if y!=x)]
def frame(n,S):
    N=2*n; f=[first(n,S,e) for e in range(N)]; mate={}
    for e in range(N):
        for g in ((e+1)%N,(e-1)%N):
            if f[e]==[g%n] and f[g]==[e%n]: mate[e]=g
    W=[w for w in range(N) if w not in mate and (w+5)%N not in mate and all(mate.get((w+a)%N)==(w+b)%N for a,b in((1,2),(3,4),(n,n+1),(n+2,n+3),(n+4,n+5)))]
    return mate,W
def fix(m,S): return [(m.P if v>0 else m.M if v<0 else m.Z)[t] for t,v in S.items()]
def weight(un):
    """units of maxu needed by indep_b.py: every crossing at either end of an unused segment must be matched with one at the other end"""
    return sum(max(len(A),len(B)) for _,A,B in un)
if __name__=='__main__':
    done=0; cap=int(sys.argv[2]) if len(sys.argv)>2 else 3; seen=0
    for l in open(sys.argv[1]):
        n,S=signs(l); seen+=1
        if sum(v==0 for v in S.values())!=6: continue
        for r in range(n):
            mate,W=frame(n,S)
            if len(W)==3 and all(w%n+6<=n for w in W): break
            S=rot(n,S)
        else: continue
        bl=sorted((w%n,w//n) for w in W); fe=free_ends(n,bl); free={e%n for e in fe}; E=[e for e in fe if e not in mate]; pr=[(e,mate[e]) for e in fe if e in mate and e<mate[e]]
        T,un=unused(n,S); w=weight(un); out=[]
        for mu in (w,w-1): out.append((mu,)+tuple('SAT' if solve(m,fix(m,S))[0] else 'UNSAT' for m in (IndepB(n,bl,E,pr,maxu=mu),model(bl,n,mu))))
        print('word',seen,'triangles',T,'blocks',bl,'other ends',E,'unused',w,'(allowed, ends fixed, ends free)',out,flush=True); done+=1
        if done>=cap: break
    print('words',done)
