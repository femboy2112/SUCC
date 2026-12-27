"""Exact 12-clock Green, Gamma and carried local cyclotomic enrichment."""
from fractions import Fraction as F
from math import gcd, floor
from pathlib import Path
from functools import lru_cache
import importlib.util
HERE=Path(__file__).resolve().parent
def source(name,path):
    sp=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
T=source("cg_twin",HERE.parent/"principia_horologiorum_geminorum/twin.py")
G=source("cg_gamma",HERE.parent/"principia_gammae_computationalis/computational.py")
B=source("cg_bernoulli",HERE.parent.parent/"2026-12-23/principia_bernoulli_euler/probe.py")
N=12
rho=F(1,16)
DIV=(1,2,3,4,6,12)
PHI={1:(-1,1),2:(1,1),3:(1,1,1),4:(1,0,1),6:(1,-1,1),12:(1,0,-1,0,1)}

def basis(j):
    return tuple(F(i==j%N) for i in range(N))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def scale(a,c):return tuple(x*c for x in a)
def conv(a,b):
    return tuple(sum((a[j]*b[(i-j)%N] for j in range(N)),F()) for i in range(N))
def power(a,k):
    if k<0:raise ValueError("nonnegative integer power")
    out=basis(0)
    while k:
        if k&1:out=conv(out,a)
        a=conv(a,a);k//=2
    return out
def mobius(n):
    return {1:1,2:-1,3:-1,4:0,6:1,12:0}[n]
def avg(q):
    if N%q:raise ValueError("subgroup order")
    return tuple(F(1,q) if i%(N//q)==0 else F() for i in range(N))
def projector(d):
    if d not in DIV:raise ValueError("cyclotomic sector")
    p=tuple(F() for i in range(N))
    for e in DIV:
        if d%e==0:p=add(p,scale(avg(N//e),mobius(d//e)))
    return p
def sectors(v):return {d:conv(projector(d),v) for d in DIV}
def combine(parts):
    return tuple(sum((v[i] for v in parts.values()),F()) for i in range(N))
def poly_rem(f,g,mod=None):
    f=list(f);k=len(g)-1
    if g[-1]!=1:raise ValueError("monic")
    while len(f)>k:
        a=f.pop()
        for j in range(k):f[len(f)-k+j]-=a*g[j]
    f+=([0]*max(0,k-len(f)))
    return tuple(x if mod is None else x%mod for x in f)
def reduced(f,p,e,d):
    q=p**e
    return poly_rem([T.modfrac(x,p,e) for x in f],PHI[d],q)
def modular_recover(f,p,e):
    if p not in (5,7,11):raise ValueError("prime-to-12 CRT only")
    q=p**e
    parts=sectors(f)
    residues={d:reduced(f,p,e,d) for d in DIV}
    for d in DIV:
        assert reduced(parts[d],p,e,d)==residues[d]
        for j in DIV:
            if j!=d:assert not any(reduced(parts[d],p,e,j))
    # Multiply each residue representative by the corresponding CRT idempotent.
    rec=tuple(F() for _ in range(N))
    for d,r in residues.items():
        rec=add(rec,conv(projector(d),tuple(r)+(0,)*(N-len(r))))
    assert [T.modfrac(x,p,e) for x in rec]==[T.modfrac(x,p,e) for x in f]
    return residues

def sqrt_lift(a,p,e,r):
    if e<1 or (r*r-a)%p or not r%p:raise ValueError("simple root")
    r%=p
    for k in range(1,e):
        m=p**k
        r+=m*((a-r*r)//m*pow(2*r,-1,p)%p)
    assert (r*r-a)%p**e==0
    return r

def local(p,e):
    q=p**e
    if p==5:
        scalar=sqrt_lift(-1,p,e,2)
        # zeta^2 +/- i zeta - 1; native sqrt(73)=c sqrt(-3)
        g=((-1,scalar,1),(-1,-scalar,1))
        c=sqrt_lift(T.modfrac(F(-73,3),p,e),p,e,2)
        D=-3
    elif p==11:
        scalar=sqrt_lift(3,p,e,5)
        g=((1,scalar,1),(1,-scalar,1))
        c=sqrt_lift(-73,p,e,2)
        D=-1
    elif p==7:
        scalar=sqrt_lift(-3,p,e,2)
        # zeta=-i*omega, zeta²=-omega², split omega=(−1+sqrt−3)/2
        w=(-1+scalar)*pow(2,-1,q)%q
        g=((w*w,0,1),(pow(w,-2,q),0,1))
        c=None;D=-1
    else:raise ValueError("twin/fulcrum prime")
    prod=[0]*5
    for i,x in enumerate(g[0]):
        for j,y in enumerate(g[1]):prod[i+j]=(prod[i+j]+x*y)%q
    assert prod==[x%q for x in PHI[12]]
    for f in g:
        assert not any((r*r+f[1]*r+f[0])%p==0 for r in range(p))
        assert poly_rem(basis(0),f,q)==(1,0)
        assert poly_rem([ -1]+[0]*11+[1],f,q)==(0,0)
        assert all(poly_rem([-1]+[0]*(d-1)+[1],f,q)!=(0,0) for d in DIV if d<12)
    if c is not None:assert (c*c*D-73)%q==0
    return dict(p=p,e=e,scalar=scalar,quadratics=g,native_scale=c,quadratic_D=D)

def B2(x):return B.B2(x)
def green():
    vals=tuple(B2(F(j,N)) for j in range(N))
    m=sum(vals,F())/N
    k=tuple(z-m for z in vals)
    L=sub(scale(basis(0),2),add(basis(1),basis(-1)))
    H=scale(L,F(N*N,2))
    # normalized-measure kernel; matrix convolution multiplier divided by N.
    assert conv(H,k)==sub(scale(basis(0),N),tuple(F(1) for _ in range(N)))
    return k
def trace_green(p):return conv(p,green())[0]
def gamma_cyclic(s):
    # integer s exact, normalized folded negative-binomial kernel
    if type(s) is not int or s<0:raise ValueError("integer shape")
    a=tuple((1-rho)*rho**d/(1-rho**N) for d in range(N))
    return power(a,s)
def adj(a):return tuple(a[-j%N] for j in range(N))
def gamma_trace(s,d=12):
    a=gamma_cyclic(s)
    return trace_green(conv(projector(d),conv(a,adj(a))))
# Q(sqrt(3)) exact arithmetic for the primitive paired eigenvalues.
def qm(a,b):return (a[0]*b[0]+3*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def qp(a,n):
    r=(F(1),F())
    for _ in range(n):r=qm(r,a)
    return r
def qi(a):
    d=a[0]**2-3*a[1]**2
    return (a[0]/d,-a[1]/d)
def closed_trace(s):
    x=qm((F(2,36),F(1,36)),qp(qm((F(225),F()),qi((F(257),F(-16)))),s))
    return x[0]*2 # conjugate pair sum

def carry_ledger(end):
    rows,null,births,vertices,ledger=T.actual_ledger(end)
    tags=[]
    for r in ledger:
        n=r["n"];m=n%N
        z=dict(n=n,winding12=n//N,address=m,gcd=gcd(m,N),mod4=n%4,mod3=n%3,
               primitive=(gcd(m,N)==1),marks={})
        assert m==(9*(n%4)+4*(n%3))%N
        for p in (5,11):
            d=r["marks"][p]["depth"];q=p**d
            z["marks"][p]={}
            for W in ("P","Q"):
                mark=r["marks"][p][W]
                a=mark["charge"]
                vec=scale(basis(m),a)
                old=scale(basis(n-1),mark["old_charge"])
                raw=add(scale(conv(basis(1),old),16*p**(d-mark["old_depth"])),scale(basis(m),mark["force_numerator"]))
                assert raw==add(vec,scale(basis(m),q*mark["local_integer_carry"]))
                for j in DIV:
                    ep=projector(j)
                    assert conv(ep,raw)==add(conv(ep,vec),scale(conv(ep,basis(m)),q*mark["local_integer_carry"]))
                parts=modular_recover(vec,p,d) if d else {j:(0,)*(len(PHI[j])-1) for j in DIV}
                # Primitive evaluation deliberately same for multivariate aliases; keep basis mark.
                z["marks"][p][W]=dict(depth=d,charge=a,mark=m,sector_residues=parts,integer_carry=mark["local_integer_carry"],force=mark["force"])
                assert T.poly_eval(T.native_poly(n,p,d),r["marks"][p][W]["native_disk"],q)==a
                assert T.poly_eval(T.golden_poly(p,d),r["marks"][p][W]["golden_scaled_t"],q)==a
                assert r["complement"][W]+sum(F(r["marks"][q0][W]["charge"],q0**r["marks"][q0]["depth"]) for q0 in (5,11))==vertices[n][W]
        tags.append(z)
    return rows,null,births,vertices,ledger,tags

def marked_gamma(vertices,s,end):
    # The literal source is a sequence of signed rational forces (not sampled digits).
    # Mark AGE separately from source time and endpoint. Every original term retained.
    w=[G.coefficients(s,end+1)[j]*rho**j for j in range(end+1)]
    vals={W:[vertices[0][W]]+[vertices[n][W]-16*vertices[n-1][W] for n in range(1,end+1)] for W in ("P","Q")}
    out=[]
    for W,v in vals.items():
        ref=G.apply(s,rho,v);folded=[]
        for n in range(end+1):
            terms=[dict(age=j,source=n-j,force=v[n-j],weight=w[j],grade=j%N) for j in range(n+1)]
            f=tuple(sum((r["force"]*r["weight"] for r in terms if r["grade"]==g),F()) for g in range(N))
            parts=sectors(f)
            assert combine(parts)==f and sum(f)==ref[n]
            folded.append(dict(n=n,terms=terms,folded=f,parts=parts,sum=ref[n]))
        assert G.apply(-s,rho,[r["sum"] for r in folded])==v
        out.append(dict(rail=W,shape=s,rows=folded))
    return out

def alias():
    t=scale(add(add(basis(1),basis(2)),basis(5)),F(1,3))
    u=scale(add(add(basis(0),basis(3)),basis(4)),F(1,3))
    assert t!=u and sum(t)==sum(u)==1
    assert poly_rem(sub(t,u),PHI[12])==(0,0,0,0)
    assert conv(projector(12),t)==conv(projector(12),u)
    return t,u

def path_replay(v):
    out=[]
    for affine in (False,True):
        for n,d in ((17,4),(29,5)):
            records=T.C.path_bank(v,n,d,1,F(3,2),affine)
            for r in records:
                phase=basis(0)
                for edge in r["edges"]:phase=conv(phase,basis(edge["j"]-edge["i"]))
                assert phase==basis(d)
                r["grade"]=d%12
                r["chronological_winding"]=d//12
            assert T.C.aggregated_paths(records)==T.C.dynamic_bridge(v,n,d,1,F(3,2),affine)
            assert sum(r["weight"] for r in records)==1
            out.append(dict(start=n,d=d,affine=affine,paths=records))
    return out

# Source offsets from RECIPROCAE's literal four lanes 8*n+a.
# With one-based n they are n-(8-a)/8, exactly OLEI's source poles.
LANE_SOURCE=source("cg_lanes",HERE.parent.parent/"2026-12-24/principia_cyclotomiae_reciprocae/cyclotomic.py")
POLES=tuple((F(8-a,8),c) for a,c in LANE_SOURCE.LANES)
def pole_energy(p):
    return sum((a*b*c*B2(x-y+F(r,12)) for r,c in enumerate(p)
                for x,a in POLES for y,b in POLES),F())
def pole_fold(m):
    return sum((F(a*b,m*m)*B2(m*(x-y)) for x,a in POLES for y,b in POLES),F())
def pole_receipt():
    es={d:pole_energy(projector(d)) for d in DIV}
    assert es=={d:sum((mobius(d//e)*pole_fold(12//e) for e in DIV if d%e==0),F()) for d in DIV}
    full=pole_fold(1);assert sum(es.values())==full
    C=pole_energy(conv(projector(12),add(basis(1),basis(-1))))
    Eplus=(es[12]/2,C/6) # E+=E/2+C/(2sqrt(3))
    # exact spectrum of the static signed poles under the circular Gamma comparison
    g={}
    for s in (0,1,2,4,8):
        a=gamma_cyclic(s)
        v=pole_energy(conv(projector(12),conv(a,adj(a))))
        z=qm(Eplus,qp(qm((F(225),F()),qi((F(257),F(-16)))),s))
        assert v==2*z[0]
        g[s]=v
    return dict(poles=POLES,phase24=[int(24*x) for x,c in POLES],energy=full,
                sectors=es,primitive_fraction=es[12]/full,primitive_C=C,primitive_plus=Eplus,
                gamma_primitive=g)
