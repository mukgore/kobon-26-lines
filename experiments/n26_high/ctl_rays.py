"""Control for the clause 'every bounded segment is used' of indep_b.py on random line arrangements with triple points (multiplicity <=3).
All lines are free and all 2n ends are declared rays of D, so nothing but the general clauses is tested.  With the signs fixed the model must be
satisfiable exactly from the true number of unused segments on.  Arrangements are grouped by whether some ray starts at a triple point, and by simple
end vertices of words TNNN and NNNN.  The class Old restores the clause used before 25 December 2026, which wrongly required every ray to start at a
simple vertex; it must fail exactly in the first group.   ctl_rays.py [COUNT] [SEED]"""
import sys, random, itertools as it
from collections import Counter
from indep_b import *; from known import signs, unused
class Old(IndepB):
    def tip(s,a,x,last): return s.end(a,x,last)
def sample(r):
    while True:
        n=r.choice((4,5,6,7,8)); A=[]
        while len(A)<n:                                   # lines a x + b y = c, most of them through one of a few common points
            a,b=r.randint(-9,9),r.randint(1,9); px,py=r.choice(((0,0),(3,1),(-2,4))); A.append((a,b,a*px+b*py if r.random()<.6 else r.randint(-30,30)))
        if any(p[0]*q[1]==p[1]*q[0] for p,q in it.combinations(A,2)): continue
        n,S=signs(A)
        if any(sum(S[t]==0 for t in it.combinations(q,3))>1 for q in it.combinations(range(n),4)) or 0 not in S.values(): continue
        return n,S
def group(n,S):
    """does a ray start at a triple point?"""
    b=lambda a,x,y:S[tuple(sorted((a,x,y)))]*(1 if x<y else -1)
    return any(sum(all(b(a,x,y)*s>=0 for y in range(n) if y not in (a,x)) for x in range(n) if x!=a)==2 for a in range(n) for s in (1,-1))
if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 400; r=random.Random(int(sys.argv[2]) if len(sys.argv)>2 else 1); C=Counter()
    for _ in range(N):
        n,S=sample(r); g='ray at triple point' if group(n,S) else 'all rays at simple vertices'
        T,un=unused(n,S); w=sum(max(len(A),len(B)) for _,A,B in un)   # units of maxu: 2 if an end is triple
        for name,cls in (('new',IndepB),('old',Old)):
            for mu in (w,w-1):
                if mu<0: continue
                m=cls(n,[],range(2*n),[],maxu=mu); ass=[(m.P if v>0 else m.M if v<0 else m.Z)[t] for t,v in S.items()]
                C[g,name,'true number' if mu==w else 'one less','SAT' if solve(m,ass)[0] else 'UNSAT']+=1
    for k in sorted(C): print(*k,C[k],sep=' | ')
    assert not any(k[1]=='new' and (k[2]=='true number')!=(k[3]=='SAT') for k in C); print('new clause: no failure')
