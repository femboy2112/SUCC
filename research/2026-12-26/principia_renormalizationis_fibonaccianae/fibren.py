"""Fibonacci rank geometry, exact symbolic carry and rational-source obstruction."""
from fractions import Fraction as F
from math import comb, gcd
from pathlib import Path
import importlib.util
import sys

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("fibren_gaussiana",
    HERE.parent/"principia_gaussianae_transportationis/gaussiana.py")
GT=importlib.util.module_from_spec(sp)
sys.modules[sp.name]=GT
sp.loader.exec_module(GT)
PP,LC,DB,GC=GT.PP,GT.LC,GT.DB,GT.GC

def fib(k):
    if type(k) is not int or k<0:raise ValueError("nonnegative index")
    a,b=0,1
    for _ in range(k):a,b=b,a+b
    return a

# Q(phi), phi^2=phi+1. Independent of cyclotomic Q(i,omega).
def qadd(x,y):return (x[0]+y[0],x[1]+y[1])
def qscale(x,k):return (x[0]*k,x[1]*k)
def qmul(x,y):
    a,b=x;c,d=y
    return a*c+b*d,a*d+b*c+b*d
def qpow(x,k):
    if k<0:raise ValueError("nonnegative exponent")
    ans=(1,0)
    while k:
        if k%2:ans=qmul(ans,x)
        x=qmul(x,x);k//=2
    return ans
def qnorm(x):
    a,b=x
    return a*a+a*b-b*b
def qsign(x):
    """Exact sign of a+b*phi; compare (2a+b)+b sqrt(5)."""
    a,b=x;A=2*a+b
    if not b:return (A>0)-(A<0)
    if not A:return (b>0)-(b<0)
    if (A>0)==(b>0):return (A>0)-(A<0)
    d=A*A-5*b*b
    return ((d>0)-(d<0))*((A>0)-(A<0))

def budget(k):
    if k<1:raise ValueError("positive index")
    return fib(k),fib(k+1)

def coordinates(n,V,k):
    """Consecutive Fibonacci basis, exact integral signed coefficients."""
    a,b=budget(k);c,d=budget(k+1)
    det=a*d-b*c
    assert det==(-1)**(k+1)
    u=(d*n-c*V)//det;v=(a*V-b*n)//det
    assert (u*a+v*c,u*b+v*d)==(n,V)
    D=b*n-a*V
    assert D==-v*det
    # D = F_k(phi*n-V)+(1-phi)^k*n.
    assert qadd(qscale((-V,n),a),qscale(qpow((1,-1),k),n))==(D,0)
    norm=V*V-V*n-n*n
    assert norm==qnorm((V,-n))
    return dict(u=u,v=v,D=D,next_D=d*n-c*V,det=det,norm=norm)

def contraction(m,n,V):
    if type(m) is not int or m<1 or not 0<=n<=V:
        raise ValueError("positive floor and valuation budget")
    return F(3,2)**n*F(m+1,2*m+1)**(V-n)

def minimum_floor(n,V):
    """Least integer floor m>=1 at which the uniform GT factor is <1."""
    if not 0<n<=V:raise ValueError("nonempty valuation budget")
    if 2**V<=3**n:return None
    lo,hi=0,1
    while contraction(hi,n,V)>=1:lo,hi=hi,hi*2
    while hi-lo>1:
        m=(hi+lo)//2
        if contraction(m,n,V)<1:hi=m
        else:lo=m
    assert contraction(hi,n,V)<1
    assert hi==1 or contraction(hi-1,n,V)>=1
    return hi

def farey(m,cap):
    """Exact Stern-Brocot bracket, best upper contracting slope at denominator cap."""
    if m<2 or cap<1:raise ValueError("floor>=2, positive denominator bound")
    lo=(1,1);hi=(1,2) # pairs (n,V), not (V,n)
    trail=[]
    assert contraction(m,*lo)>=1>contraction(m,*hi)
    while lo[0]+hi[0]<=cap:
        a=(lo[0]+hi[0],lo[1]+hi[1]);val=contraction(m,*a)
        passes=val<1
        trail.append((a,passes))
        if passes:hi=a
        else:lo=a
        assert lo[0]*hi[1]-hi[0]*lo[1]==1
    return dict(lower=lo,upper=hi,trail=trail,
                lower_factor=contraction(m,*lo),upper_factor=contraction(m,*hi))

def oily_floor():
    # 55/34 < phi < 34/21, comparisons in Q(phi).
    assert qsign((-55,34))>0 and qsign((34,-21))>0
    upper12=contraction(12,21,34)
    lower13=contraction(13,34,55)
    assert upper12>1>lower13
    return dict(floor=13,upper12=upper12,lower13=lower13,
                bracket=((34,55),(21,34)))

def block_tape(K):
    """w1=(1), w2=(2); chronological w_(k+1)=w_k w_(k-1)."""
    if type(K) is not int or K<1:raise ValueError("positive count")
    labels=[(1,)];marks=[GT.Mark.step(1)]
    if K>=2:labels.append((2,));marks.append(GT.Mark.step(2))
    for k in range(3,K+1):
        labels.append(labels[-1]+labels[-2])
        marks.append(marks[-1].then(marks[-2]))
    records=[]
    for k,(w,m) in enumerate(zip(labels,marks),1):
        assert (m.n,m.V)==budget(k) and GT.decode(m)==w
        a=GT.address(m);r=GT.ramified(m)
        assert a["word"].labels==w
        x,y=a["x"],a["y"]
        assert m.on(x)==y and a["word"].replay(0)==a["W"]
        if k>=3:
            p=marks[k-2];t=marks[k-3]
            assert m.C==t.H*p.C+p.P*t.C
            assert F(m.C,m.P)==F(t.H,t.P)*F(p.C,p.P)+F(t.C,t.P)
        records.append(dict(k=k,word=w,mark=m,address=a,lift=r,
                            minimum_floor=minimum_floor(m.n,m.V),
                            c=F(m.C,m.P),u=F(m.C,m.H)))
    return records

def prefix_bound(labels):
    """Exact checks for prefixes of a known Fibonacci block; not generic-word guarantee."""
    w=tuple(labels);V=0;m=GT.Mark();out=[]
    for i,a in enumerate(w,1):
        V+=a;m=m.then(GT.Mark.step(a))
        e=(V,-i) # V-phi*i
        assert qsign(qadd(e,(1,0)))>0 # e>-1
        assert qsign(qadd((-1,1),qscale(e,-1)))>0 # e<phi-1
        c=F(m.C,m.P)
        assert c<F(842,13)
        out.append(dict(n=i,V=V,e=e,c=c))
    return out

def addresses(tape):
    """Nested binary cylinders; preserve and verify actual old address restrictions."""
    out=[];prev=None
    for r in tape:
        # w1 is not a prefix of w2; the limit starts at w2.
        if r["k"]==1:continue
        m=r["mark"];x=r["address"]["x"]
        if prev is not None:
            p,z=prev
            assert (x-z)%(2*p.P)==0
        out.append(dict(k=r["k"],P=m.P,H=m.H,C=m.C,x=x,
                        y=r["address"]["y"],modulus=2*m.P))
        prev=m,x
    return out

def fib_kernel(s,q,n):
    """(1-qS-q^2 S^2)^(-s), independently factor in Q(phi)."""
    s,q=F(s),F(q)
    c=GC.coefficients(s,n)
    # Expansion in the nilpotent polynomial qS+q^2 S^2.
    a=[q**r*sum((c[j]*comb(j,r-j) for j in range((r+1)//2,r+1)),F()) for r in range(n)]
    # Independently convolve native Gamma coefficients at conjugate roots.
    l=[qscale(qpow((0,1),i),c[i]*q**i) for i in range(n)]
    r=[qscale(qpow((1,-1),i),c[i]*q**i) for i in range(n)]
    for i in range(n):
        z=(F(),F())
        for j in range(i+1):z=qadd(z,qmul(l[j],r[i-j]))
        assert z==(a[i],0)
    return a

def fib_gamma(s,q,v):
    if not v:raise ValueError("nonempty finite tape")
    a=fib_kernel(s,q,len(v))
    return [sum((a[j]*v[i-j] for j in range(i+1)),F()) for i in range(len(v))]

def block_gamma(tape,s=F(1,2),q=F(1,3)):
    """Native GC plus Fibonacci-index operator; raw carry impulses preserved."""
    q=F(q)
    if q==0:raise ValueError("nonzero discount")
    raw={
        "n":[r["mark"].n for r in tape],
        "V":[r["mark"].V for r in tape],
        "C":[r["mark"].C for r in tape],
        "c":[r["c"] for r in tape],
        "u":[r["u"] for r in tape],
        "D55":[55*r["mark"].n-34*r["mark"].V for r in tape],
        "phase_unwrapped":[3*r["mark"].V+2*r["mark"].n for r in tape]}
    for key in ("g","e","cross","direct"):
        for j in range(4):raw[key+str(j)]=[r["lift"][key][j] for r in tape]
    ordinary={k:GC.apply(s,q,v) for k,v in raw.items()}
    assert all(GC.apply(-F(s),q,z)==raw[k] for k,z in ordinary.items())
    signals={k:[F(x)*q**i for i,x in enumerate(v)] for k,v in raw.items()}
    impulses={k:[z-q*(v[i-1] if i else 0)-q*q*(v[i-2] if i>=2 else 0)
                 for i,z in enumerate(v)] for k,v in signals.items()}
    for k in ("n","V","D55","phase_unwrapped"):
        assert all(a==0 for a in impulses[k][2:])
    for i in range(2,len(tape)):
        p=tape[i-1]["mark"];t=tape[i-2]["mark"]
        assert impulses["C"][i]==q**i*((t.H-1)*p.C+(p.P-1)*t.C)
        assert impulses["c"][i]==q**i*(F(t.H,t.P)-1)*tape[i-1]["c"]
        assert impulses["u"][i]==q**i*(F(p.P,p.H)-1)*tape[i-2]["u"]
    # Use the same exact kernel for every lane; independent forcing checks above.
    a=fib_kernel(1,q,len(tape));b=fib_kernel(s,q,len(tape));inv=fib_kernel(-F(s),q,len(tape))
    def apply(ker,v):
        return [sum((ker[j]*v[i-j] for j in range(i+1)),F()) for i in range(len(v))]
    assert all(apply(a,v)==signals[k] for k,v in impulses.items())
    out={k:apply(b,v) for k,v in signals.items()}
    assert all(apply(inv,z)==signals[k] for k,z in out.items())
    return dict(raw=raw,ordinary=ordinary,signals=signals,impulses=impulses,filtered=out)

def native_ports(tape,source):
    out=[]
    for row in tape:
        m=row["mark"]
        _,bound=GT.extremes(m.V,m.n)
        q=81
        # Use complete native source when possible; otherwise fixed 3^4 plus
        # adequate explicit binary aperture (a cofinal word-specific port costs more).
        if m.n<=4:
            p=GT.native_port(m,source)
        else:
            p=DB.masked_seam(m.C,bound,source,q,(2*bound).bit_length()+1)
        assert p["decoded"]==m.C
        d=m.C-(m.P-m.H)
        p2=DB.masked_seam(d,abs(d),source,q,(2*abs(d)).bit_length()+1)
        assert p2["decoded"]==d
        out.append(dict(k=row["k"],carry=p,root_defect=p2))
    return out

def phase_period(mod=24):
    if mod<2:raise ValueError("modulus")
    a,b=0,1;seen=[]
    while (a,b) not in seen:
        seen.append((a,b));a,b=b,(a+b)%mod
    assert (a,b)==(0,1)
    return len(seen),seen

def rank_coercivity(labels,m=13):
    """55 n - 34 V gate, exact conditional upper 34th power at floor >=13."""
    if m<13:raise ValueError("floor >=13")
    labels=tuple(labels)
    if any(type(a) is not int or a<1 for a in labels):raise ValueError("positive valuations")
    n=len(labels);V=sum(labels);E=55*n-34*V
    r=F(7**21,2**13*3**29)
    assert r==contraction(13,34,55)<1
    U=r**n*F(27,14)**E
    assert U==contraction(13,n,V)**34
    return dict(n=n,V=V,E=E,base=r,upper_34=U)


def limit_bracket(tape,k):
    """Parity subsequence c_(k+2j): positive increments and rational tail cap."""
    if k<6 or len(tape)<k:raise ValueError("need k>=6 block and preceding block")
    r=tape[k-1];p=tape[k-2]
    h=F(r["mark"].H,r["mark"].P);hp=F(p["mark"].H,p["mark"].P)
    assert 0<h<=hp<1
    # For j>=k, h_(j+1)/h_j=h_(j-1)<=hp. Bound all j, not just one parity.
    return r["c"],r["c"]+F(842,13)*h/(1-hp)

def bipolar_limits(tape):
    even=limit_bracket(tape,14);odd=limit_bracket(tape,15)
    assert F(79,5)<even[0]<=even[1]<F(791,50)
    assert F(321,20)<odd[0]<=odd[1]<F(803,50)
    assert even[1]<odd[0]
    return dict(even=even,odd=odd,
                display_even=(F(79,5),F(791,50)),
                display_odd=(F(321,20),F(803,50)))

def conditional_gate(m,rank,labels):
    """Exact uniform rational rank gate at any contracting bracket p/q.
    rank=(q,p), debt=p*n-q*V. This does not prove the debt bounded.
    """
    q,p=rank;a=tuple(labels)
    if not 0<q<=p or not all(type(k) is int and k>=1 for k in a):
        raise ValueError("positive rank and legal labels")
    base=contraction(m,q,p)
    if base>=1:raise ValueError("rank does not contract")
    n,V=len(a),sum(a);D=p*n-q*V
    U=base**n*F(2*m+1,m+1)**D
    assert U==contraction(m,n,V)**q
    return dict(n=n,V=V,D=D,rank=rank,base=base,power=q,upper=U)


def rational_horizon(p,d):
    """Coarse constructive bound: no fixed rational p/d can match this many
    initial infinite Fibonacci letters (odd numerator/denominator, d>0).
    """
    if type(p) is not int or type(d) is not int or not p%2 or d<1 or not d%2:
        raise ValueError("odd rational 2-adic unit")
    K=2*(2*abs(p)+842*d//13)+1
    return dict(lattice_points=K,impossible_prefix=K+5*K*K)

def rational_replay(p,d,labels):
    """Literal integer numerator replay with a fixed odd denominator.
    Returns first incompatible valuation or exact endpoint, without a stop oracle.
    """
    if type(p) is not int or type(d) is not int or not p%2 or d<1 or not d%2:
        raise ValueError("odd rational 2-adic unit")
    raw=[p]
    for i,a in enumerate(labels):
        t=3*p+d
        if not t:return dict(matched=i,reason="zero numerator",numerators=raw)
        v=GT.v2(abs(t))
        if v!=a:return dict(matched=i,reason="valuation mismatch",numerators=raw)
        p=t//(2**a);raw.append(p)
    return dict(matched=len(raw)-1,reason="full prefix",numerators=raw)
