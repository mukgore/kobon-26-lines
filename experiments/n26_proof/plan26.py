"""List case (a) instances up to rotation/reflection of the circle of 2n ends."""
import itertools as it, json
from ends import endsets
n=26; N=2*n; seen={}; tot=0
def canon(st,E):
    best=None; S=set(E)
    # a block with window start w covers ends w..w+5; reflection e -> -e maps start w to -(w+5)
    for ref in(0,1):
        ws=[(-(w+5))%N if ref else w for w in st]; es=[(-e)%N if ref else e for e in E]
        for w0 in ws:            # put some block at 0
            c=(tuple(sorted((w-w0)%N for w in ws)),tuple(sorted((e-w0)%N for e in es)))
            if best is None or c<best: best=c
    return best
for g1 in range(9):
    for g2 in range(9-g1):
        B=(0,6+g1,12+g1+g2)
        for E,C in endsets(n,B):
            if len(E)>6: continue
            for sd in it.product((0,1),repeat=2):
                tot+=1; st=[0,B[1]+n*sd[0],B[2]+n*sd[1]]; seen.setdefault(canon(st,E),(B[1],B[2],[0,*sd],E,C))
G={}
for b1,b2,sd,E,C in seen.values(): G.setdefault((b1,b2,tuple(sd)),[]).append((E,C))
json.dump([[k[0],k[1],list(k[2]),v] for k,v in sorted(G.items())],open('plan26.json','w'))
print('all',tot,'up to symmetry',len(seen),'block placements',len(G))
