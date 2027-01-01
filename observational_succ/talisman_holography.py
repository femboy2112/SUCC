"""Exact Bernoulli boundary reports and observable birth-wavefront transport.

Local moment reports are not assumed to retain the entire history.
Their kernel is carried.  Projection of a product is not the product
of projections.  An observer-specific sufficient OT gate, not normality.
"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from math import comb,gcd

from observational_succ.talisman_realization import lanes
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_existential import origin_ledger
from observational_succ.talisman_activation import native_birth,quantized_intervals,energy_intervals
from observational_succ.talisman_recursive import phase_table


@lru_cache(maxsize=None)
def bernoulli_numbers(n):
    if n<0:raise ValueError("nonnegative order")
    out=[F(1)]
    for k in range(1,n+1):
        out.append(-sum((comb(k+1,j)*out[j] for j in range(k)),F(0))/(k+1))
    return tuple(out)


def bernoulli_polynomial(n,x):
    x=F(x)
    return sum((comb(n,j)*v*x**(n-j) for j,v in enumerate(bernoulli_numbers(n))),F(0))


def boundary(k,a):
    """-B_(k+1)(a)/(k+1); Hurwitz zeta(-k,a) when a>0.

    a=0 is a formal boundary coefficient of the generator INCLUDING 0.
    """
    if k<0 or F(a)<0:raise ValueError("boundary domain")
    return -bernoulli_polynomial(k+1,a)/(k+1)


def power_sum(k,a,b):
    """Exact finite [a,b) integer moment, 0^0=1."""
    if k<0 or not 0<=a<=b:raise ValueError("finite interval")
    return boundary(k,a)-boundary(k,b)


def moments(weights,d):
    w=tuple(map(F,weights))
    if d<0:raise ValueError("moment order")
    return tuple(sum((a*j**k for j,a in enumerate(w)),F(0)) for k in range(d+1))


def pascal_report(weights,d=None):
    w=tuple(map(F,weights));d=len(w)-1 if d is None else d
    if d<0:raise ValueError("moment order")
    return tuple(sum((a*comb(j,k) for j,a in enumerate(w) if j>=k),F(0)) for k in range(d+1))


def pascal_recover(beta):
    beta=tuple(map(F,beta));N=len(beta)
    return tuple(sum(((-1)**(k-j)*comb(k,j)*beta[k] for k in range(j,N)),F(0)) for j in range(N))


def power_to_pascal(m):
    """Triangular conversion from power moments only, via binomial basis."""
    m=tuple(map(F,m));coeff=[F(1)];out=[]
    for k in range(len(m)):
        out.append(sum(a*b for a,b in zip(coeff,m)))
        nxt=[F(0)]*(len(coeff)+1)
        for j,a in enumerate(coeff):
            nxt[j]-=F(k,k+1)*a
            nxt[j+1]+=a/(k+1)
        coeff=nxt
    return tuple(out)


def recover_power(m):
    return pascal_recover(power_to_pascal(m))


def translate(m,h):
    """Moment of j+h, exact triangular translation."""
    return tuple(sum((comb(k,r)*F(h)**(k-r)*m[r] for r in range(k+1)),F(0)) for k in range(len(m)))


def gamma_rebase(weights,h,d):
    """Weights are already discounted 16^(-j-1) times signed force."""
    w=tuple(map(F,weights))
    if not 0<=h<=len(w) or d<0:raise ValueError("cut")
    full=moments(w,d);prefix=moments(w[:h],d)
    tail=tuple(a-b for a,b in zip(full,prefix))
    rebased=tuple(16**h*x for x in translate(tail,-h))
    assert rebased==moments(tuple(16**h*x for x in w[h:]),d)
    return full,prefix,tail,rebased


def native_boundary(o,n,h,cut,*,scaled=None):
    """Four signed boundary moment histories, including all discounted taps.

    Recover each finite lane via its COMPLETE Pascal report.  A finite
    observer's fewer moments need not suffice.  Raw unwrapped entry is
    solved from endpoint and exact bridge, not inferred from digits.
    """
    vals=source_states(o) if scaled is None else tuple(scaled)
    if len(vals)!=o.N or not 0<=cut<=h or not h>=1 or not o.start<=n<n+h<=o.end:
        raise ValueError("unpaid boundary")
    lane_rows=[];taps=tuple(lanes(n+j) for j in range(h))
    for j in range(h):
        if vals[n+j+1-o.start]-16*vals[n+j-o.start]!=o.D*sum(taps[j]):
            raise ValueError("changed literal Gamma")
    if any((vals[i-o.start]-o.scaled[i])%o.Q for i in range(n,n+h+1)):
        raise ValueError("changed bank")
    for a in range(4):
        w=tuple(taps[j][a]/16**(j+1) for j in range(h))
        power=moments(w,h-1);pr=power_to_pascal(power);rec=pascal_recover(pr)
        assert pr==pascal_report(w) and rec==w
        rows=gamma_rebase(w,cut,h-1)
        lane_rows.append((a,w,pr,rec,rows,power))
    Fbridge=16**h*sum((r[4][0][0] for r in lane_rows),F(0))
    start=F(vals[n-o.start],o.D);end=F(vals[n+h-o.start],o.D)
    assert (end-Fbridge)/16**h==start
    # Preserve primary, complementary and integer winding at both endpoints.
    marks=[]
    for i in (n,n+cut,n+h):
        z=vals[i-o.start];J,rem=divmod(z,o.D);C,P=divmod(rem,o.Q)
        assert z==(J*o.L+C)*o.Q+P
        marks.append((i,z,J,C,P,tuple((p.p,p.order,z%p.p,p.label(i)) for p in o.ports)))
    return {"n":n,"h":h,"cut":cut,"taps":taps,"lanes":tuple(lane_rows),
            "bridge":Fbridge,"start":start,"end":end,"recovered_start":(end-Fbridge)/16**h,
            "marks":tuple(marks),"origin":origin_ledger(o,vals)}


@dataclass(frozen=True)
class WordFiber:
    D:int
    Q:int
    birth_residue:int
    h:int
    force:int
    M:int
    word:int
    kernel:int
    image_stride:int
    image_base:int
    lower:int
    upper:int
    images:int
    count:int


def word_fiber(D,Q,residue,h,force,M,word):
    """Number of raw origin classes modulo D in one actual radix word.

    Exact current raw phase with a fixed compatible primary bank has
    gcd(16^h,L) ancestors.  Integer winding is unbounded if erased.
    A completed word is not silently substituted for a raw word here.
    """
    if not D>=Q>=1 or D%Q or gcd(Q,16)!=1 or not 0<=residue<Q or h<0 or M<1 or not 0<=word<M:
        raise ValueError("fiber domain")
    L=D//Q;g=gcd(16**h,L);step=Q*g;base=(16**h*residue+force)%step
    lo=(word*D+M-1)//M;hi=((word+1)*D+M-1)//M # exclusive
    images=(hi-1-base)//step-(lo-1-base)//step
    N=g*images
    assert 0<=N<=L and abs(F(N)-F(L,M))<=g
    return WordFiber(D,Q,residue,h,force,M,word,g,step,base,lo,hi,images,N)


def native_word_fiber(o,n,h,d,scaled=None):
    vals=source_states(o) if scaled is None else tuple(scaled)
    if len(vals)!=o.N or not 0<=h or not o.start<=n<=n+h<=o.end or d<1:
        raise ValueError("paid word")
    a=vals[n-o.start];b=vals[n+h-o.start]
    for j in range(n,n+h):
        if vals[j+1-o.start]-16*vals[j-o.start]!=o.D*o.force(j+1):raise ValueError("changed Gamma")
    force=b-16**h*a;M=16**d;word=M*(b%o.D)//o.D
    f=word_fiber(o.D,o.Q,a%o.Q,h,force,M,word)
    assert f.count>0 and (b-f.image_base)%f.image_stride==0
    return f,a,b


def prouhet(d):
    """A unit-sign history invisible to degree-d moment reports."""
    if d<0:raise ValueError("moment order")
    w=tuple((-1)**j.bit_count() for j in range(1<<(d+1)))
    assert moments(w,d)==(0,)*(d+1)
    return w


@lru_cache(maxsize=512)
def gram(L,d):
    if L<1 or d<0:raise ValueError("gram domain")
    q=min(L,d+1)
    return tuple(tuple(power_sum(i+j,0,L) for j in range(q)) for i in range(q))


@lru_cache(maxsize=512)
def gram_inverse(L,d):
    G=gram(L,d);q=len(G)
    a=[list(r)+[F(i==j) for j in range(q)] for i,r in enumerate(G)]
    for i in range(q):
        pivot=next(j for j in range(i,q) if a[j][i])
        a[i],a[pivot]=a[pivot],a[i]
        x=a[i][i];a[i]=[v/x for v in a[i]]
        for j in range(q):
            if j!=i:
                x=a[j][i];a[j]=[v-x*w for v,w in zip(a[j],a[i])]
    out=tuple(tuple(r[q:]) for r in a)
    assert all(sum(G[i][k]*out[k][j] for k in range(q))==int(i==j) for i in range(q) for j in range(q))
    return out


def projection_from_moments(real,imag,L,d):
    """Unnormalized block projection energy and polynomial coefficients."""
    G=gram_inverse(L,d);q=len(G)
    if len(real)!=q or len(imag)!=q:raise ValueError("report dimension")
    ar=tuple(sum(a*b for a,b in zip(row,real)) for row in G)
    ai=tuple(sum(a*b for a,b in zip(row,imag)) for row in G)
    energy=sum(F(a)*b+F(c)*e for a,b,c,e in zip(real,ar,imag,ai))
    assert energy>=0
    return energy,ar,ai


def exact_projection(real,imag,L,d):
    """Normalized projection, retained finite moment reports + Gram reconstruction."""
    real=tuple(real);imag=tuple(imag);N=len(real)
    if not N or len(imag)!=N or L<1 or d<0:raise ValueError("projection domain")
    rows=[];total=F(0);rank=0
    for i in range(0,N,L):
        a=real[i:i+L];b=imag[i:i+L];m=len(a);q=min(m,d+1);rank+=q
        r=moments(a,q-1);s=moments(b,q-1)
        E,ar,ai=projection_from_moments(r,s,m,d);total+=E
        rows.append((i,m,r,s,ar,ai,E))
    norm=sum((F(a)**2+F(b)**2 for a,b in zip(real,imag)),F(0))/N
    assert 0<=total/N<=norm
    return total/N,rank,tuple(rows),norm


def projection_energy(quant,k,L,d=2,grid=4096):
    """Certified projection norm of unit phase on exact interval marks.

    Phase table is the IR calibrated rational root table.  Projection is
    contractive, so the squared norm error is <=eta(2+eta) for L2 eta.
    """
    z,H,err=quant
    if k<1:raise ValueError("positive harmonic")
    table,S,eps=phase_table(grid);eps+=8*k*err
    points=tuple(table[((k*v)%H)*grid//H] for v in z)
    E,rank,rows,norm=exact_projection(tuple(F(a,S) for a,b in points),
                                     tuple(F(b,S) for a,b in points),L,d)
    eta=2*eps;debt=eta*(2+eta)
    lo=max(F(0),E-debt);hi=min(F(1),E+debt)
    assert lo<=hi
    return lo,hi,E,rank,eps,rows,norm


def integer_power(B,p,q):
    """floor(B^(p/q)), exact."""
    if B<1 or not 1<=p<=q:raise ValueError("resolution exponent")
    lo,hi=1,B+1
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**q<=B**p:lo=mid
        else:hi=mid
    return lo


def birth_taylor_error(B,t,k,L):
    """Uniform squared L2 residual of degree-2 local polynomial projection.

    |T^(m)(x)| <= (m+1)!/(64 B^(m+2)); chain rule for exp, then Taylor.
    """
    if min(B,k,L)<1 or t<0:raise ValueError("Taylor domain")
    C=F(16**t,B*B);a=k*C
    third=(3*a+F(9,16)*a*a+F(1,64)*a**3)/B**3
    return min(F(1),(third*(L-1)**3/6)**2)


def rank_dual(labels,N,L,d):
    """Whole primary dual trace law; same weights, never random phases.

    If labels separate, equality rank/N. Otherwise m_max*rank/N is
    an upper bound by the block supported rank-one covariance.
    """
    labels=tuple(labels)
    if len(labels)!=N or N<1 or L<1 or d<0:raise ValueError("marks")
    rank=sum(min(d+1,min(L,N-i)) for i in range(0,N,L))
    mult=Counter(labels);m=max(mult.values())
    return rank,m,min(F(1),F(m*rank,N)),tuple(sorted(Counter(mult.values()).items()))


def resolution_bound(B,N,t,K,L,origin,relative,grid=4096):
    """Actual product pressure bound using only finite moment reports + leakage.

    Orthogonal projection P onto real local polynomials (complexified).
    <w,conj(z)>=<Pw,Pconj(z)>+<(I-P)w,(I-P)conj(z)>.
    """
    if not len(origin)==len(relative)==N or not 1<=N<=B or t<0 or K<1 or L<1:raise ValueError("mark count")
    qo=quantized_intervals(tuple((x,x) for x in origin));qz=quantized_intervals(relative)
    out=[]
    for k in range(1,K+1):
        w=projection_energy(qo,k,L,2,grid);z=projection_energy(qz,k,L,2,grid)
        analytic=birth_taylor_error(B,t,k,L)
        leakage=min(analytic,1-z[0])
        # Squared bound by 2(a+b), with both orthogonality sectors paid.
        bound=min(F(1),2*(w[1]*z[1]+(1-w[0])*leakage))
        out.append((k,w,z,analytic,leakage,bound))
    return sum((r[-1] for r in out),F(0)),tuple(out)


def native_resolution(o,B,N,t,K,L,*,scaled=None,order=4,grid=4096):
    vals=source_states(o) if scaled is None else tuple(scaled)
    if len(vals)!=o.N or not 1<=N<=B or not o.start<=B<=B+N-1+t<=o.end:
        raise ValueError("unpaid bank")
    if any((v-o.scaled[n])%o.Q for n,v in enumerate(vals,o.start)) or any(
        vals[i+1]-16*vals[i]!=o.D*o.force(o.start+i+1) for i in range(o.N-1)):
        raise ValueError("changed native carrier")
    rows=tuple(native_birth(o,n,t,vals,order) for n in range(B,B+N))
    origin=tuple(r.inherited for r in rows);rel=tuple(r.relative for r in rows)
    full=tuple(r.completed for r in rows)
    E=energy_intervals(full,K,grid);z=energy_intervals(rel,K,grid)
    bound=resolution_bound(B,N,t,K,L,origin,rel,grid)
    assert E[0]<=bound[0]
    labels=tuple((16**t*vals[n-o.start])%o.Q for n in range(B,B+N))
    trace=rank_dual(labels,N,L,2)
    return {"rows":rows,"origin":origin_ledger(o,vals),"actual_energy":E,"relative_energy":z,
            "bound":bound,"trace":trace,"labels":labels,"B":B,"N":N,"age":t,"K":K,"L":L}
