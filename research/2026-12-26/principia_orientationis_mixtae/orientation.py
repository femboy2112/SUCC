"""Mixed orientation observability, signed commutator debt gates, exact finite bounds.

No finite residue, probabilistic estimate or conditional gate is a universal
stopping theorem. All signed local kicks and original chronological marks remain.
"""
from fractions import Fraction as Q
from pathlib import Path
from math import comb
from itertools import product
import importlib.util
import sys

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("orientation_reciprocal",HERE.parent/"principia_reciprocitatis_talismanis/reciprocal.py")
RT=importlib.util.module_from_spec(spec);sys.modules[spec.name]=RT;spec.loader.exec_module(RT)
GT,FR,GC,DT=RT.GT,RT.FR,RT.GC,RT.DT
BASE=FR.contraction(13,34,55)
RATIO=Q(27,14)

def legendre(x,p):
    r=x%p
    return 0 if not r else (1 if pow(r,(p-1)//2,p)==1 else -1)

def prime_report(p,r,d):
    """Exact Ramanujan sum and coefficient of the oriented prime Gauss sum."""
    if p not in (11,13) or type(r) is not int or r<1:raise ValueError("prime and positive depth")
    m=p**r;b=m//p
    return m*(d%m==0)-b*(d%b==0), b*legendre(d//b,p) if d%b==0 else 0

def mixed_report(d,r=1,s=1):
    """Both ordinary mixed energies and antisymmetric trace coefficient.
    Coefficient is relative to tau_11*tau_13, declared primitive roots.
    """
    a,u=prime_report(11,r,d);b,v=prime_report(13,s,d)
    size=10*11**(r-1)*12*13**(s-1)
    return dict(energy_plus=size-a*b,energy_minus=size-a*b,oriented=u*v)

def reduce_prime(poly,p,r):
    """Z[z]/Phi_(p^r); reduce integer coefficient vector independently."""
    m=p**r;k=m//p;degree=m-k
    a=[0]*max(m,len(poly))
    for i,v in enumerate(poly):a[i%m]+=v
    # Phi_(p^r)(z)=1+z^k+...+z^((p-1)k).
    for j in range(m-1,degree-1,-1):
        c=a[j]
        for l in range(p):a[j-degree+l*k]-=c
    return tuple(a[:degree])

def prime_direct(p,r,d):
    m=p**r;b=m//p
    raw=[0]*m;weighted=[0]*m
    for k in range(m):
        if k%p:
            raw[k*d%m]+=1;weighted[k*d%m]+=legendre(k,p)
    R,W=prime_report(p,r,d)
    expected=[0]*m
    for k in range(1,p):expected[k*b]=W*legendre(k,p)
    assert reduce_prime(raw,p,r)==reduce_prime([R],p,r)
    assert reduce_prime(weighted,p,r)==reduce_prime(expected,p,r)
    return R,W

def gauss_square(p):
    a=[0]*p
    for i,j in product(range(1,p),repeat=2):a[(i+j)%p]+=legendre(i,p)*legendre(j,p)
    z=reduce_prime(a,p,1)
    assert z==reduce_prime([legendre(-1,p)*p],p,1)
    return z[0]

def tensor_reduce(v):
    """Independent reduction via Phi_11 and Phi_13, product basis 10*12."""
    a=[[0]*13 for _ in range(11)]
    for (i,j),c in v.items():a[i%11][j%13]+=c
    for j in range(13):
        v=a[10][j]
        for i in range(10):a[i][j]-=v
    for i in range(10):
        v=a[i][12]
        for j in range(12):a[i][j]-=v
    return tuple(a[i][j] for i in range(10) for j in range(12))

def direct_energy(d,sign):
    v={(0,0):120}
    for a,b in product(range(1,11),range(1,13)):
        if legendre(a,11)*legendre(b,13)==sign:
            for e in ((a*d%11,b*d%13),(-a*d%11,-b*d%13)):
                v[e]=v.get(e,0)-1
    return tensor_reduce(v)

def kick(a):
    if type(a) is not int or a<1:raise ValueError("positive exact valuation")
    m=GT.Mark.step(a);root=GT.Mark.step(2)
    P=2**a;K=4-P;t=Q(K,4*P);d=4*t
    assert RT.comm(RT.aff(m,None),RT.aff(root,None))==(1,t)
    assert (1+d)==Q(4,P)
    debt=55-34*a
    # Concave dyadic chord majorants, upper bounds on log2(1+d).
    b=Q(1) if a==1 else (Q(0) if a==2 else Q(-1,2))
    ell=d+min(d,0)
    u1=34*b-13;u2=55-34*min(a,3)
    assert debt<=34*ell-13<=34*d-13<=u1
    assert debt<=u2<=u1
    assert Q(1,2)**a==1/m.P
    return dict(a=a,P=P,K=K,t=t,d=d,b=b,debt=debt,u1=int(u1),u2=u2,
                phase=RT.phase_record(m),mixed=mixed_report(K))

def mixed_index(value,bound,r,s,row):
    """Unsummed oriented primitive (1,1) phase, exact signed lift from source."""
    q1,q2=11**r,13**s;M=q1*q2
    if r<1 or s<1 or bound<abs(value) or M<=2*bound or row[2]%M:
        raise ValueError("missing conductor or insufficient signed aperture")
    a=FR.DB.TC.SK.CT.masked_ternary(row[1],value,q1)
    b=FR.DB.TC.SK.CT.masked_ternary(row[1],value,q2)
    index=(a*q2+b*q1)%M
    decoded=FR.DB.CC.signed_decode(index*pow(q1+q2,-1,M)%M,M,bound)
    assert decoded==RT.odd_decode(value,bound,r,s,row)==value
    return dict(index=index,M=M,residues=(a,b),decoded=decoded)

def kick_port(a,row):
    z=kick(a);K=z["K"];bound=abs(K)
    # Hybrid cofinal aperture at the genuinely inherited 81*143 conductor.
    rr=FR.DB.masked_seam(K,bound,row,81*143,(2*bound).bit_length()+1)
    assert rr["decoded"]==K and rr["odd"]%143==K%143
    # Read the full power, not a periodic phase label.
    P=4-rr["decoded"]
    assert P==z["P"] and P.bit_count()==1
    return dict(K=rr["decoded"],P=P,a=P.bit_length()-1,modulus=rr["modulus"])

def integer_alias(a=1,r=1,s=1):
    # Fixed-depth alias preserving CA signed lift (period 8).
    M=11**r*13**s;period=8*10*11**(r-1)*12*13**(s-1)
    b=a+period
    assert pow(2,a,M)==pow(2,b,M)
    assert RT.CA.lift((a,))==RT.CA.lift((b,))
    assert RT.aff(GT.Mark.step(a),M)==RT.aff(GT.Mark.step(b),M)
    return a,b

def perm_commutator(a):
    """Actual color permutations in inherited 13-pair matter module."""
    m=GT.Mark.step(a);root=GT.Mark.step(2)
    A=[RT.aff(m,13)[0]*x%13+RT.aff(m,13)[1] for x in range(13)]
    A=[x%13 for x in A]
    B=[(RT.aff(root,13)[0]*x+RT.aff(root,13)[1])%13 for x in range(13)]
    ai=[A.index(x) for x in range(13)];bi=[B.index(x) for x in range(13)]
    out=[A[B[ai[bi[x]]]] for x in range(13)]
    t=kick(a)["t"];translation=t.numerator*pow(t.denominator,-1,13)%13
    assert out==[(x+translation)%13 for x in range(13)]
    for x in range(13):
        assert RT.perm_state(m,((2*x,1),))==((2*A[x],1),)
    return out

def prefix_history(x,n):
    if type(x) is not int or x<1 or not x%2 or n<1:raise ValueError("positive odd seed and positive budget")
    w,states=DT.signed_trace(x,n);m=GT.mark(w);ad=GT.address(m)
    q,rem=divmod((x-1)//2-ad["U"],m.P)
    assert rem==0 and q>=0
    event=DT.event(w,q);assert event.states==states
    ms=[GT.Mark()];rows=[]
    for a,y in zip(w,states[1:]):
        z=kick(a);ms.append(ms[-1].then(GT.Mark.step(a)))
        assert ms[-1].P*y==ms[-1].H*x+ms[-1].C
        rows.append(z)
    E=sum(z["debt"] for z in rows);U1=sum(z["u1"] for z in rows);U2=sum(z["u2"] for z in rows)
    assert E==55*n-34*m.V and E<=U2<=U1
    above=all(y>=13 for y in states[1:])
    u=BASE**n*RATIO**U2
    if above:assert Q(states[-1]+1,x+1)**34<=BASE**n*RATIO**E<=u
    descent=any(y<x or y==1 for y in states)
    certificate= x>=13 and u<1
    if certificate:assert descent
    core_certificate=x>=13 and u<Q(14,x+1)**34
    if core_certificate:assert not above
    return dict(event=event,word=w,states=states,marks=ms,kicks=rows,E=E,U1=U1,U2=U2,
                above=above,upper34=u,certificate=certificate,core_certificate=core_certificate,descent=descent)

def gamma(history,s=Q(3,2),rho=Q(2,7)):
    """Preserve complete raw lane and order; never apply sign test after erasure."""
    rows=history["kicks"];ms=history["marks"];xs=history["states"]
    raw={k:[r[k] for r in rows] for k in ("K","P","d","debt","u1","u2")}
    raw.update(C=[m.C for m in ms[1:]],V=[m.V for m in ms[1:]],x=list(xs[1:]),
               F0=[m.F0 for m in ms[1:]],
               L=[3*m.V+2*m.n for m in ms[1:]],L1=[5*m.V+3*m.n for m in ms[1:]])
    filt={k:GC.apply(s,rho,v) for k,v in raw.items()}
    assert all(GC.apply(-s,rho,v)==raw[k] for k,v in filt.items())
    E=GC.apply(1,Q(1),raw["debt"]);U=GC.apply(1,Q(1),raw["u2"])
    assert E[-1]==history["E"] and U[-1]==history["U2"]
    assert all(e<=u for e,u in zip(E,U))
    if s>0 and rho>=0:assert all(e<=u for e,u in zip(filt["debt"],filt["u2"]))
    return dict(raw=raw,filtered=filt,E=E,U=U)

def concentration():
    # Exact rational Chernoff certificates; no floating inequality.
    t=Q(4097,4096);weak=t**21/2+t**-13/4+t**-30/4
    u=Q(503,500);strong=u**21/2+u**-13/4+u**-47/4
    assert weak<1 and strong<Q(987,1000)
    return dict(weak=weak,strong=strong,weak_mean=Q(-1,4),strong_mean=Q(-9,2),
                strong_cap=Q(987,1000),tail_cap=Q(81,128))

def finite_window_bound(n,D):
    if type(n) is not int or type(D) is not int or n<1 or D<0:raise ValueError("finite positive turns and nonnegative bits")
    c=concentration()
    tail=Q(sum(comb(D,j) for j in range(min(n,D+1))),2**D)
    return min(Q(1),c["strong"]**n+tail)

def all_ones(n):
    if n<3:raise ValueError("above-core adversary needs n>=3")
    x=2**(n+1)-1;h=prefix_history(x,n)
    assert h["word"]==(1,)*n and h["above"] and h["E"]==21*n
    assert h["states"][-1]==2*3**n-1
    return h

def geometric_class_distribution(n):
    """Integer weights under exact PP cylinder law on the 3 clipped classes."""
    hist={0:1}
    for _ in range(n):
        nxt={}
        for d,w in hist.items():
            for k,z in ((21,2),(-13,1),(-47,1)):
                nxt[d+k]=nxt.get(d+k,0)+w*z
        hist=nxt
    assert sum(hist.values())==4**n
    return hist

def bounded_cylinder_counts(n,D):
    """Counts of D-bit odd-index residues with V<=D, keyed by U2.

    Authentic PP cylinders have mass 2^-V; class DP counts words, not seeds.
    """
    states={(0,0):1}
    for _ in range(n):
        nxt={}
        for (v,d),count in states.items():
            for a in range(1,D-v+1):
                k=(v+a,d+55-34*min(a,3))
                nxt[k]=nxt.get(k,0)+count
        states=nxt
    hist={}
    for (v,d),count in states.items():hist[d]=hist.get(d,0)+count*2**(D-v)
    assert 2**D-sum(hist.values())==sum(comb(D,j) for j in range(min(n,D+1)))
    return hist

def core_budget():
    out={}
    for x in (1,3,5,7,9,11):
        _,states=DT.signed_trace(x,20)
        out[x]=states.index(1)
    return out
