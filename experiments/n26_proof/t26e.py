import sys,time; from enc import *; from ends import endsets
from pysat.solvers import Solver
from threading import Timer
n=26
def corner(e,E1,E2):  # ends E1,E2 meet in a common extreme vertex
    a,b=E1%n,E2%n; e.ext(a,b,E1>=n); e.ext(b,a,E2>=n)
def build(b1,b2,sd,E,C,mu=2):
    bl=list(zip((0,b1,b2),sd)); fr=[x for x in range(n) if not any(b<=x<b+6 for b,_ in bl)]
    e=Enc(n,bl,free=fr,maxu=mu)
    for p,q in C: corner(e,p,q)
    return e
def run(e,lim):
    t=time.time()
    with Solver(name='glucose4',bootstrap_with=e.cl) as S:
        tm=Timer(lim,lambda:S.interrupt()); tm.start(); r=S.solve_limited(expect_interrupt=True); tm.cancel()
        return r,time.time()-t,S.get_model() if r else None
if __name__=='__main__':
    b1,b2=int(sys.argv[1]),int(sys.argv[2]); sz=int(sys.argv[3]); k=int(sys.argv[4]); sd=[int(c) for c in sys.argv[5]]
    L=[x for x in endsets(n,(0,b1,b2)) if len(x[0])==sz]
    E,C=L[k%len(L)]; e=build(b1,b2,sd,E,C); r=run(e,70); print((b1,b2),sd,'ends',E,{True:'SAT',False:'UNSAT',None:'timeout'}[r[0]],'%.1fs'%r[1],len(L),flush=True)
