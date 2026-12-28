"""All possible end sets of the remaining component: other ends of the free lines are paired in short corners (neighbours on the circle), span = all free lines."""
import itertools as it
def endsets(n,bases):
    inb=lambda e:any(b<=e%n<b+6 for b in bases)
    free=[e for e in range(2*n) if not inb(e)]; fs=set(free); out=set()
    def rec(i,E,C):
        if i==len(free): out.add((tuple(E),tuple(sorted(C)))); return
        e=free[i]
        if any(e in c for c in C): return rec(i+1,E,C)
        rec(i+1,E+[e],C)
        f=(e+1)%(2*n)
        if f in fs and f not in E and not any(f in c for c in C) and not any({x%n for x in c}=={e%n,f%n} for c in C): rec(i+1,E,C+[(e,f)])
        if e==0 and 2*n-1 in fs and not any({x%n for x in c}=={0,n-1} for c in C): rec(i+1,E,C+[(2*n-1,0)])
    rec(0,[],[])
    R=[]
    for E,C in out:
        if len(E)<2 or len(E)%2: continue
        if any((b-a)%2==0 for a,b in zip(E,E[1:])): continue      # consecutive ends have opposite parity
        S=set(E); ok=True
        for l in {e%n for e in free}:
            if l in S or l+n in S: continue
            if sum(l<e<l+n for e in E)%2==0: ok=False; break
        if ok:   # no block line may be spanned
            for b in bases:
                for l in range(b,b+6):
                    if sum(l<e<l+n for e in E)%2: ok=False
        if ok: R.append((E,C))
    return sorted(R)
if __name__=='__main__':
    from collections import Counter
    n=26; tot=0
    for g1 in range(9):
        for g2 in range(9-g1):
            r=endsets(n,(0,6+g1,12+g1+g2)); tot+=len(r)
            if r: print((g1,g2,8-g1-g2),len(r),Counter(len(E) for E,_ in r))
    print(tot)
