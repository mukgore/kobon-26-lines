"""Write CNF, solve with CaDiCaL, check the DRAT proof with drat-trim.  proof.py TOOLDIR case...   cases: k8 k14 a0000..a1111 (skeleton a) b0..b783 (skeleton b, item of plan26.json)"""
import sys, os, subprocess, tempfile, time
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','n26_proof'))
def write(cl,nv,f):
    with open(f,'w') as o: o.write('p cnf %d %d\n'%(nv,len(cl))); o.write('\n'.join(' '.join(map(str,c))+' 0' for c in cl)+'\n')
def cnf(name):
    if name=='k8':
        from local import Local; m=Local(8); return m.cl,m.nv
    if name=='k14':
        from case14 import Case14; m=Case14(); return m.cl,m.nv
    if name[0]=='b':
        import t26e; from indep_b import items
        bl,E,C=items()[int(name[1:])]; e=t26e.build(bl[1][0],bl[2][0],[d for _,d in bl],E,C); return e.cl,e.nv
    from enc import Enc
    sd=[int(c) for c in name[1:]]; e=Enc(26,[(2+6*i,sd[i]) for i in range(4)],exempt=lambda a,x,y:(x,y)==(0,1)); return e.cl,e.nv
def run(name,tools):
    d=tempfile.mkdtemp(); f,p=d+'/c.cnf',d+'/p.drat'; cl,nv=cnf(name); write(cl,nv,f); t=time.time()
    r=subprocess.run([tools+'/cadical/build/cadical','-q',f,p],capture_output=True,text=True).stdout.split('\n')[0]; t1=time.time()
    v=subprocess.run([tools+'/drat-trim/drat-trim',f,p,'-t','3000'],capture_output=True,text=True).stdout
    print(name,'vars',nv,'clauses',len(cl),r,'%.0fs'%(t1-t),'drat-trim:','VERIFIED' if 's VERIFIED' in v else v[-300:],'%.0fs'%(time.time()-t1),'proof %.1f MB'%(os.path.getsize(p)/1e6),flush=True)
    for q in (f,p): os.remove(q)
    os.rmdir(d)
if __name__=='__main__':
    for c in sys.argv[2:]: run(c,sys.argv[1])
