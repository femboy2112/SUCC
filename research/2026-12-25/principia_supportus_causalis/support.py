"""Exact complementary moment reconstruction, with the authentic null/absolute ledgers."""
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
import importlib.util
HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("sup_imp",HERE.parent/"principia_impetus_observatoris/impetus.py")
IO=importlib.util.module_from_spec(sp);sp.loader.exec_module(IO)
E=IO.E

def source(end):
    rows,null,births=E.recover(end)
    rails=IO.null_rows(rows,null)
    d=[F(0)]+[r["delta"] for r in rails]
    return rows,null,births,rails,d

def differences(values):
    v=list(values);tab=[]
    while v:
        tab.append(v)
        v=[a-b for a,b in zip(v,v[1:])]
    return tab

def moments(d):
    if not d or d[0]!=0:raise ValueError("balanced null required")
    return [r/n for n,r in enumerate(d[1:],1)]

def mixed(a):
    return differences(a) # tab[k][j] = int t^j (1-t)^k dmu

def flux(a,n,k,tab=None):
    if min(n,k)<0 or n+k>len(a):raise ValueError("clock/order outside data")
    b=mixed(a) if tab is None else tab
    return (n*b[k][n-1] if n else F())-(k*b[k-1][n] if k else F())

def bernstein(a,N):
    if N<1 or N>=len(a):raise ValueError("insufficient chronological data")
    b=mixed(a[:N+1])
    w=[comb(N,j)*b[N-j][j] for j in range(N+1)]
    if any(x<0 for x in w):raise ValueError("negative mixed weight")
    assert sum(w)==a[0]
    # representation by atomic mass at j/N and beta mean density at each node
    return dict(N=N,weights=w,grid=[F(j,N) for j in range(N+1)],
                density=[(N+1)*x for x in w],mass=a[0],
                mean=sum(F(j,N)*x for j,x in enumerate(w)),
                second=sum(F(j,N)**2*x for j,x in enumerate(w)),
                # normalized W1 <= 1/(2 sqrt N), report squared bound
                W1_bound_squared=F(1,4*N))

def hankel_pivots(a,rank,offset=0):
    if rank<1 or offset<0 or 2*rank-2+offset>=len(a):raise ValueError("moment range")
    g=[[a[i+j+offset] for j in range(rank)] for i in range(rank)]
    piv=[]
    for k in range(rank):
        q=g[k][k]
        if q<=0:raise ValueError("not strictly positive Hankel")
        piv.append(q)
        for i in range(k+1,rank):
            for j in range(k+1,rank):g[i][j]-=g[i][k]*g[k][j]/q
    return piv

def mul(a,b):
    z=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):z[i+j]+=x*y
    return z

def add(a,b):
    z=[F(0)]*max(len(a),len(b))
    for i,x in enumerate(a):z[i]+=x
    for i,x in enumerate(b):z[i]+=x
    return z

def scale(a,c):return [x*c for x in a]
def derivative(a):return [(i+1)*v for i,v in enumerate(a[1:])]
def integral(a):return [F(0)]+[v/(i+1) for i,v in enumerate(a)]
def power(a,k):
    r=[F(1)]
    for _ in range(k):r=mul(r,a)
    return r

def kernel_poly(J):
    # F=q/D, D=4-4x+2x^3-x^4, 1<=D<=4
    if J<1:raise ValueError("positive truncation")
    B=[F(0),F(1),F(0),F(-1,2),F(1,4)]
    q=[F(-1),F(2),F(-1,2)]
    p=[F(1)];s=[F(0)]
    for _ in range(J):s=add(s,p);p=mul(p,B)
    return scale(mul(q,s),F(1,4))

def beta_integral(n,k,power_x=0):
    if min(n,k,power_x)<0:raise ValueError("nonnegative exponents")
    den=1
    for j in range(k+1):den*=8*(n+j)+power_x+1
    return F(8**k*factorial(k),den)

def null_interval(n,k,J=24,poly=None):
    p=kernel_poly(J) if poly is None else poly
    center=sum(c*beta_integral(n,k,i) for i,c in enumerate(p) if c)
    err=F(3,4)**J*beta_integral(n,k)
    return center-err,center+err

def shift_poly(p,s):
    return [sum(p[j]*comb(j,i)*s**(j-i) for j in range(i,len(p))) for i in range(len(p))]

def integrate_poly(p,a,b):
    return sum(c*(b**(i+1)-a**(i+1))/(i+1) for i,c in enumerate(p))

def finite_mutation(N):
    # genuine compactly supported moment-null perturbation in t-variable;
    # N+3 vanishing order gives C^1 extension after N+1 derivatives.
    a,b=F(1,4),F(1,2)
    p=mul(power([-a,F(1)],N+3),power([b,F(-1)],N+3))
    for _ in range(N+1):p=derivative(p)
    vals=[integrate_poly([F(0)]*j+p,a,b) for j in range(N+2)]
    assert not any(vals[:-1]) and vals[-1]!=0
    return dict(N=N,interval=[a,b],coefficients=p,moments=vals,
                value_at_mid=sum(c*((a+b)/2)**j for j,c in enumerate(p)))

def source_controls(rows,null,births,rails,d,cut=20):
    end=len(d)-1
    # Same-force alteration, not selected zero origin; exact terminal common P lock.
    seed=-rails[-1]["P"]/16**end
    lock=[]
    for r in rails:
        n=r["n"];sh=16**n*seed
        p,q=r["P"]+sh,r["Q"]+sh
        assert p-q==r["delta"]
        pp=lock[-1]["P"] if lock else seed
        qq=lock[-1]["Q"] if lock else seed
        op=rails[n-2]["P"] if n>1 else F()
        oq=rails[n-2]["Q"] if n>1 else F()
        assert p-16*pp==r["P"]-16*op and q-16*qq==r["Q"]-16*oq
        lock.append(dict(n=n,P=p,Q=q,shift=sh,delta=p-q))
    assert lock[-1]["P"]==0
    birth=next(b for b in births if b["t"]>cut)
    moved=(birth["d"]+1)%birth["p"]
    edited=E.admission(rows,null,birth,moved,end)
    assert edited["exact_null"] and not edited["literal_range"]
    late=[]
    for r in rails:
        n=r["n"];sh=F(0) if n<birth["t"] else 16**(n-birth["t"])*edited["delta"]
        p,q=r["P"]+sh,r["Q"]+sh
        assert p-q==r["delta"]
        late.append(dict(n=n,P=p,Q=q,shift=sh,delta=p-q))
    assert all(late[i]["P"]==rails[i]["P"] for i in range(cut))
    return dict(seed=seed,lock=lock,late_birth=edited,late=late,cut=cut,
                distinction="absolute anchor or canonical force range, never null moments")

def sign_crossings(tab,clocks):
    result=[]
    for n in clocks:
        k=next((k for k,r in enumerate(tab) if n<len(r) and r[n]<0),None)
        result.append(dict(n=n,first_negative=k,previous=tab[k-1][n] if k else None,
                           negative=tab[k][n] if k is not None else None))
    return result
