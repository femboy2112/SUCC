"""Multiplicative J*0, prime logarithmic clocks and carried pressure.

Exact finite models; no all-scale selected bound or physical identification.
The formal multiplicative monoid, actual Talisman unit action, chronological
shift, and local 16-child cycle are different representations.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, prod

from observational_succ.talisman_overlap import prime
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_existential import (
    current_energy, conditional_pressure, transported_pressure, arrow,
)


def unit(N):
    if N < 1:
        raise ValueError("positive cut")
    return (F(0), F(1)) + (F(0),)*(N-1)


def dirichlet_product(a, b):
    if len(a)!=len(b) or len(a)<2 or a[0] or b[0]:
        raise ValueError("matched positive integer cuts required")
    N=len(a)-1
    out=[F(0)]*(N+1)
    for i in range(1,N+1):
        if a[i]:
            for j in range(1,N//i+1):
                out[i*j]+=a[i]*b[j]
    return tuple(out)


def formal_log(a):
    N=len(a)-1
    if N<1 or a[0] or a[1]!=1:
        raise ValueError("augmentation-one series required")
    e=unit(N); z=tuple(x-y for x,y in zip(a,e))
    out=[F(0)]*(N+1); power=e
    for k in range(1,N.bit_length()):
        power=dirichlet_product(power,z)
        for n,v in enumerate(power):
            out[n]+=F((-1)**(k+1),k)*v
    return tuple(out)


def formal_exp(a):
    N=len(a)-1
    if N<1 or a[0] or a[1]:
        raise ValueError("augmentation-zero series required")
    power=unit(N);out=list(power)
    for k in range(1,N.bit_length()):
        power=tuple(x/k for x in dirichlet_product(power,a))
        for n,v in enumerate(power):out[n]+=v
    return tuple(out)


def factor(n):
    """Ordered factor/valuation marks; the unit has an empty journal."""
    if n<1:raise ValueError("positive monoid only")
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            v=0
            while n%p==0:
                v+=1;n//=p
            out.append((p,v))
        p+=1
    if n>1:out.append((n,1))
    return tuple(out)


def prime_powers(N):
    """Every coefficient carries prime, exponent, address AND raw weight."""
    if N<1:raise ValueError("positive cut")
    out=[]
    for p in range(2,N+1):
        if prime(p):
            k,power=1,p
            while power<=N:
                out.append((p,k,power,F(1,k)))
                k+=1;power*=p
    return tuple(sorted(out,key=lambda a:a[2]))


def euler_log(N):
    out=[F(0)]*(N+1)
    for p,k,n,w in prime_powers(N):
        assert not out[n]
        out[n]=w
    return tuple(out)


def gamma_coefficients(N, alpha):
    """Direct Euler factors, not computed from the formal exponentiation."""
    alpha=F(alpha)
    vals=[F(0)]
    for n in range(1,N+1):
        c=F(1)
        for p,v in factor(n):
            assert prime(p)
            for j in range(v): c*= (alpha+j)/(j+1)
        vals.append(c)
    return tuple(vals)


def clock_gamma_log_weight(h,q=F(1,16)):
    """k=4h prime-2 terms; q=16^-s, only this rail at s=1."""
    if h<1 or not 0<q<1:raise ValueError("positive lag/contraction")
    return q**h/F(4*h)


@dataclass(frozen=True)
class PortMark:
    prime: int
    exponent: int
    multiplier: int
    weight: F
    clock: int
    bank_prime: int
    old_label: int
    new_label: int
    overflow: int
    available: bool


def port_journal(o,n,p,k,s=2):
    """Formal unit action, explicitly unavailable on nonunit ports.

    No assertion that a generic multiplier is a performed chronological step.
    """
    if not prime(p) or k<1 or s<1 or not o.start<=n<=o.end:
        raise ValueError("invalid marked prime-power request")
    a=p**k
    entries=[]
    for P in o.ports:
        b=P.label(n)
        carry,c=divmod(a*b,P.p)
        entries.append(PortMark(p,k,a,F(1,k*a**s),n,P.p,b,c,carry,p!=P.p))
    return tuple(entries)


def native_stride(o,n,h,*,scaled=None):
    """2^(4h) is the actual radix-16 chronological multiplier.

    Retain unwrapped port windings and PE's full signed affine arrow.
    """
    if not 1<=h or not o.start<=n<n+h<=o.end:
        raise ValueError("unpaid chronological edge")
    m=n+h
    marks=port_journal(o,n,2,4*h,s=1)
    details=[]
    for P,r in zip(o.ports,marks):
        old=4*16**(n-P.first)
        new=4*16**(m-P.first)
        w,b=divmod(old,P.p);v,c=divmod(new,P.p)
        assert r.available and (b,c)==(r.old_label,r.new_label)
        assert v==16**h*w+r.overflow and new==16**h*old
        assert r.weight==clock_gamma_log_weight(h)
        details.append((P.p,old,new,w,v,r.overflow))
    carried=arrow(o,n,m,scaled=scaled)
    return marks,tuple(details),carried


def unit_pressure(Q, values, cutoff, s=2):
    """Exact truncated Euler logarithmic Dirichlet form on units mod Q.

    For small finite control groups; omitted prime powers are journaled.
    """
    if Q<2 or s<2 or cutoff<2:raise ValueError("unit control domain")
    U=tuple(x for x in range(1,Q) if gcd(x,Q)==1)
    f={x:F(values[x]) for x in U}
    val=F(0);check=F(0);omitted=[];used=[]
    for p,k,a,w in prime_powers(cutoff):
        w/=a**s
        if gcd(a,Q)!=1:
            omitted.append((p,k,a,w));continue
        used.append((p,k,a,w))
        val+=w*sum((f[x]-f[a*x%Q])**2 for x in U)/(2*len(U))
        check+=w*sum(f[x]*(f[x]-f[a*x%Q]) for x in U)/len(U)
    assert val==check and val>=0
    return val,tuple(used),tuple(omitted)


def chronological_form(values,q=F(1,16),H=8):
    """Zero-padded native Gamma log form, never a synthetic wrapped history."""
    f=tuple(map(F,values));N=len(f)
    if not N or not 0<q<1 or H<1:raise ValueError("invalid tape")
    inside=F(0);boundary=F(0);check=F(0)
    for h in range(1,H+1):
        k=min(h,N);w=clock_gamma_log_weight(h,q)
        inside+=w*sum((a-b)**2 for a,b in zip(f,f[h:]))/(2*N)
        boundary+=w*(sum(a*a for a in f[:k])+sum(a*a for a in f[-k:]))/(2*N)
        check+=w*(sum(a*a for a in f)-sum(a*b for a,b in zip(f,f[h:])))/N
    assert inside+boundary==check
    assert boundary<=max(abs(x) for x in f)**2*q/(4*N*(1-q))
    return inside,boundary


def compare_constants(q=F(1,16),H=8):
    """c, sharp upper comparison kappa=1+2c, finite log truncation eps."""
    q=F(q)
    if not 0<q<1 or H<1:raise ValueError("invalid log order")
    c=q/(1-q)**2
    eps=q**H*(H+1-H*q)/(1-q)**2
    return c,1+2*c,eps


def log_matrix(m,q,H):
    if m<2:raise ValueError("nontrivial child chart")
    compare_constants(q,H)
    A=[[F(0) for _ in range(m)] for _ in range(m)]
    for h in range(1,H+1):
        w=clock_gamma_log_weight(h,q)
        for i in range(m):
            A[i][i]+=w
            A[i][(i+h)%m]-=w/2
            A[i][(i-h)%m]-=w/2
    return tuple(map(tuple,A))


def solve_zero_mean(A,b):
    """Exact Laplacian inverse: pin last component, solve, then center."""
    m=len(A);b=tuple(map(F,b))
    if len(b)!=m or sum(b):raise ValueError("neutral RHS required")
    v=[list(A[i][:-1])+[b[i]] for i in range(m-1)]
    for i in range(m-1):
        k=next(j for j in range(i,m-1) if v[j][i])
        v[i],v[k]=v[k],v[i]
        t=v[i][i];v[i]=[x/t for x in v[i]]
        for j in range(m-1):
            if j!=i and v[j][i]:
                t=v[j][i];v[j]=[a-t*b for a,b in zip(v[j],v[i])]
    sol=tuple(x[-1] for x in v)+(F(0),)
    avg=sum(sol)/m;sol=tuple(x-avg for x in sol)
    assert sum(sol)==0
    assert tuple(sum(a*x for a,x in zip(row,sol)) for row in A)==b
    return sol


@lru_cache(maxsize=64)
def normalized_kernel(m=16,q=F(1,16),H=8):
    """Kernel of (c/(4m))*A_H^+, exact finite upper response."""
    c,_,_=compare_constants(q,H)
    A=log_matrix(m,q,H)
    sol=solve_zero_mean(A,tuple(F(int(j==0))-F(1,m) for j in range(m)))
    return tuple(c*x/(4*m) for x in sol)


def log_energy(sigma,q=F(1,16),H=8):
    sigma=tuple(map(F,sigma));m=len(sigma)
    if m<2 or sum(sigma):raise ValueError("neutral child charge required")
    k=normalized_kernel(m,q,H)
    return sum((a*b*k[(i-j)%m] for i,a in enumerate(sigma) if a
                for j,b in enumerate(sigma) if b),F(0))


@lru_cache(maxsize=4096)
def log_row(counts,q=F(1,16),H=8):
    n=sum(counts);m=len(counts)
    if n<1 or min(counts)<0:raise ValueError("invalid child counts")
    k=normalized_kernel(m,q,H)  # uniform part annihilated
    if max(counts)==n:return k[0]
    energy=sum((F(a*b,n*n)*k[(i-j)%m] for i,a in enumerate(counts) if a
                for j,b in enumerate(counts) if b),F(0))
    return energy


def conditional_log_pressure(parent,child,m=16,q=F(1,16),H=8):
    parent,child=tuple(parent),tuple(child)
    if not child or len(parent)!=len(child):
        raise ValueError("unmatched or empty tape")
    groups=defaultdict(Counter)
    for a,b in zip(parent,child):
        if not 0<=b<m:raise ValueError("child outside chart")
        groups[a][b]+=1
    return sum((F(sum(x.values()),len(child))*log_row(tuple(x[i] for i in range(m)),q,H)
                for x in groups.values()),F(0))


@dataclass(frozen=True)
class LogWard:
    level:int
    pressure:F
    pe_pressure:F
    bias:F
    accessible:F
    complementary:F
    primary:F
    readout_pressure:F
    capacity:F
    seam_count:int


def conditional_bias(parent,child,m=16):
    groups=defaultdict(Counter)
    for a,b in zip(parent,child):groups[a][b]+=1
    N=len(child)
    return sum((F(sum(c.values()),N)*sum((F(c[i],sum(c.values()))-F(1,m))**2
                                        for i in range(m))
                for c in groups.values()),F(0))


def log_ward(history,j,accessible=None,q=F(1,16),H=8):
    """Exact truncated inverse-log pressure on the inherited carried W,E."""
    W=history.words[j];N=len(W)
    E=tuple(b-16*a for a,b in zip(W,history.words[j+1]))
    A,S,C,B=history.readouts[j],history.seams[j],history.complements[j],history.primary[j]
    V=(None,)*N if accessible is None else tuple(accessible)
    if not all(len(x)==N for x in (E,A,S,C,B,V)) or any(s not in (0,1) or e!=a+s for e,a,s in zip(E,A,S)):
        raise ValueError("unmatched seam tape")
    p=lambda x,y:conditional_log_pressure(x,y,16,q,H)
    p0=p(W,E);p1=p(zip(W,V),E);p2=p(zip(W,V,C),E);p3=p(zip(W,V,C,B),E)
    pA=p(W,A);pe=conditional_pressure(W,E);bias=conditional_bias(W,E)
    c,kappa,eps=compare_constants(q,H)
    assert pe<=p0<=(1+eps)*kappa*pe
    # Infinite true pressure lies in [p0/(1+eps),p0]. It also lies
    # in [pe+c*bias/(m*(1+4c)),pe+c*bias/m].
    assert p0>=pe+c*bias/(16*(1+4*c))
    assert p0/(1+eps)<=pe+c*bias/16
    kernel=normalized_kernel(16,q,H);K=kernel[0];D=2*(kernel[0]-kernel[1])
    alpha=F(sum(S),N)
    assert 0<=p0<=p1<=p2<=p3==K
    assert p3-p2<=D*alpha
    assert abs(p0-pA)<=(K+D)*alpha
    return LogWard(j,p0,pe,bias,p1-p0,p2-p1,p3-p2,pA,K,sum(S))


def log_transport(o,history,j,*,scaled=None,q=F(1,16),H=8):
    """Inherited native CH/PE diagonal verification; exact log mixture."""
    t=transported_pressure(o,history,j,scaled=scaled)
    W=history.words[j];E=tuple(b-16*a for a,b in zip(W,history.words[j+1]))
    p=lambda x,y:conditional_log_pressure(x,y,16,q,H)
    a=p(W,E);b=p(W[:t.paid],E[:t.paid])
    if not j:return (a,b,F(0),F(0))
    c=p(W[-j:],E[-j:])
    alpha=F(j,o.N);release=(1-alpha)*b+alpha*c-a
    K=normalized_kernel(16,q,H)[0]
    Dmax=max(2*(K-v) for v in normalized_kernel(16,q,H))
    assert 0<=release<=alpha*Dmax
    assert abs(a-b)<=alpha*(K+Dmax)
    return a,b,c,release


def radix_card(n):
    """Positive multiplicative object: 16^j * 2^r * odd, retaining all rails."""
    if n<1:raise ValueError("positive multiplicative address")
    z=0
    while n%2==0:
        n//=2;z+=1
    j,r=divmod(z,4)
    return j,r,n


def card_product(a,b):
    j,r,u=a;k,s,v=b
    if not (0<=r<4 and 0<=s<4 and j>=0 and k>=0 and u>0 and v>0 and u%2 and v%2):
        raise ValueError("malformed positive radix card")
    carry,t=divmod(r+s,4)
    return (j+k+carry,t,u*v),carry


def compression_certificate(values,cut,s=2):
    """Exact Euler regular-representation corner on <16> with EXIT ledger.

    f is zero outside the listed finite support 16^j; normalizing
    by the tape length merely chooses counting scale, not a stochastic law.
    """
    vals=tuple(map(F,values))
    if not vals or cut<16 or s<1:raise ValueError("invalid cutoff")
    f={16**j:v for j,v in enumerate(vals)}
    norm=sum(v*v for v in vals)
    total=F(0);closed=F(0);exited=F(0);returns=[];exits=[]
    for p,k,a,w in prime_powers(cut):
        w/=a**s
        direct=w*(norm-sum(v*f.get(a*n,0) for n,v in f.items()))
        total+=direct
        card=radix_card(a)
        row=(p,k,a,w,card)
        if p==2 and k%4==0:
            h=k//4
            q=F(1,16**s)
            assert w==clock_gamma_log_weight(h,q)
            local=w*(norm-sum(x*y for x,y in zip(vals,vals[h:])))
            assert local==direct
            closed+=local;returns.append(row)
        else:
            assert direct==w*norm
            exited+=direct;exits.append(row)
    assert total==closed+exited
    return total,closed,exited,tuple(returns),tuple(exits)


@dataclass(frozen=True)
class CausalLogScore:
    depth:int
    pressure:F
    prequential_advantage:F
    regret:F
    capacity:F
    forecasts:tuple
    individual_losses:tuple


def causal_log_score(words,d,j,q=F(1,16),H=8):
    """Forecast before updating from one certified overlapping digit stream."""
    words=tuple(words);N=len(words)
    if not N or not 0<=j<d or any(not 0<=w<16**d for w in words):
        raise ValueError("invalid fixed digit stream")
    if any(a%16**(d-1)!=b//16 for a,b in zip(words,words[1:])):
        raise ValueError("not one overlapping digit stream")
    W=tuple(w//16**(d-j) for w in words)
    E=tuple(w//16**(d-j-1)%16 for w in words)
    K=normalized_kernel(16,q,H)[0]
    Dmax=max(2*(K-v) for v in normalized_kernel(16,q,H))
    counts=defaultdict(Counter);forecasts=[];losses=[];reg=F(0)
    for w,y in zip(W,E):
        n=sum(counts[w].values())
        f=tuple(F(counts[w][k],n) if n else F(1,16) for k in range(16))
        ell=log_energy(tuple(F(int(k==y))-f[k] for k in range(16)),q,H)
        assert 0<=ell<=Dmax
        forecasts.append(f);losses.append(ell)
        reg+=ell/(n+1)
        counts[w][y]+=1
    p=conditional_log_pressure(W,E,16,q,H)
    adv=K-sum(losses)/N
    assert adv==p-reg/N
    assert reg>=0
    return CausalLogScore(j,p,adv,reg/N,K,tuple(forecasts),tuple(losses))


@dataclass(frozen=True)
class NegativeLogDeck:
    factors:tuple
    magnitude:int
    signed_product:int
    half_turns:int
    principal_half_turn:int
    winding:int


def negative_log_deck(primes,branches):
    """Symbolic logs of literal 1-p, NOT analytic Euler factors.

    Real log magnitudes remain as integer factors; keep each branch
    and the exact discarded 2*pi*i winding after exponentiation.
    """
    primes,branches=tuple(primes),tuple(branches)
    if not primes or len(primes)!=len(branches) or any(not prime(p) for p in primes) or any(type(k) is not int for k in branches):
        raise ValueError("one integer branch per prime")
    factors=tuple((p,p-1,k,2*k+1) for p,k in zip(primes,branches))
    M=prod(p-1 for p in primes)
    t=sum(x[3] for x in factors);r=t%2;w=(t-r)//2
    assert t==r+2*w
    return NegativeLogDeck(factors,M,(-1)**r*M,t,r,w)
