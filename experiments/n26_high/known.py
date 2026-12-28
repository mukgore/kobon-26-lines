"""Positive controls: exact sign data of known straight-line arrangements must satisfy the encodings.
known.py [FILE.json ..]: for each file (default: two of our own 20-line arrangements), builds enc.Enc(n,[],free=all) with the signs fixed; SAT iff the number of allowed unused segments is large enough,
and the number of triangles in the model equals the certified count."""
import sys, json, os, itertools as it
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../n26_proof',H]
def signs(lines):
    """rotate to a direction with no vertical line; order lines by slope so that line 0 is the top one at x=-inf; return n, sign(i,j,k)"""
    from functools import cmp_to_key
    L=[tuple(map(int,l)) for l in lines]          # a x + b y = c
    t=0
    while any(b+t*a==0 for a,b,c in L): t+=1      # shear x -> x + t*y keeps the arrangement: a x + (b + t a) y = c
    L=[(a,b+t*a,c) if b+t*a>0 else (-a,-b-t*a,-c) for a,b,c in L]
    # y=(c-ax)/b, slope -a/b; top at x=-inf = smallest slope first
    L.sort(key=cmp_to_key(lambda p,q:(-p[0]*q[1])-(-q[0]*p[1])))
    n=len(L)
    def sg(i,j,k):   # + if on line i the crossing with j comes before k
        a,b,c=L[i]
        def X(q): d=a*q[1]-q[0]*b; n_=c*q[1]-q[2]*b; return (n_,d) if d>0 else (-n_,-d)
        p,q=X(L[j]),X(L[k]); v=q[0]*p[1]-p[0]*q[1]; return (v>0)-(v<0)
    return n,{t:sg(*t) for t in it.combinations(range(n),3)}
def unused(n,S):
    """unused segments counted as enc.py counts them (once per pair of representing lines) and faces, by direct inspection"""
    def before(a,x,y):
        v=S[tuple(sorted((a,x,y)))]; return v if x<y else -v
    from functools import cmp_to_key
    adj=set()
    for a in range(n):
        o=sorted((x for x in range(n) if x!=a),key=cmp_to_key(lambda x,y:-before(a,x,y))); g=[]
        for x in o:
            if g and before(a,g[-1][0],x)==0: g[-1].append(x)
            else: g.append([x])
        for A,B in zip(g,g[1:]): adj.add((a,tuple(sorted(A)),tuple(sorted(B))))
    E={(a,)+tuple(sorted((x,y))) for a,A,B in adj for x in A for y in B}
    F={t for t in S if all(e in E for e in((t[0],t[1],t[2]),(t[1],t[0],t[2]),(t[2],t[0],t[1])))}
    un=[(a,A,B) for a,A,B in adj if not any(tuple(sorted((a,x,y))) in F for x in A for y in B)]
    return len(F),un
if __name__=='__main__':
    from enc import Enc,solve
    C=H+'/../n28_next/n20_117_found/'
    for f in sys.argv[1:] or ('1.json','2.json'):
        L=json.load(open(f if os.path.exists(f) else C+f))['lines']; n,S=signs(L); T,un=unused(n,S); w=sum(len(A)*len(B) for _,A,B in un)
        res=[]
        for mu in (w,w-1):
            if mu<1: continue
            e=Enc(n,[],free=range(n),maxu=mu,limit=False); ass=[(e.P if s>0 else e.M if s<0 else e.Z)[t] for t,s in S.items()]
            r=solve(e,ass); m=set(r[1] or ()); res.append((mu,'SAT' if r[0] else 'UNSAT',sum(v in m for v in e.t.values()) if r[0] else ''))
        print(os.path.basename(f),'n',n,'triangles',T,'triple points',sum(s==0 for s in S.values()),'unused segments',len(un),'weighted',w,'model:',res,flush=True)
