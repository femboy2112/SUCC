"""Independent A3 implementation of the MR-03/MR-04 mixed radial-binary flux from
manuscript definitions (principia_rigiditatis_mahler_radialis, PR #973). Not importing repo code."""
from fractions import Fraction as F
from math import comb, factorial, cos, sin, pi, ceil, log2, floor
import cmath, sys, json
def r(n): return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
NMAX=1300
U=[F(0)]
for n in range(1,NMAX): U.append(16*U[-1]+r(n))
def v2(x):
    x=F(x)
    if x==0: return 10**9
    n,d=x.numerator,x.denominator;c=0
    while n%2==0:n//=2;c+=1
    while d%2==0:d//=2;c-=1
    return c
def gap(k):
    t=3*k+1;h=0
    while t%2==0:t//=2;h+=1
    return h,t
def word_from(N,ell):
    k=2*N-1;w=[]
    for _ in range(ell):
        h,k=gap(k);w.append(h)
    return tuple(w)
def cohort(lo,hi,w):
    out=[]
    for N in range(lo,hi):
        if word_from(N,len(w))==tuple(w):
            h,y=gap(2*N-1);out.append((N,(y+1)//2))
    return out
def isprime(n):
    if n<2:return False
    i=2
    while i*i<=n:
        if n%i==0:return False
        i+=1
    return True
def frac(x): return x-(x.numerator//x.denominator)
def ee(x): t=2*pi*float(frac(x)); return complex(cos(t),sin(t))
def run(lo,hi,w,L=1,k=1,v=1,m=1,r0=1,verbose=True):
    co=cohort(lo,hi,w);B=len(co)
    N=[c[0] for c in co];M=[c[1] for c in co]
    A=N[1]-N[0];C=M[1]-M[0]
    assert all(N[i]-N[i-1]==A and M[i]-M[i-1]==C for i in range(1,B)),'not affine'
    a2,c2=v2(A),v2(C)
    # bank
    digits=[(0,0),(1,0),(-1,0),(0,1),(0,-1)]
    import itertools
    Gam=[]
    for ds in itertools.product(digits,repeat=L-1):
        g1=sum(dd[0]*16**(k*A*(j+1)) for j,dd in enumerate(ds));g2=sum(dd[1]*16**(k*C*(j+1)) for j,dd in enumerate(ds))
        Gam.append((v*g1,v*g2))
    assert len(set(Gam))==5**(L-1)
    # blocks: prime births p=2t-1>=5
    ps=[p for p in range(5,2*max(N)+1,2) if isprime(p)]
    import bisect
    bl=[bisect.bisect_right(ps,2*n-1) for n in N];bl=[b-bl[0] for b in bl];D=max(bl)+1
    qstar=max(1,ceil(log2(B)))
    atoms=[]  # (gamma_idx, block, sign, phase complex, full label int mod 2^qstar)
    iso_fail=0
    for gi,(g1,g2) in enumerate(Gam):
        for s,a,b in [(1,g1,g2+v),(-1,g1+v,g2)]:
            e1=v2(a)+m*a2 if a!=0 else 10**9; e2=v2(b)+m*c2 if b!=0 else 10**9
            if e1==e2: raise ValueError('resonant order')
            sc=m-1+v2(factorial(m))+min(e1,e2)
            def om(i): return a*U[N[0]+A*i]+b*U[M[0]+C*i]
            def back(i): return sum((-1)**(m-1-j)*comb(m-1,j)*om(i-j) for j in range(m))
            b0=back(0)
            Z=[(back(i)-b0)/F(2)**sc for i in range(B)]
            for i in range(B):
                for j in range(i):
                    if v2(Z[i]-Z[j])!=v2(i-j): iso_fail+=1
            Q=2**qstar
            for i in range(B):
                lab=(Z[i].numerator*pow(Z[i].denominator,-1,Q))%Q
                atoms.append((gi,bl[i],s,ee(om(i)),lab))
    def Uf(rr,q):
        tot=0.0;Qq=2**q
        for a_ in range(1-rr,D):
            cells={}
            for (gi,b,s,ph,lab) in atoms:
                if a_<=b<a_+rr:
                    key=(gi,lab%Qq);cells[key]=cells.get(key,0)+s*ph
            tot+=sum(abs(z)**2 for z in cells.values())
        return tot/(rr*B*B)
    # direct E_B
    EB=0.0
    for gi in range(len(Gam)):
        S=sum(s*ph for (g,b,s,ph,lab) in atoms if g==gi);EB+=abs(S/B)**2
    Fv=sum(s*ph for (g,b,s,ph,lab) in atoms if g==0)/(2*B)
    radii=[r0]
    while radii[-1]<D: radii.append(2*radii[-1])
    cache={}
    def UU(rr,q):
        if (rr,q) not in cache: cache[(rr,q)]=Uf(rr,q)
        return cache[(rr,q)]
    Mtab={}
    total=0.0
    for j,rr in enumerate(radii):
        for q in range(qstar):
            Mv=UU(2*rr,q)-UU(rr,q)-UU(2*rr,q+1)+UU(rr,q+1)
            # independent sibling cross formula
            Qq=2**q;cross=0.0
            for a_ in range(1-2*rr,D):
                left={};right={}
                for (gi,b,s,ph,lab) in atoms:
                    if a_<=b<a_+rr: left[(gi,lab%(2*Qq))]=left.get((gi,lab%(2*Qq)),0)+s*ph
                    if a_+rr<=b<a_+2*rr: right[(gi,lab%(2*Qq))]=right.get((gi,lab%(2*Qq)),0)+s*ph
                for gi in range(len(Gam)):
                    for beta in range(Qq):
                        cross+=(left.get((gi,beta),0)*right.get((gi,beta+Qq),0).conjugate()).real
                        cross+=(left.get((gi,beta+Qq),0)*right.get((gi,beta),0).conjugate()).real
            cross/=(rr*B*B)
            assert abs(Mv-cross)<1e-9,(rr,q,Mv,cross)
            Mtab[(rr,q)]=Mv
            total+=(2 if j==len(radii)-1 else 1)*Mv
    rJ=radii[-1]
    term=2*UU(2*rJ,0)-UU(rJ,0)
    corners=UU(r0,0)+(2*UU(2*rJ,qstar)-UU(rJ,qstar)-UU(r0,qstar))
    # occupancy bound MR-03
    MB=max(sum(1 for b in bl if b==x) for x in range(D))
    bound_ok=all(UU(rr,q)<=4*len(Gam)*min(rr*MB/B,1/2**q+1/B)+1e-12 for (rr,q) in cache)
    res=dict(word=w,segment=[lo,hi],B=B,A=A,C=C,L=L,bank=len(Gam),m=m,D=D,qstar=qstar,radii=radii,
             E_B=EB,four_absF_sq=4*abs(Fv)**2,terminal_2U2r_minus_Ur=term,sumM_weighted=total,corners=corners,
             telescoping_residual=EB-(total+corners),isometry_failures=iso_fail,MR03_bound_ok=bound_ok,
             max_abs_M=max(abs(x) for x in Mtab.values()),
             M_table={f'{k[0]},{k[1]}':round(vv,6) for k,vv in sorted(Mtab.items())})
    return res
if __name__=='__main__':
    out=[]
    for args in [dict(lo=92,hi=365,w=(3,2),L=1,m=1),dict(lo=92,hi=365,w=(3,2),L=1,m=3),dict(lo=92,hi=365,w=(3,2),L=2,m=1),
                 dict(lo=547,hi=821,w=(1,1),L=1,m=1),dict(lo=547,hi=821,w=(1,1),L=1,m=3),dict(lo=547,hi=821,w=(1,1),L=2,m=1)]:
        try: res=run(**args)
        except Exception as ex: res=dict(args=str(args),error=repr(ex))
        out.append(res)
        print(json.dumps({k:v for k,v in res.items() if k!='M_table'}))
    json.dump(out,open('/home/claude/scratch/A3/frontier/mflux_out.json','w'),indent=1)
