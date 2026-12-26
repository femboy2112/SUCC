"""Exact local twin-clock normalization and source-resolved prime jet ledger."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, floor
from pathlib import Path
import importlib.util
HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("twin_conn",HERE.parent/"principia_connexionis_observatorum/connection.py")
C=importlib.util.module_from_spec(sp);sp.loader.exec_module(C)
B=16
GOLD=(0,0,-4)
TAL=(110,5329,0)
P=(F(5),F(11))

def val(x,p):
    if not x:raise ValueError("valuation zero")
    r=F(x);a=abs(r.numerator);b=r.denominator;v=0
    while a%p==0:a//=p;v+=1
    while b%p==0:b//=p;v-=1
    return v

def modfrac(x,p,e):
    x=F(x);q=p**e
    if q==1:return 0
    if x.denominator%p==0:raise ValueError("nonintegral p-adic coefficient")
    return x.numerator*pow(x.denominator,-1,q)%q

def poly_mul(a,b,L):
    z=[F(0)]*L
    for i,x in enumerate(a[:L]):
        for j,y in enumerate(b[:L-i]):z[i+j]+=x*y
    return z

def poly_eval(a,z,q):
    v=0
    for c in reversed(a):v=(v*z+c)%q
    return v

def inv_digit(poly,p,e,a):
    if e==0:return 0
    z=0
    for k in range(1,e+1):
        m=p**k;step=p**(k-1)
        hits=[z+i*step for i in range(p) if poly_eval(poly,z+i*step,m)==a%m]
        if len(hits)!=1:raise ValueError("normalization not uniquely liftable")
        z=hits[0]
    return z

def radicands(n):
    x=16*n-9
    return x*x-73,(x+16)**2-73

def rad_series(n,p):
    x=16*n-9
    out=[]
    for u in (x,x+16):
        a=u*u-73
        if a%p==0:raise ValueError("native sheet branch or pole")
        out.append([F(1),F(32*p*u,a),F(256*p*p,a)])
    return out

def inverse_sqrt(a,L):
    if a[0]!=1:raise ValueError("unit constant")
    u=list(a);u[0]=F(0);v=[F(1)]+[F(0)]*(L-1)
    s=list(v)
    for j in range(1,L):
        v=poly_mul(v,u,L)
        c=F((-1)**j*comb(2*j,j),4**j)
        s=[x+c*y for x,y in zip(s,v)]
    return s

def differential_series(n,p,L,independent=False):
    a,b=rad_series(n,p)
    if not independent:return poly_mul(inverse_sqrt(a,L),inverse_sqrt(b,L),L)
    # Independent ODE: 2 A f' + A' f = 0, f(0)=1, A=a*b.
    A=poly_mul(a,b,5);f=[F(1)]
    for j in range(1,L):
        f.append(-sum((2*j-k)*A[k]*f[j-k] for k in range(1,min(j,4)+1))/(2*j))
    return f

@lru_cache(maxsize=4096)
def native_poly(n,p,e):
    if p not in (5,11) or e<0:raise ValueError("twin prime/depth")
    if not e:return (0,)
    q=p**e;f=differential_series(n,p,2*e)
    coeff=[0]+[modfrac(v/(j+1),p,e) for j,v in enumerate(f)]
    den=sum(coeff)%q
    assert den%p==1
    return tuple(v*pow(den,-1,q)%q for v in coeff)

def add(P,Q,curve=GOLD,p=None):
    if P is None:return Q
    if Q is None:return P
    a,b,c=curve;x,y=P;u,v=Q
    r=lambda z:z if p is None else z%p
    if x==u and r(y+v)==0:return None
    num,den=((3*x*x+2*a*x+b,2*y) if P==Q else (v-y,u-x))
    if p is None:m=F(num,den)
    else:m=num*pow(den%p,-1,p)%p
    X=r(m*m-a-x-u);Y=r(m*(x-X)-y)
    assert r(Y*Y-X**3-a*X*X-b*X-c)==0
    return X,Y

def multiple(k,P,curve=GOLD,p=None):
    if k<0:return multiple(-k,(P[0],(-P[1]) if p is None else (-P[1])%p),curve,p)
    o=None
    while k:
        if k&1:o=add(o,P,curve,p)
        k//=2
        if k:P=add(P,P,curve,p)
    return o

def count(curve,p):
    a,b,c=curve
    return 1+sum((y*y-x**3-a*x*x-b*x-c)%p==0 for x in range(p) for y in range(p))

def formal_parameter(R):
    if R is None:return F(0)
    return -R[0]/R[1]

@lru_cache(maxsize=8)
def return_point(p):
    m={5:3,11:2}[p];r=multiple(m,P)
    assert val(formal_parameter(r),p)==1
    return r

@lru_cache(maxsize=64)
def golden_log_scaled(p,e):
    """log_G(p u)/p truncated mod p^e. w=t³H; H=1-4t^6 H³."""
    if not e:return (0,)
    L=2*e;H=[F(1)]+[F(0)]*(L-1)
    for m in range(6,L):
        if m%6==0:
            H[m]=-4*poly_mul(poly_mul(H,H,m-5),H,m-5)[m-6]
    inv=[F(1)]
    for m in range(1,L):inv.append(-sum(H[j]*inv[m-j] for j in range(1,m+1)))
    omega=[F(1)]+[sum(F(j,2)*H[j]*inv[m-j] for j in range(1,m+1)) for m in range(1,L)]
    return tuple([0]+[modfrac(c*p**m/(m+1),p,e) for m,c in enumerate(omega)])

@lru_cache(maxsize=64)
def golden_poly(p,e):
    if not e:return (0,)
    q=p**e;g=golden_log_scaled(p,e)
    u=modfrac(formal_parameter(return_point(p))/p,p,e)
    base=poly_eval(g,u,q);assert base%p!=0
    return tuple(x*pow(base,-1,q)%q for x in g)

def encode(n,p,e,a):
    q=p**e;a%=q
    np=native_poly(n,p,e);gp=golden_poly(p,e)
    z=inv_digit(np,p,e,a);u=inv_digit(gp,p,e,a)
    assert poly_eval(np,z,q)==poly_eval(gp,u,q)==a
    return dict(base=n,prime=p,depth=e,charge=a,native_disk=z,
                native_clock=n+p*z,golden_t=p*u,golden_scaled_t=u,
                # Clock residue is separate from source charge; torsion order 3 or 2.
                torsion_period={5:3,11:2}[p],torsion_clock=n%{5:3,11:2}[p])

def depth(x,p):
    d=F(x).denominator;e=0
    while d%p==0:d//=p;e+=1
    return e

def primary(x,p,e):
    z=F(x);d=z.denominator;v=depth(z,p)
    if v>e:raise ValueError("insufficient marked envelope")
    d//=p**v
    return z.numerator*pow(d,-1,p**e)*p**(e-v)%p**e if e else 0

def actual_ledger(end):
    rows,null,births,v=C.recover(end)
    prev={p:dict(depth=0,P=0,Q=0) for p in (5,11)}
    ledger=[]
    for n in range(1,end+1):
        r={W:v[n][W]-B*v[n-1][W] for W in ("P","Q")};marks={}
        for p in (5,11):
            old=prev[p];e=max(old["depth"],*(depth(z,p) for z in r.values()))
            a={};records={}
            for W in ("P","Q"):
                f=primary(r[W],p,e);raw=B*p**(e-old["depth"])*old[W]+f
                a[W]=raw%p**e
                assert a[W]==primary(v[n][W],p,e)
                x=encode(n,p,e,a[W])
                x.update(force_numerator=f,old_depth=old["depth"],old_charge=old[W],
                         raw=raw,local_integer_carry=raw//p**e,force=r[W])
                records[W]=x
            prev[p]=dict(depth=e,**a)
            marks[p]=dict(depth=e,P=records["P"],Q=records["Q"])
        comp={W:v[n][W]-sum(F(marks[p][W]["charge"],p**marks[p]["depth"]) for p in (5,11)) for W in ("P","Q")}
        assert all(depth(comp[W],p)==0 for W in ("P","Q") for p in (5,11))
        ledger.append(dict(n=n,marks=marks,complement=comp,winding={W:floor(v[n][W]) for W in ("P","Q")}))
    return rows,null,births,v,ledger

def finite_sheet_counts(p):
    # F_{p²} using i²=2, a nonsquare at 5 and 11; all four adjacent sheets.
    q=p
    def a(x,y):return ((x[0]+y[0])%q,(x[1]+y[1])%q)
    def neg(x):return (-x[0]%q,-x[1]%q)
    def m(x,y):return ((x[0]*y[0]+2*x[1]*y[1])%q,(x[0]*y[1]+x[1]*y[0])%q)
    def c(k):return (k%q,0)
    def sub(x,y):return a(x,neg(y))
    def div(x,y):
        d=(y[0]**2-2*y[1]**2)%q
        return m(x,(y[0]*pow(d,-1,q)%q,-y[1]*pow(d,-1,q)%q))
    elements=[(x,y) for x in range(q) for y in range(q)]
    count0=0
    for n in range(p):
        A0,A1=radicands(n)
        roots=[[z for z in elements if m(z,z)==c(A)] for A in (A0,A1)]
        assert all(len(r)==2 for r in roots)
        for y0 in roots[0]:
            for y1 in roots[1]:
                v=div(a(y1,y0),c(2));w=div(sub(y1,y0),c(2));v2=m(v,v)
                z=div(m(w,sub(v2,c(64))),c(8))
                X=sub(m(c(2),a(z,v2)),c(55));Y=m(m(c(2),v),X)
                assert m(Y,Y)==m(X,a(a(m(X,X),m(c(110),X)),c(5329)))
                vv=div(Y,m(c(2),X));zz=sub(div(a(X,c(55)),c(2)),m(vv,vv))
                ww=div(m(c(8),zz),sub(m(vv,vv),c(64)))
                assert (sub(vv,ww),a(vv,ww))==(y0,y1)
                count0+=1
    return count0

def dlog_two(p,e):
    if e<1:raise ValueError("finite depth")
    q=p**e
    # bounded small calibration, exact modular enumeration
    M=(p-1)*p**(e-1);v=1;c=None
    for i in range(M):
        if v==3%q:c=i
        v=v*2%q
        if v==1:
            assert i+1==M
    assert c is not None
    return M,c
