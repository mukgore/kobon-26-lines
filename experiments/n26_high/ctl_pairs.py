"""Control with a pair AND rays at triple points.   ctl_pairs.py WORDS [COUNT] [SEED]
Starts from known arrangements of 14 pseudolines with 54 triangles that contain a pair in the position of D7.  Random moves on triangular faces of three
free lines (flip the face, or contract it to a triple point) leave the pair alone; a result is kept if the triangular faces at the two triple points of the
pair are unchanged (so its path of double segments is intact) and every unused segment and further triple point involves two free lines, i.e. if it satisfies the conditions of the model.
With the signs fixed, windows.model must accept exactly from the true number of unused segments on.  Old = clause used before 25 December 2026.
WORDS: exhaustive/14-54/words.txt of parpalak/kobon-even-draft."""
import sys, random
from collections import Counter
from ctl_known import *; from ctl_rays import Old, group
def faces(n,S):
    b=lambda a,x,y:S[tuple(sorted((a,x,y)))]*(1 if x<y else -1)
    adj=lambda a,x,y:not any((b(a,x,z)>0 and b(a,z,y)>0) or (b(a,y,z)>0 and b(a,z,x)>0) or b(a,x,z)==0 or b(a,y,z)==0 for z in range(n) if z not in (a,x,y))
    return [t for t in S if S[t] and adj(t[0],t[1],t[2]) and adj(t[1],t[0],t[2]) and adj(t[2],t[0],t[1])]
def pairs(n,S):
    """rotation with all windows of pairs inside 0..n-1; the triple points of such windows must be the only ones with fewer than two free lines"""
    for r in range(n):
        mate,W=frame(n,S); W=[w for w in W if len(first(n,S,w))==1==len(first(n,S,(w+5)%(2*n)))]
        if W and all(w%n+6<=n for w in W) and len({(w+i)%n for w in W for i in range(6)})==6*len(W):
            bl=sorted((w%n,w//n) for w in W); free={e%n for e in free_ends(n,bl)}; T,un=unused(n,S)
            if len(free)>=3 and sum(v==0 and sum(x in free for x in t)<2 for t,v in S.items())==2*len(W) and solve(m:=model(bl,n,weight(un)),fix(m,S))[0]: return S,bl,free
        S=rot(n,S)
if __name__=='__main__':
    N=int(sys.argv[2]) if len(sys.argv)>2 else 60; r=random.Random(int(sys.argv[3]) if len(sys.argv)>3 else 1); C=Counter(); start=[]
    for l in open(sys.argv[1]):
        if not l.strip(): continue
        p=pairs(*signs(l.split(') ')[-1]))
        if p: start.append(p)
        if len(start)==12: break
    print('starting arrangements',len(start),'windows',Counter(len(p[1]) for p in start),flush=True); seen=set(); per=Counter(); rej=Counter(); t0=time.time()
    while time.time()-t0<240:
        S0,bl,free=r.choice(start); n=14; S=dict(S0); base=[t for t,v in S.items() if v==0 and sum(x in free for x in t)<2]; at=lambda S:{t for t in faces(n,S) if any(len(set(t)&set(b))==2 for b in base)}; keep=at(S)
        for _ in range(r.randrange(1,12)):
            f=[t for t in faces(n,S) if set(t)<=free]
            if not f: break
            t=r.choice(f); S[t]=0 if r.random()<.4 else -S[t]
        if at(S)!=keep: rej['pair changed']+=1; continue
        T,un=unused(n,S); w=weight(un); k=tuple(S.values()),tuple(bl)
        if k in seen: continue
        if not all(sum(q in free for q in (a,x,y))>=2 for a,A,B in un for x in A for y in B): rej['unused segment with <2 free lines']+=1; continue
        g='ray at triple point' if group(n,S) else 'all rays at simple vertices'
        if per[g]>=N: continue
        seen.add(k); per[g]+=1
        for name,cls in (('new',IndepB),('old',Old)):
            for mu in (w,w-1):
                if mu>=0: m=model(bl,n,mu,cls); C[g,name,'true number' if mu==w else 'one less','SAT' if solve(m,fix(m,S))[0] else 'UNSAT']+=1
        if min(per.values())>=N and len(per)==2: break
    print('discarded',dict(rej))
    for k in sorted(C): print(*k,C[k],sep=' | ')
    assert not any(k[1]=='new' and (k[2]=='true number')!=(k[3]=='SAT') for k in C); print('new clause: no failure')
