"""Exact reflected Green geometry, native branch stress and hostile cycles.
All certificates use integers or Fraction; displayed ppm are only floors.
"""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm
import json

def frac(x): return x % 1
def b2(x):
    x=frac(x)
    return x*x-x+F(1,6)
def bank(xs):
    c=Counter(map(frac,xs))
    return {x:F(n,len(xs)) for x,n in c.items()}
def green(p,q=None):
    if q is None: q=p
    return sum((u*v*b2(x-y) for x,u in p.items() for y,v in q.items()),F())
def push(p,b):
    q=Counter()
    for x,w in p.items(): q[frac(b*x)]+=w
    return dict(q)

class Primitive:
    """Right-continuous CDF minus x, with its mean subtracted."""
    def __init__(self,p):
        self.x=sorted(p)
        self.c=[F()]
        for x in self.x:self.c.append(self.c[-1]+p[x])
        assert self.c[-1]==1
        self.mean=F(1,2)-sum(x*w for x,w in p.items())
    def __call__(self,x):
        x=frac(x)
        return self.c[bisect_right(self.x,x)]-x-self.mean

def gaps(p):
    xs=sorted(p); n=len(xs)
    lengths=[frac(xs[(i+1)%n]-x) if n>1 else F(1) for i,x in enumerate(xs)]
    d=Primitive(p)
    a=[d(x)-ell/2 for x,ell in zip(xs,lengths)]
    v={x:(lengths[i-1]+lengths[i])/2 for i,x in enumerate(xs)}
    assert sum(lengths)==1 and sum(v.values())==1
    assert sum(ell*t for ell,t in zip(lengths,a))==0
    for i,x in enumerate(xs):
        j=(i+1)%n
        assert a[j]-a[i]==p[xs[j]]-v[xs[j]]
    floor=sum(ell**3 for ell in lengths)/6
    bulk=2*sum(ell*t*t for ell,t in zip(lengths,a))
    # Integrated piecewise linear solution H u = p - Voronoi masses.
    u=[F()]
    for ell,t in zip(lengths,a):u.append(u[-1]-2*ell*t)
    assert u[-1]==0
    energy=sum((u[i+1]-u[i])**2/(2*ell) for i,ell in enumerate(lengths))
    assert energy==bulk==sum(u[i]*(p[x]-v[x]) for i,x in enumerate(xs))
    return floor,bulk,v,max(lengths)

def branch(p,b):
    """Exact simultaneous inverse chart integration. R constant on child gaps."""
    d=Primitive(p); child=push(p,b); cd=Primitive(child)
    cuts=sorted({F(),F(1),*child})
    # Independent marks: put each parent atom in the chart and child rank.
    marks=[Counter() for _ in range(b)]
    for x,w in p.items():marks[int(b*x)][frac(b*x)]+=w
    totals=[sum(m.values(),F()) for m in marks]
    pre=[sum(totals[:j],F()) for j in range(b)]
    offset=[pre[j]-sum(pre)/b-F(2*j-b+1,2*b) for j in range(b)]
    ranks=[]
    for m in marks:
        xs=sorted(m);pref=[F()]
        for x in xs:pref.append(pref[-1]+m[x])
        ranks.append((xs,pref))
    z=F()
    for lo,hi in zip(cuts,cuts[1:]):
        x=(lo+hi)/2
        vv=[d((x+j)/b) for j in range(b)]
        mean=sum(vv)/b
        assert b*mean==cd(x)
        Fj=[pref[bisect_right(xs,x)] for xs,pref in ranks]
        assert all(v-mean==offset[j]+Fj[j]-sum(Fj)/b
                   for j,v in enumerate(vv))
        z+=2*(hi-lo)*sum((v-mean)**2 for v in vv)/b
    return z

def tent(x,b):
    z=frac(x);d=min(z,1-z)
    return b*max(0,1-b*d)-1

def pair_tent(p,b):
    return sum(u*v*tent(x-y,b) for x,u in p.items() for y,v in p.items())

def compare(p,b):
    f,g,v,_=gaps(p); J=f+g
    assert J==green(p)
    assert f==green(v) and green(p,v)==f
    child=push(p,b); jchild=green(child)
    beta=branch(p,b)
    assert J==beta+jchild/b**2
    # Independent reflected primitive kernel and explicit original signed tent.
    prim=sum(u*v*(b2(x-y)-b2(b*(x-y))/b**2)
             for x,u in p.items() for y,v in p.items())
    assert prim==beta
    K=pair_tent(p,b)
    assert 8*beta<=K<=2*b*b*beta
    for x in p:
        for y in p:
            z=x-y;a=F(1,b)
            assert tent(z,b)==b*b*(b2(z)-(b2(z+a)+b2(z-a))/2)
    # Explicit reflection even with boundary atoms and unequal weights.
    refl={frac(-x):w for x,w in p.items()}
    assert green(refl)==J and branch(refl,b)==beta
    return J,beta

def check_banks():
    cases=0
    for n in (1,2,3,4):
        for xs in product(range(5),repeat=n):
            p=bank([F(x,5) for x in xs])
            for b in (2,3,16):compare(p,b);cases+=1
    for p in ({F(0):F(1,7),F(1,5):F(2,7),F(3,4):F(4,7)},
              {F(1,16):F(1,4),F(15,16):F(3,4)}):
        for b in (2,3,16):compare(p,b);cases+=1
    return cases

def p_force(n):
    return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
def ppm(x): return int(x*10**6)
def native():
    # Reproduce the actual zero-seed common lift gamma_1=2/15.
    b=16;H=1;V=F();C=[F()];q=[F()]
    for n in range(1,513):
        H=lcm(H,lcm(3,2*n-1));V=b*V+(F(2,15) if n==1 else p_force(n))
        C.append(F((H*V)//1,H));q.append(C[-1]-b*C[-2])
    out=[]
    for B in (8,16,32,64,128,256):
        N=2*B; p=bank(C[B:N]);child=push(p,b);nextp=bank(C[B+1:N+1])
        fl,bu,_,mx=gaps(p);J=fl+bu
        jc=sum(gaps(child)[:2]);beta=branch(p,b)
        assert J==beta+jc/b**2
        # Actual transported child seam: exact Green distance for small shells.
        if B<=32:
            assert J==green(p) and jc==green(child)
            assert 8*beta<=pair_tent(p,b)<=2*b*b*beta
            jdiff=green(p)+green(child)-2*green(p,child)
            # triangle: each force shift plus one endpoint difference.
            # sqrt(2*max |q|)+sqrt(1/2)/B <= rational majorant
            # use 2(a^2+b^2) to avoid radicals.
            assert 0<=jdiff<=4*max(abs(t) for t in q[B+1:N+1])+F(1,B*B)
            # Amplitude-level Neumann sewing inequality, radicals eliminated.
            pnorm=beta/(1-F(1,b*b))
            x=J+pnorm-jdiff/(b-1)**2
            assert x<=0 or x*x<=4*J*pnorm
        # Verify source alignment at every clock, not just sorted phases.
        assert all(frac(b*C[n]+q[n+1])==frac(C[n+1]) for n in range(B,N))
        # Exact seam of periodic winding, whose push is identical.
        m=C[N]//1;d=b**B-1;w=m%b**B
        cyc=bank([F(w*pow(b,j,d)%d,d) for j in range(B)])
        jcyc=sum(gaps(cyc)[:2])
        assert push(cyc,b)==cyc and branch(cyc,b)==(1-F(1,b*b))*jcyc
        out.append(dict(B=B,distinct=len(p),green_ppm=ppm(J),floor_ppm=ppm(fl),
                        bulk_ppm=ppm(bu),primitive_branch_ppm=ppm(beta),
                        cyclic_green_ppm=ppm(jcyc),max_gap_ppm=ppm(mx)))
    return out

def debruijn(b,k):
    a=[0]*(b*k+1);out=[]
    def db(t,p):
        if t>k:
            if k%p==0:out.extend(a[1:p+1])
        else:
            a[t]=a[t-p];db(t+1,p)
            for j in range(a[t-p]+1,b):
                a[t]=j;db(t+1,t)
    db(1,1)
    return out

def hostile():
    # Balanced under complementation, exact expanding-map stationarity,
    # dense and all rotations distinct. Long 0/max runs keep common bias.
    out=[]
    for k in (2,3,4,5,6,7):
        b=2;D=debruijn(b,k);D+=D[:k-1];L=len(D)+k
        half=[0]*L+D;w=half+[b-1-x for x in half]
        n=len(w);num=0
        for t in w:num=num*b+t
        den=b**n-1
        p=bank([F(num*pow(b,j,den)%den,den) for j in range(n)])
        fl,bu,_,mx=gaps(p);J=fl+bu;B=branch(p,b)
        assert len(p)==n and push(p,b)==p
        assert {frac(-x):v for x,v in p.items()}==p
        assert len({tuple(w[(j+s)%n] for s in range(k)) for j in range(n)})==b**k
        assert mx<=F(2,b**k) and B==(1-F(1,b*b))*J
        out.append(dict(k=k,radix=b,points=n,max_gap_ppm=ppm(mx),
                        green_ppm=ppm(J),floor_ppm=ppm(fl),bulk_ppm=ppm(bu)))
    # Native radix-16 finite dense, tie-free reflection control.
    b=16;k=1;D=debruijn(b,k);L=len(D)+k;half=[0]*L+D
    w=half+[b-1-x for x in half];n=len(w);num=0
    for t in w:num=num*b+t
    den=b**n-1;p=bank([F(num*pow(b,j,den)%den,den) for j in range(n)])
    fl,bu,_,mx=gaps(p);J=fl+bu
    assert len(p)==n and push(p,b)==p and {frac(-x):v for x,v in p.items()}==p
    assert mx<=F(2,b**k) and branch(p,b)==(1-F(1,b*b))*J
    out.append(dict(k=k,radix=b,points=n,max_gap_ppm=ppm(mx),
                    green_ppm=ppm(J),floor_ppm=ppm(fl),bulk_ppm=ppm(bu)))
    return out

def receipt():
    return dict(exact_banks=check_banks(),native_shells=native(),hostile_cycles=hostile())

if __name__=="__main__":print(json.dumps(receipt(),indent=2,sort_keys=True))
