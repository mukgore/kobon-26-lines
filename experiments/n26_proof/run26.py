import json,sys,random; from t26e import *
P=json.load(open('plan26.json')); i,k=int(sys.argv[1]),int(sys.argv[2])
job=[(g,j) for g,x in enumerate(P) for j in range(len(x[3]))]
cur=None
for q in range(i*len(job)//k,(i+1)*len(job)//k):
    g,j=job[q]; b1,b2,sd,L=P[g]; E,C=L[j]
    if cur!=g: base=build(b1,b2,sd,(),()); nb=len(base.cl); cur=g
    del base.cl[nb:]
    for a,b in C: corner(base,a,b)
    r=run(base,900); print(q,b1,b2,sd,E,{True:'SAT',False:'UNSAT',None:'TIMEOUT'}[r[0]],'%.1f'%r[1],flush=True)
    if r[0]: json.dump([g,j,[v for v in r[2] if v>0]],open('sat26_%d.json'%q,'w'))
