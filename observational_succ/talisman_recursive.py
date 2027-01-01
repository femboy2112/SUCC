"""Weighted rational shift quotient and native dual-clock dephasing.

E f(n)=f(n+1). Poles are labelled -(alpha+j), 0<alpha<=1,
integer j, order m. Gamma uses E-16 on the raw chronology, while
the tail equation is (16-E)t=r. Neither quotient is a Weyl theorem.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from math import lcm, factorial
from functools import lru_cache

from observational_succ.talisman_realization import lanes,newton_tail,beta_unit
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_existential import origin_ledger
from observational_succ.duck_bbp import pi_interval

BBP=tuple(map(F,(4,0,0,-2,-1,-1)))
D_POLY=(F(1),)+(F(0),)*7+(F(-1,16),)


def clean(d):
    return {k:F(v) for k,v in d.items() if v}


def atoms(coeffs):
    """Exact partial fractions of the integer monomial functional."""
    return clean({(F(a%8+1,8),a//8,1):F(c)/8 for a,c in enumerate(coeffs)})


def transformed(A,poly):
    out=defaultdict(F)
    for (alpha,j,m),v in A.items():
        for h,c in poly.items():out[alpha,j+h,m]+=v*c
    return clean(out)


def signature(A,h=1):
    """Weighted discrete residue modulo 16^h-E^h.

    One residue per pole order and translation orbit, representative
    -(alpha+r), 0<=r<h. Negative integer shifts are supported.
    """
    if h<1:raise ValueError("positive block")
    out=defaultdict(F)
    for (alpha,j,m),v in A.items():
        if not 0<alpha<=1 or m<1:raise ValueError("canonical pole mark")
        r=j%h
        out[alpha,r,m]+=v*F(16)**(j-r)
    return clean(out)


def coboundary(A,h=1):
    """Construct the unique proper rational primitive iff signature=0."""
    if signature(A,h):raise ValueError("nonzero weighted residue")
    groups=defaultdict(dict)
    for (alpha,j,m),v in A.items():
        groups[alpha,j%h,m][j]=v
    out={};rho=16**h
    for (alpha,r,m),seq in groups.items():
        z=F(0)
        for j in range(min(seq),max(seq)+1,h):
            z=(seq.get(j,F(0))+z)/rho
            if z:out[alpha,j,m]=z
        assert z==0
    assert transformed(out,{0:rho,h:-1})==clean(A)
    return out


def shift_eval(poly,rho=16):
    return sum((F(c)*F(rho)**h for h,c in poly.items()),F(0))


def shift_product(a,b):
    out=defaultdict(F)
    for i,x in a.items():
        for j,y in b.items():out[i+j]+=x*y
    return clean(out)


def pascal(lags):
    lags=tuple(lags);p={0:F(1)};corners=[(0,1)]
    for h in lags:
        if type(h)!=int or h<1:raise ValueError("positive lags")
        p=shift_product(p,{0:1,h:-1})
        corners=corners+[(j+h,-s) for j,s in corners]
    check=defaultdict(F)
    for j,s in corners:check[j]+=s
    assert clean(check)==p
    return p,tuple(corners)


def block_filter(h):
    if h<1:raise ValueError("positive block")
    return {j:F(16**(h-1-j)) for j in range(h)}


def gamma_quotient(poly):
    """F(E)-F(16)=(E-16)Q(E), exact finite polynomial."""
    if any(type(j)!=int or j<0 for j in poly):raise ValueError("causal filter")
    q=defaultdict(F)
    for h,c in poly.items():
        for j in range(h):q[j]+=c*16**(h-1-j)
    out=clean(q)
    lhs=defaultdict(F,poly);lhs[0]-=shift_eval(poly)
    assert shift_product(out,{1:1,0:-16})==clean(lhs)
    return out


def harmonic_seam(N,coeffs=BBP):
    """Exact H_N common term, lane correction and limiting error budget."""
    if N<1:raise ValueError("positive chronological cut")
    H=sum((F(1,n) for n in range(1,N+1)),F(0))
    rows=[]
    for a,c in enumerate(coeffs):
        c=F(c)
        if not c:continue
        beta=F(a+1,8);amp=c/8
        val=sum((c/F(8*n+a+1) for n in range(N)),F(0))
        correction=sum((amp*(1/(n+beta)-F(1,n+1)) for n in range(N)),F(0))
        m=min(beta,F(1));bound=abs(amp*(1-beta))*(1/(N+m)**2+1/(N+m))
        assert val==amp*H+correction
        rows.append((a,c,beta,val,amp*H,correction,bound))
    common=sum((row[4] for row in rows),F(0))
    return H,tuple(rows),common,sum((row[3] for row in rows),F(0)),sum((row[6] for row in rows),F(0))


def poly_mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return tuple(out)


def poly_add(a,b):
    out=[F(0)]*max(len(a),len(b))
    for i,x in enumerate(a):out[i]+=x
    for i,x in enumerate(b):out[i]+=x
    while len(out)>1 and not out[-1]:out.pop()
    return tuple(out)


def scale(a,s):
    return tuple(s*x for x in a)


def rational_null_control():
    """Genuine non-telescoping positive moment functional of rational value 4.

    D=1-x^8/16. N/D=Q1'/Q1-Q2'/Q2, whose integral is exactly zero.
    R=N-2(2x-1)D has integral R/D zero AND vanishes at x=1.
    P=8(1-x)D+R/2 obeys 4(1-x)<=P<=15(1-x).
    """
    q1=tuple(map(F,(2,-2,1)));q2=tuple(map(F,(2,0,-1)))
    dq1=tuple(map(F,(-2,2)));dq2=tuple(map(F,(0,-2)))
    N=(F(-1),F(1),F(1,2),F(1),F(1,4),F(1,4),F(-1,8))
    assert poly_add(poly_mul(N,poly_mul(q1,q2)),())==poly_add(poly_mul(D_POLY,poly_add(poly_mul(dq1,q2),scale(poly_mul(dq2,q1),-1))),())
    assert sum(q1)/q1[0]==sum(q2)/q2[0]==F(1,2)
    R=poly_add(N,poly_mul(D_POLY,(F(2),F(-4))))
    V=(F(1),F(-2),F(-3,2),F(-1,2),F(-1,4),F(0),F(-1,8),F(-1,8),F(-1,4))
    assert poly_mul(V,(1,-1))==R
    bound=sum(map(abs,V))/2
    assert F(15,2)-bound>=4 and 8+bound<=15
    P=poly_add(scale(poly_mul(D_POLY,(1,-1)),8),scale(R,F(1,2)))
    assert signature(atoms(P))==signature(atoms(scale(N,F(1,2))))
    return P,N,R,V,(F(15,2)-bound,8+bound)


def polynomial_force(coeffs,n):
    if n<0:raise ValueError("nonnegative clock")
    return sum((F(c,8*n+a+1) if isinstance(c,int) else F(c)/(8*n+a+1)
                for a,c in enumerate(coeffs)),F(0))


def null_control_tape(N):
    P,*_=rational_null_control();U=F(0);rows=[]
    for n in range(N):
        Y=F(16**n,4);t=Y-U;r=polynomial_force(P,n)
        assert beta_unit(n,1)/4<=t<=beta_unit(n,1)
        rows.append((n,U,t,Y,r));U=16*U+r
    return tuple(rows)


@dataclass(frozen=True)
class NativeFilter:
    clock:int
    polynomial:tuple
    multiplier:int
    quotient:tuple
    terms:tuple
    exact:int
    origin_state:int
    signed_forces:tuple
    force:int
    winding:int
    complement:int
    primary:int
    ports:tuple
    tail_terms:tuple
    tail_interval:tuple
    tail_gamma_interval:tuple


def native_filter(o,n,poly,*,scaled=None,K=2):
    """Same full integer states, exact Gamma division and tail-side enclosure."""
    vals=source_states(o) if scaled is None else tuple(scaled)
    if len(vals)!=o.N or not poly or any(type(j)!=int or j<0 or F(c).denominator!=1 for j,c in poly.items()):
        raise ValueError("integer paid filter")
    if not o.start<=n<=o.end-max(poly):raise ValueError("outside paid overlap")
    for i in range(n,n+max(poly)+1):
        if (vals[i-o.start]-o.scaled[i])%o.Q:raise ValueError("changed bank")
        if i>n and vals[i-o.start]-16*vals[i-o.start-1]!=o.D*o.force(i):raise ValueError("changed paid recurrence")
    q=gamma_quotient(poly);f=shift_eval(poly);assert f.denominator==1
    f=int(f);z=vals[n-o.start]
    terms=tuple((j,int(c),vals[n+j-o.start]) for j,c in sorted(poly.items()))
    direct=sum(c*v for _,c,v in terms)
    marks=tuple((j,c,lanes(n+j),tuple(c*w*o.D for w in lanes(n+j))) for j,c in sorted(q.items()))
    # Individual lane denominators need not divide D; net force does.
    force=sum((sum(row[3]) for row in marks),F(0))
    assert force.denominator==1
    force=int(force)
    if direct!=f*z+force:raise ValueError("changed paid recurrence")
    assert force%o.Q==0
    J,rem=divmod(direct,o.D);C,B=divmod(rem,o.Q)
    assert direct==(J*o.L+C)*o.Q+B
    ports=[]
    for p in o.ports:
        a=z%p.p;b=direct%p.p;c=f%p.p
        assert z%p.p==o.scaled[n]%p.p and a!=0
        assert b==c*a%p.p and (b==0)==(c==0)
        ports.append((p.p,p.order,a,b,c,p.label(n)))
    tail=[];lo=hi=F(0)
    for j,c,_ in terms:
        t=newton_tail(n+j,K)
        a,b=sorted((c*t.low,c*t.high));lo+=a;hi+=b
        tail.append((j,c,t))
    t0=newton_tail(n,K)
    l2,h2=sorted((f*t0.low,f*t0.high));l2-=F(force,o.D);h2-=F(force,o.D)
    assert max(lo,l2)<=min(hi,h2)
    return NativeFilter(n,tuple(sorted(poly.items())),f,tuple(sorted(q.items())),terms,direct,z,marks,
                        force,J,C,B,tuple(ports),tuple(tail),(lo,hi),(l2,h2))


def phase_split(o,z,k):
    """Actual real character is selected primary times selected complement."""
    if type(k)!=int:raise ValueError("integer character")
    a=k*pow(o.L,-1,o.Q)%o.Q;b=k*pow(o.Q,-1,o.L)%o.L
    x=F(a*z,o.Q)%1;y=F(b*z,o.L)%1;full=F(k*z,o.D)%1
    assert (x+y)%1==full
    return a,b,x,y,full


def clock_period(o,multiplier):
    active=tuple(p for p in o.ports if multiplier%p.p)
    period=lcm(*(p.order for p in active)) if active else 1
    return active,period


def collision_bound(N,period):
    if N<1 or period<1:raise ValueError("positive clock extent")
    q=(N-1)//period
    return F(N+2*q*N-period*q*(q+1),N*N)


def dual_certificate(o,poly,*,scaled=None,limit=None,k=1):
    """Exact primary-dual average and complementary-weight root polynomial.

    The same twist s is averaged over the ENTIRE bank, not small selected k.
    For multi-lag filter, retain actual integer filtered states and CRT.
    """
    vals=source_states(o) if scaled is None else tuple(scaled)
    if len(vals)!=o.N or not poly or any(type(j)!=int or j<0 or F(c).denominator!=1 for j,c in poly.items()):raise ValueError("native tape")
    if any((z-o.scaled[n])%o.Q for n,z in enumerate(vals,o.start)):raise ValueError("changed bank")
    if any(vals[i+1]-16*vals[i]!=o.D*o.force(o.start+i+1) for i in range(o.N-1)):raise ValueError("changed paid recurrence")
    f=shift_eval(poly)
    if f.denominator!=1:raise ValueError("integer multiplier")
    f=int(f);N=o.N-max(poly)
    if limit is not None:N=min(N,limit)
    if N<1:raise ValueError("empty filter window")
    active,period=clock_period(o,f)
    groups=defaultdict(Counter);marks=[]
    for i in range(N):
        z=sum(int(c)*vals[i+j] for j,c in poly.items())
        b=z%o.Q
        assert b==f*vals[i]%o.Q
        ctr=phase_split(o,z,k)
        groups[b][ctr[1]*z%o.L]+=1
        marks.append((o.start+i,z,b,ctr))
    mult=Counter(sum(c.values()) for c in groups.values())
    C=F(sum(n*n*m for n,m in mult.items()),N*N)
    assert C==collision_bound(N,period)
    # Root polynomial for sum over pairs in equal primary fibers, retaining
    # exact complementary phases and units. Its value is real/nonnegative.
    roots=Counter()
    for counts in groups.values():
        for a,x in counts.items():
            for b,y in counts.items():roots[(a-b)%o.L]+=x*y
    assert F(sum(roots.values()),N*N)==C
    assert all(roots[(-a)%o.L]==v for a,v in roots.items())
    if period>=N:assert roots=={0:N}
    return {"N":N,"multiplier":f,"active":tuple(p.p for p in active),"period":period,
            "bound":C,"counts":tuple(sorted(mult.items())),"root_polynomial":tuple(sorted(roots.items())),
            "marks":tuple(marks),"origin":origin_ledger(o,vals)}


def frequency_transport_budget(n,N,h,k):
    """Twist dilation budget, |A(k,s)-A(16^h k,16^h s)| <= this.

    Only on a paid contiguous window and its shift by h. s=0 stays zero.
    """
    if n<0 or N<1 or h<1 or type(k)!=int:raise ValueError("transport domain")
    tail=newton_tail(n,0).high
    return min(F(2),F(2*min(h,N),N)+8*abs(k)*16**h*tail)


def aligned_weights(labels,Q,eta):
    """Adversarial complex-unit exponents: e_Q(-eta b + eta b)=1."""
    if Q<2:raise ValueError("modulus")
    return tuple((-eta*b)%Q for b in labels)


@lru_cache(maxsize=8)
def phase_table(grid):
    """Certified rational Taylor calibration of a quantized root circle.

    Returned integer sine/cosine samples use scale 2^30.
    Every component for an arbitrary t in bin j is within epsilon.
    """
    if type(grid)!=int or grid<4 or grid%4:raise ValueError("quarter grid")
    pi0=F(3141592653589793,10**15);lo,hi=pi_interval(16)
    assert max(abs(lo-pi0),abs(hi-pi0))<F(1,10**15)
    assert F(2**22,factorial(22))+F(2,10**15)<F(1,10**12)
    S=2**30;q=grid//4;quarter=[]
    for j in range(q):
        x=2*pi0*j/grid
        a=sum(((-1)**i*x**(2*i)/factorial(2*i) for i in range(11)),F(0))
        b=sum(((-1)**i*x**(2*i+1)/factorial(2*i+1) for i in range(11)),F(0))
        quarter.append((int(a*S//1),int(b*S//1)))
    table=[]
    for rot in range(4):
        for a,b in quarter:
            table.append(((a,b),(-b,a),(-a,-b),(b,-a))[rot])
    eps=F(8,grid)+F(1,S)+F(1,10**12)
    return tuple(table),S,eps


def phase_energy(vals,D,K,grid=4096):
    """Certified finite selected-real Fourier energy, no float trig.

    vals are scaled by a common exact D; true phase lies in floor bin.
    All per-frequency integer sums, uniform component error and squared
    lower/upper bounds retained. Not an asymptotic estimate.
    """
    vals=tuple(vals);N=len(vals)
    if not N or D<1 or K<1:raise ValueError("phase energy domain")
    table,S,eps=phase_table(grid);z=tuple(v%D for v in vals)
    rows=[]
    for k in range(1,K+1):
        a=b=0
        for v in z:
            x,y=table[((k*v)%D)*grid//D];a+=x;b+=y
        re=F(a,N*S);im=F(b,N*S)
        low=max(F(0),abs(re)-eps)**2+max(F(0),abs(im)-eps)**2
        high=min(F(1),(abs(re)+eps)**2+(abs(im)+eps)**2)
        assert low<=high
        rows.append((k,a,b,re,im,low,high))
    return sum((r[-2] for r in rows),F(0)),sum((r[-1] for r in rows),F(0)),eps,tuple(rows)


def reduce_monomials(coeffs):
    """Class in Q[x]/(x^8-16), exposed as eight marked coordinates."""
    out=[F(0)]*8
    for a,c in enumerate(coeffs):out[a%8]+=F(c)*16**(a//8)
    assert signature(atoms(coeffs))==clean({(F(a+1,8),0,1):v/8 for a,v in enumerate(out)})
    return tuple(out)


def filtered_polynomial(coeffs,poly):
    if any(j<0 for j in poly):raise ValueError("causal monomial substitution")
    out=[F(0)]*(len(coeffs)+8*max(poly,default=0))
    for h,c in poly.items():
        for a,v in enumerate(coeffs):out[a+8*h]+=c*v
    assert atoms(out)==transformed(atoms(coeffs),poly)
    return tuple(out)


def tail_poles(A,J):
    """Meromorphic future-tail residue at each pole order and clock -alpha-J."""
    out=defaultdict(F)
    for (alpha,j,m),v in A.items():
        if j<=J:out[alpha,J,m]+=v*F(16)**(j-J-1)
    return clean(out)
