"""Exhaustive list of parameter sets for a boundary component C with a vertex of multiplicity >= 4 and 3Q/2-|R| = 1,
i.e. (Lambda,U) = (4,0) or (3,1).  Notation of the draft, part A sections 6-10 and part B section 2.6:
 x=s/2, z=s4, k=kappa, Psi = P1+u+3Z/2-U with P1=3h+s_UU+I+rho+eps, b = full 4-fold vertices, a = TTNN simple vertices,
 zh = TTTT simple vertices with a high neighbour, eta = high sectors with two simple double ends.
argv: Lambda U target (default runs the two needed cases and, as a control, (3,0), which Theorem B.2.7 excludes)."""
import itertools as it, sys
def high():
    """multisets of not-full high vertices: only 4-fold ones with P=5 (word TTTTTTTN) can fit, see (10.5); each costs 7/2 before the fan bound"""
    yield 0; yield 1
def cases(L,U):
    out=[]
    for e in high():                      # e = number of 4-fold vertices with word T^7 N
        for b in range(0,12):
            if b+e==0: continue
            S=2*(L+b)-7*e                 # = 2z+x+3k+2Psi, twice (10.4)
            if S<0: continue
            for z in range(S//2+1):
             for k in range((S-2*z)//3+1):
              for x in range(e,S-2*z-3*k+1):          # a vertex T^7 N has two single half-edges, so x>=1
                R=S-2*z-3*k-x                          # 2Psi = 2P1+2u+3Z-2U
                for u in range((R+2*U)//2+1):
                 for Z in range(U,(R+2*U-2*u)//3+1):
                  r=R+2*U-2*u-3*Z
                  if r%2 or 2*u<U: continue
                  P1=r//2
                  Q=2*u+Z+x+k+3*e                      # (6.6): A-P_H = 0 per full vertex, 8-5 per T^7 N
                  RC=2*(3*Q//2-U+3-L)//2
                  if Q%2 or RC%2 or RC<2: continue     # |R| is even and positive
                  p=x+8*b+5*e-k
                  # fan payment (B.2.11), eta <= (M/2 at full vertices) + (at most 4 at a T^7 N vertex)
                  for zh in range(z+1):
                   for eta in range(0,k+4*e+1):
                    if e==0 and zh+2*eta>2*k: continue           # (B.2.12)
                    for a in range(0,2*x+2*eta+4*zh-p+1):
                      out.append(dict(b=b,e=e,z=z,kappa=k,x=x,u=u,Z=Z,P1=P1,Q=Q,R=RC,zh=zh,eta=eta,a=a,p=p,s=2*x))
    return out
def geometric(c):
    """remaining elementary filters"""
    # rays: at multiple vertices (Z), at TTNN (a), at UU-turns and NNNN (paid by P1, z, and need bounded unused segments)
    if c['Z']==0 and c['a']==0 and (c['u']==0 or (c['P1']==0 and c['z']==c['zh'])): return 'no ray'
    # NNNN vertices are not counted in zh and need two bounded unused segments: covered by u>0 above
    if c['P1']==0 or c['R']+c['P1']<6:
        if c['R']+c['P1']<6: return 'too few lines'      # |L|=|R|+eps; H and its neighbours use at least 4+2 lines
    if c['Z']>0 and c['s']==0 and c['Z']<6: return 'word'  # a multiple vertex with some N and some T has a single half-edge
    if c['a']+c['Z']+2*c['P1']+4*(c['z']-c['zh'])-2*c['u']<2: return 'fewer than 2 rays'
    return None
if __name__=='__main__':
    for L,U in ((3,0),(4,0),(3,1)):
        A=cases(L,U); print('Lambda',L,'U',U,'arithmetic solutions',len(A)); n=0
        for c in A:
            g=geometric(c)
            if g is None: n+=1; print('  LEFT',c)
        print('  left',n)
