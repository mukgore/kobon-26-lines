"""Produce an LRAT proof with CaDiCaL for every case and check it with cake_lpr (formally verified checker).  Resumable.
Each worker can need about 4 GB; KILLED means the checker was stopped by a signal (usually memory) and gave no verdict.
certify.py CADICAL CAKE_LPR WORKERS TOTAL_SECONDS     appends 'case verdict solve_s check_s proof_bytes sha256(cnf)' to certified.txt
Cases: k8 k14 (vertex of multiplicity >=4); A0000..A1111 skeleton (a), encoding indep.py; a0000..a1111 the same, encoding enc.py;
w0..w34 skeleton (b), encoding indep_b.py with the ends of D left free (windows.py).
lrat-check of drat-trim (commit 2e3b2dc) is not used here: it accepts a final empty clause without a justification."""
import sys, os, time, subprocess, tempfile, hashlib, itertools as it, multiprocessing as mp
from collections import Counter
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','n26_proof'))
OUT=os.path.join(HERE,'certified.txt')
BITS=[''.join(b) for b in it.product('01',repeat=4)]
CASES=['k8','k14']+['A'+b for b in BITS]+['a'+b for b in BITS]+['w%d'%q for q in range(35)]
def model(c):
    if c=='k8':
        from local import Local; return Local(8)
    if c=='k14':
        from case14 import Case14; return Case14()
    if c[0]=='w':
        from windows import model as wm, placements; P=placements(); assert len(P)==35; return wm(P[int(c[1:])])
    sd=[int(x) for x in c[1:]]
    if c[0]=='A':
        from indep import Indep; return Indep(26,sd,2)
    from enc import Enc; return Enc(26,[(2+6*i,sd[i]) for i in range(4)],exempt=lambda a,x,y:(x,y)==(0,1))
def rows(): return [l.split() for l in open(OUT)] if os.path.exists(OUT) else []
def one(a):
    c,cad,cake,stop=a
    if time.time()>stop: return None
    from proof import write
    with tempfile.TemporaryDirectory() as d:
        f,p=d+'/c.cnf',d+'/p.lrat'; m=model(c); write(m.cl,m.nv,f); del m
        h=hashlib.sha256(open(f,'rb').read()).hexdigest(); t=time.time()
        r=subprocess.run([cad,'-q','-t','600','--lrat','--no-binary',f,p],capture_output=True,text=True).stdout; t1=time.time()
        if 's UNSATISFIABLE' not in r: return c,'SAT' if 's SATISFIABLE' in r else 'NOANSWER',t1-t,0,0,h
        v=subprocess.run([cake,f,p],capture_output=True,text=True,env=dict(os.environ,CML_HEAP_SIZE='2500',CML_STACK_SIZE='500'))
        return c,'VERIFIED' if v.stdout.strip().split('\n')[-1]=='s VERIFIED UNSAT' else 'KILLED' if v.returncode<0 else 'NOTVERIFIED',t1-t,time.time()-t1,os.path.getsize(p),h
if __name__=='__main__':
    cad,cake,w,stop=sys.argv[1],sys.argv[2],int(sys.argv[3]),time.time()+float(sys.argv[4]); D={r[0] for r in rows() if r[1]=='VERIFIED'}
    with mp.Pool(w,maxtasksperchild=20) as P, open(OUT,'a') as o:
        for r in P.imap_unordered(one,[(c,cad,cake,stop) for c in CASES if c not in D]):
            if r: o.write('%s %s %.1f %.1f %d %s\n'%r); o.flush()
    R=rows(); D={r[0] for r in R if r[1]=='VERIFIED'}
    print('verified',len(D),'of',len(CASES),dict(Counter(r[1] for r in R)),'missing',[c for c in CASES if c not in D][:10])
