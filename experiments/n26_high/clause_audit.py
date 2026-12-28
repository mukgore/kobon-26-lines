"""Which source line produces which clause?   clause_audit.py [--check CLAUSES.md] [MODEL ..]     MODEL: k8 k14 A b a B   (default: all)
k8, k14 = local.py, case14.py;  A = indep.py (skeleton (a), E2);  b = windows.py/indep_b.py (skeleton (b), E2);
a, B = enc.py (E1, skeletons (a) and (b)).  Every clause of a representative formula is attributed to the line of code that adds it, so a
list of justifications (CLAUSES.md) can be checked to be complete.  The clause list is compared with the formula of certify.py."""
import sys, os, importlib.util
from collections import Counter
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(H,'..','n26_proof')]
class Rec(list):
    """list that remembers the innermost source line of the encoders for every element"""
    def __init__(s): super().__init__(); s.src=[]
    def _tag(s,k):
        f=sys._getframe(2); st=[]
        while f and len(st)<4:
            n=os.path.basename(f.f_code.co_filename)
            if n in FILES: st.append((n,f.f_lineno))
            f=f.f_back
        s.src+=[st[0] if st else ('?',0)]*k
    def append(s,c): s._tag(1); super().append(c)
    def extend(s,l): l=list(l); s._tag(len(l)); super().extend(l)
    def __iadd__(s,l): l=list(l); s._tag(len(l)); super().extend(l); return s
FILES=('local.py','case14.py','indep.py','indep_b.py','windows.py','enc.py','t26e.py')
def patch():
    import local, enc
    for mod,cls in ((local,'Local'),(enc,'Enc')):
        p=mod.__file__; t=open(p).read(); assert t.count('s.cl=[]')==1
        exec(compile(t.replace('s.cl=[]','s.cl=REC()'),p,'exec'),dict(mod.__dict__,REC=Rec),mod.__dict__)
        mod.__dict__['REC']=Rec
def build(name):
    from certify import model
    if name in ('k8','k14'): return model(name)
    if name=='A': return model('A0110')
    if name=='a': return model('a0110')
    if name=='b': return model('w5')
    if name=='B':
        import t26e; from indep_b import items
        bl,E,C=items()[300]; return t26e.build(bl[1][0],bl[2][0],[d for _,d in bl],E,C)
if __name__=='__main__':
    doc=None
    if sys.argv[1:2]==['--check']: doc=open(sys.argv[2]).read(); del sys.argv[1:3]
    plain={n:[list(c) for c in build(n).cl] for n in (sys.argv[1:] or ('k8','k14','A','b','a','B'))}
    for m in [m for m in sys.modules if m in ('local','enc','case14','indep','indep_b','windows','t26e')]: del sys.modules[m]
    patch(); used={}
    for n in plain:
        m=build(n); assert isinstance(m.cl,Rec) and len(m.cl.src)==len(m.cl) and [list(c) for c in m.cl]==plain[n]
        C=Counter(m.cl.src)
        for k in C: used.setdefault('%s:%d'%k,set()).add(n)
        print('==',n,'clauses',len(m.cl),'source lines',len(C))
        for (f,l),k in sorted(C.items()): print('%-11s %4d %8d  %s'%(f,l,k,open(next(p for p in (H+'/'+f,H+'/../n26_proof/'+f) if os.path.exists(p))).read().split('\n')[l-1].strip()[:200]))
    if doc is not None:
        import re
        T={r[0]:set(r[1].split()) for r in re.findall(r'^\| `(\S+)` \| ([\w ]+?) \|',doc,re.M)}
        assert T==used,(set(T)^set(used),{k for k in set(T)&set(used) if T[k]!=used[k]}); print('CLAUSES.md lists exactly the',len(T),'source lines that add clauses, with the right models')
