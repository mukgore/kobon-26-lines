"""Control: the clauses of skeleton (b) are not contradictory by themselves (n=26, three pairs, no signs fixed).   ctl_free.py
Relaxing a condition must give solutions, and every solution is checked again with code that does not use the encoder.
Before 27 December 2026 the control was: first end pattern (placement 0), maxu=40, expected SAT.  It is UNSAT, and the expectation was wrong.  maxu raises
only the NUMBER of unused segments.  Their POSITION stays restricted: each must involve two of the eight lines of D, and so must every further triple point.
In placement 0 no arrangement satisfies this, however many unused segments are allowed.  Relaxing either position rule gives solutions there, and in other placements
raising the number alone is enough (placement 16: seven).  Without any bound on the number, 6 of the 35 placements have solutions: 2, 4, 6, 16, 18, 33."""
from windows import *; from known import unused
def check(n,bl,S,near,near3,maxu):
    """independent check of a decoded solution: sign conditions, pairs, positions and number of unused segments"""
    fr={e%n for e in free_ends(n,bl)}; T,un=unused(n,S)
    for q in it.combinations(range(n),4):
        w=[S[t] for t in it.combinations(q,3)]; assert w.count(0)<=1
        for f in (1,-1): u=[x or f for x in w]; assert sum(a!=b for a,b in zip(u,u[1:]))<=1
    if maxu is not None: assert all(sum(x in fr for x in (a,p,q))>=near for a,A,B in un for p in A for q in B) and sum(max(len(A),len(B)) for _,A,B in un)<=maxu
    tr=[t for t in S if S[t]==0]; pairs=[t for t in tr if any(sum(b<=x<b+6 for x in t)==2 for b,_ in bl)]
    assert all(sum(x in fr for x in t)>=near3 for t in tr if t not in pairs) or near3<2
    return 'triangles %d, unused segments %d, triple points %d'%(T,len(un),len(tr))
if __name__=='__main__':
    P=placements()
    for what,i,want,kw in (('proof formula',0,False,{}),('number of unused segments not bounded',0,False,dict(maxu=5000)),('unused segments may involve one line of D',0,True,dict(maxu=5000,near=1)),
        ('further triple points may involve one line of D',0,True,dict(maxu=5000,near3=1)),('clause on used segments dropped',0,True,dict(used=False)),
        ('proof formula',16,False,{}),('seven unused segments',16,True,dict(maxu=7))):
        m=model(P[i],**kw); r=solve(m); assert r[0]==want,(what,i,r[0]); s=''
        if r[0]:
            M=set(r[1]); S={t:1 if m.P[t] in M else -1 if m.M[t] in M else 0 for t in m.Z}
            s=check(26,P[i],S,kw.get('near',2),kw.get('near3',2),None if kw.get('used') is False else kw['maxu'])
        print('placement',i,'|',what,'|','SAT' if r[0] else 'UNSAT','|',s,'| %.0fs'%r[2],flush=True)
    n=0
    for sd in it.product((0,1),repeat=4):    # skeleton (a) with the weaker conditions of skeleton (b): lines 0,1 free, their four ends not prescribed
        n+=not solve(model(tuple((2+6*i,d) for i,d in enumerate(sd))))[0]
    print('skeleton (a) in the model of skeleton (b): UNSAT',n,'of 16'); assert n==16
