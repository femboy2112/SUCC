"""Exact marked BBP spectral emission, Cayley jets and finite Gamma commutators.

A finite source-address chart, not a replacement for the selected history.
Only standard-library arithmetic; original source modules are read-only donors.
"""
from fractions import Fraction as F
from math import floor
from pathlib import Path
from functools import lru_cache
import importlib.util

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
B = 16
Q = F(1, B)
M = 8

def source(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

DUCK = source("es_duck", "observational_succ/duck_bbp.py")
CRT = source("es_crt", "research/2026-12-24/principia_cyclotomiae_reciprocae/cyclotomic.py")
LANES = tuple(CRT.LANES)

def natural(n):
    if type(n) is not int or n < 0:
        raise ValueError("nonnegative integer")
    return n

def static_source(z=0):
    z = F(z)
    return sum((F(c, z+a) for a,c in LANES), F())

def prefix_atoms(end):
    natural(end)
    return tuple((M*n+a, B**(end-1-n)*c)
                 for n in range(end) for a,c in LANES)

def resolvent(atoms, z=0):
    z = F(z)
    return sum((F(c, z+a) for a,c in atoms), F())

def period_partial(z, length):
    natural(length)
    return sum((Q**n*static_source(F(z)+M*n) for n in range(length)), F())

def tail_shifted_partial(z, start, length):
    return period_partial(F(z)+M*start,length)

def moments(atoms, count):
    return tuple(sum((F(c)*a**k for a,c in atoms),F()) for k in range(count))

def solve(rows, rhs):
    n = len(rows)
    if len(rhs)!=n or any(len(r)!=n for r in rows):
        raise ValueError("square system")
    aug = [[F(v) for v in r]+[F(y)] for r,y in zip(rows,rhs)]
    for i in range(n):
        pivot = next((j for j in range(i,n) if aug[j][i]),None)
        if pivot is None:
            raise ValueError("singular system; rank/support debt")
        aug[i],aug[pivot] = aug[pivot],aug[i]
        z = aug[i][i]
        aug[i] = [v/z for v in aug[i]]
        for j in range(n):
            if j!=i:
                z = aug[j][i]
                aug[j] = [u-z*v for u,v in zip(aug[j],aug[i])]
    return tuple(r[-1] for r in aug)

def polyval(p,x):
    z=F()
    for v in reversed(p):
        z=z*x+v
    return z

def prony(mu,r,aperture):
    """Recover distinct positive integer offsets inside an explicit finite aperture."""
    if not 0<r<=aperture or len(mu)<2*r:
        raise ValueError("adequate moments and declared rank required")
    p=solve([[mu[i+j] for j in range(r)] for i in range(r)],
            [-mu[i+r] for i in range(r)])+(F(1),)
    roots=tuple(a for a in range(1,aperture+1) if polyval(p,a)==0)
    if len(roots)!=r:
        raise ValueError("support exceeds announced integer aperture or collides")
    c=solve([[a**i for a in roots] for i in range(r)],mu[:r])
    if any(not v for v in c):
        raise ValueError("nonminimal support")
    atoms=tuple(zip(roots,c))
    if moments(atoms,len(mu))!=tuple(mu):
        raise ValueError("holdout moment mismatch")
    return atoms,p

def fit_neutral(samples,r,aperture):
    """Independent rational interpolation: monic degree r, numerator degree <=r-2."""
    if r<2 or len(samples)<2*r-1:
        raise ValueError("rational aperture")
    rows=[];rhs=[]
    for z,y in samples[:2*r-1]:
        z,y=F(z),F(y)
        rows.append([z**j for j in range(r-1)]+[-y*z**j for j in range(r)])
        rhs.append(y*z**r)
    v=solve(rows,rhs)
    p=v[:r-1];d=v[r-1:]+(F(1),)
    roots=tuple(a for a in range(1,aperture+1) if polyval(d,-a)==0)
    if len(roots)!=r:
        raise ValueError("invalid support")
    deriv=tuple(j*d[j] for j in range(1,len(d)))
    out=tuple((a,polyval(p,-a)/polyval(deriv,-a)) for a in roots)
    if any(c==0 for a,c in out) or any(resolvent(out,z)!=y for z,y in samples):
        raise ValueError("rational holdout mismatch")
    return out,p,d

# Exact Gaussian-rational operations, with no floating phase convention.
def gauss_add(x,y):
    return (x[0]+y[0],x[1]+y[1])

def gauss_mul(x,y):
    return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])

def gauss_scale(x,s):
    return (x[0]*s,x[1]*s)

def gauss_inv(x):
    d=x[0]**2+x[1]**2
    if not d:
        raise ZeroDivisionError
    return (x[0]/d,-x[1]/d)

def cayley_zero(a,t):
    u=F(a)*F(t)
    return (-2*u*u/(1+u*u),2*u/(1+u*u))

def emitted_germ(atoms,t):
    out=(F(),F())
    for a,c in atoms:
        out=gauss_add(out,gauss_scale(cayley_zero(a,t),c))
    return out

def germ_resolvent(atoms,t):
    t=F(t)
    if not t:
        raise ValueError("use continuous zero value")
    z=(F(),1/t)
    r=(F(),F())
    for a,c in atoms:
        r=gauss_add(r,gauss_scale(gauss_inv(gauss_add(z,(F(a),F()))),c))
    return gauss_scale(gauss_add(gauss_mul(z,r),(-sum(c for a,c in atoms),F())),2)

def jet(atoms,k):
    if k==0:
        return (F(),F())
    from math import factorial
    m=sum(c*a**k for a,c in atoms)
    return gauss_scale(((1,0),(0,1),(-1,0),(0,-1))[k%4],2*factorial(k)*m)

def emission_projector(weights,d,vec):
    """Polynomial spectral projector of -K^2/4=A^2 on paired real blocks.

    weights are positive distinct native frequencies, vec=(SUCC,FUCC).
    No choice of graph cycle basis or Green orthogonalization is implied.
    """
    if d not in weights or len(set(weights))!=len(weights) or min(weights)<=0:
        raise ValueError("distinct positive marked spectrum")
    def project(v):
        out=tuple(F(x) for x in v)
        for a in weights:
            if a!=d:
                out=tuple(y*F(b*b-a*a,d*d-a*a) for y,b in zip(out,weights))
        return out
    if len(vec)!=2 or any(len(v)!=len(weights) for v in vec):
        raise ValueError("paired basis dimensions")
    return tuple(project(v) for v in vec)

def paired_J(vec):
    s,f=vec
    if len(s)!=len(f):
        raise ValueError("common marked span")
    return (tuple(-v for v in f),tuple(s))

def paired_K(weights,vec):
    if len(vec)!=2 or any(len(v)!=len(weights) for v in vec):
        raise ValueError("paired basis dimensions")
    return paired_J(tuple(tuple(2*a*v for a,v in zip(weights,rail)) for rail in vec))

# Exact unwrapped clock and CRT journal.
def address(n,a,L=12):
    natural(n)
    if not 1<=a<=M or L<=0:
        raise ValueError("address")
    k,r=divmod(n,L)
    return (M*L,k,M*r+a-1)

def recover_address(modulus,k,r):
    if modulus<=0 or modulus%M or not 0<=r<modulus or k<0:
        raise ValueError("marked address")
    n,a=divmod(modulus*k+r,M)
    return n,a+1

def lane_record(n,a,end):
    natural(n);natural(end)
    if n>=end or a not in dict(LANES):
        raise ValueError("event outside endpoint")
    c=dict(LANES)[a]
    age=end-1-n;d=M*n+a
    birth=CRT.crt_fraction(c,d)
    transport=CRT.crt_fraction(c*B**age,d)
    return dict(n=n,endpoint=end,offset=a,coefficient=c,age=age,
                denominator=d,clock_address=address(n,a),birth=birth,
                transport=transport)

def decode_crt(mark):
    two,odd=mark["two"],mark["odd"]
    if (two*odd!=mark["denominator"] or
        not 0<=mark["r2"]<two or not 0<=mark["ro"]<odd):
        raise ValueError("invalid CRT address")
    x=F(mark["deck"])+F(mark["r2"],two)+F(mark["ro"],odd)
    if x!=F(mark["numerator"],mark["denominator"]):
        raise ValueError("integer deck or raw lane mismatch")
    return x

def validate_lane(row):
    n,a,end=row["n"],row["offset"],row["endpoint"]
    if row!=lane_record(n,a,end):
        raise ValueError("source mark mutated")
    if recover_address(*row["clock_address"])!=(n,a):
        raise ValueError("winding lost")
    b=decode_crt(row["birth"]);v=decode_crt(row["transport"])
    if v!=B**row["age"]*b:
        raise ValueError("age mismatch")
    return v

def prefix_journal(end):
    return [lane_record(n,a,end) for n in range(end) for a,c in LANES]

def actual_steps(end):
    u=F();rows=[]
    for n in range(end):
        lanes=tuple(F(c,M*n+a) for a,c in LANES)
        f=sum(lanes,F())
        if f!=DUCK.forcing(n+1):
            raise ValueError("literal Duck mismatch")
        phase=u%1;deck=floor(u);v=B*u+f
        carry=floor(B*phase+f)
        if v!=F(B*deck+carry)+(B*phase+f)%1:
            raise ValueError("integer wrap mismatch")
        rows.append(dict(n=n,raw_before=u,raw_after=v,phase_before=phase,
                         phase_after=v%1,deck_before=deck,deck_after=floor(v),
                         carry=carry,force=f,lanes=lanes,
                        tail=DUCK.tail_interval(n+1,8)))
        u=v
    return rows

# Exact finite unnormalized chronological Gamma, unwrapped shift S.
def coeff(s,j):
    c=F(1)
    for t in range(j):
        c*=F(s+t,t+1)
    return c

def shift(v,j=1):
    return tuple(F() if i<j else v[i-j] for i in range(len(v)))

def gamma(s,q,v):
    q=F(q);s=F(s)
    return tuple(sum((coeff(s,j)*q**j*v[i-j] for j in range(i+1)),F())
                 for i in range(len(v)))

def add(v,w):
    return tuple(a+b for a,b in zip(v,w))

def sub(v,w):
    return tuple(a-b for a,b in zip(v,w))

def scale(v,c):
    return tuple(c*x for x in v)

def A(v,a):
    return tuple((M*n+a)*x for n,x in enumerate(v))

def commutator(s,q,v,a):
    return sub(A(gamma(s,q,v),a),gamma(s,q,A(v,a)))

def commutator_rhs(s,q,v):
    return scale(shift(gamma(s+1,q,v)),M*s*q)

def double_commutator(s,q,v,a):
    return sub(A(commutator(s,q,v,a),a),commutator(s,q,A(v,a),a))

def double_rhs(s,q,v):
    return scale(add(scale(shift(gamma(s+1,q,v)),s*q),
                     scale(shift(gamma(s+2,q,v),2),s*(s+1)*q*q)),M*M)

def bernoulli(x):
    x=F(x)%1
    return x*x-x+F(1,6)

def green_energy(atoms):
    return sum((c*d*bernoulli(F(a-b,M)) for a,c in atoms for b,d in atoms),F())

def twin_enrichment(end=48,gamma_end=16):
    """Actual HG/CG source rows and complement, not an independently sampled pair.

    Clock n is a *declared port frequency* on each P,Q rail, not the raw
    four-pole denominator. Each record retains its rail and full parent marks.
    """
    if not 1<=gamma_end<=end:
        raise ValueError("twin aperture")
    G=source("es_geminae","research/2026-12-25/principia_cyclotomiae_geminae/geminae.py")
    rows,null,births,v,ledger,tags=G.carry_ledger(end)
    ports=[]
    rails={W:[v[0][W]] for W in ("P","Q")}
    for r,tag in zip(ledger,tags):
        n=r["n"]
        for W in ("P","Q"):
            old,new=v[n-1][W],v[n][W]
            force=new-B*old
            marks={p:r["marks"][p][W] for p in (5,11)}
            comp=r["complement"][W]
            recovered=comp+sum((F(marks[p]["charge"],p**r["marks"][p]["depth"]) for p in (5,11)),F())
            if recovered!=new or r["winding"][W]!=floor(new):
                raise ValueError("complement/winding mismatch")
            for p in (5,11):
                mark=marks[p];depth=r["marks"][p]["depth"]
                if (mark["raw"]!=mark["charge"]+p**depth*mark["local_integer_carry"]
                    or mark["force"]!=force):
                    raise ValueError("primary carry mismatch")
            rails[W].append(force)
            ports.append(dict(n=n,rail=W,frequency=n,forward=(old,force),
                              reciprocal=(new,force),winding=r["winding"][W],
                              complement=comp,marks=marks,sector=tag["marks"],
                              emitted_jet=jet(((n,force),),1)))
    parent_gamma=G.marked_gamma(v,F(3,2),gamma_end)
    for row in parent_gamma:
        W=row["rail"]; values=tuple(rails[W][:gamma_end+1])
        if tuple(x["sum"] for x in row["rows"])!=gamma(F(3,2),Q,values):
            raise ValueError("Gamma port mismatch")
        if gamma(F(-3,2),Q,gamma(F(3,2),Q,values))!=values:
            raise ValueError("Gamma inverse mismatch")
    return dict(source_rows=rows,null=null,births=births,vertices=v,ledger=ledger,
                cyclotomic_tags=tags,ports=ports,parent_gamma=parent_gamma)

def marked_convolution(left,right):
    """Formal signed product, not a sampled CUCC pair law.

    Keep the ordered parent marks when like total degrees alias.
    """
    tape=[dict(left_index=i,right_index=j,left=a,right=b,left_weight=c,right_weight=d,
               degree=a+b,weight=c*d)
          for i,(a,c) in enumerate(left) for j,(b,d) in enumerate(right)]
    folded={}
    for row in tape:
        d=row["degree"]
        folded[d]=folded.get(d,F())+row["weight"]
    return tape,tuple(sorted((a,c) for a,c in folded.items() if c))

def convolution_moment(left,right,k):
    from math import comb
    u=moments(left,k+1);v=moments(right,k+1)
    return sum((comb(k,j)*u[j]*v[k-j] for j in range(k+1)),F())
