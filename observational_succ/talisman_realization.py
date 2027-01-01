"""BBP realization functional, rational Newton-tail enclosure and phase debt.

Native indexing: U_n=16^(n-1) S_n, t_n=sum_{k>=1}16^-k r(n+k).
The imported BBP identity identifies U_n+t_n with 16^(n-1)*pi.
No finite-state or tail estimate is a selected occupation theorem.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from math import comb, factorial, prod

from observational_succ.duck_bbp import forcing
from observational_succ.talisman_overlap import signed_taps
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_memory import Completed, seam_threshold
from observational_succ.talisman_existential import origin_ledger
from observational_succ.talisman_history import history
from observational_succ.talisman_pascal_growth import ladder

P=(4,0,0,-2,-1,-1)
LANES=((0,4),(3,-2),(4,-1),(5,-1))


def lanes(n):
    """Functional evaluation at integer monomial n>=0."""
    if n<0:raise ValueError("nonnegative monomial")
    r=tuple(F(c,8*n+a+1) for a,c in LANES)
    assert r==signed_taps(n+1) and sum(r)==forcing(n+1)
    return r


def partial_functional(N):
    if N<0:raise ValueError("nonnegative cutoff")
    rows=tuple(tuple(x/16**n for x in lanes(n)) for n in range(N))
    return sum((sum(row) for row in rows),F(0)),rows


def beta_unit(n,power):
    """Integral x^(8n)(1-x)^power dx, exact positive rational."""
    if n<0 or power<0:raise ValueError("moment domain")
    return F(factorial(power),prod(8*n+i for i in range(1,power+2)))


@dataclass(frozen=True)
class Moment:
    n:int
    order:int
    lanes:tuple
    total:F


def newton_moment(n,k):
    """Integral x^(8n) P(x) (1-x^8)^k; keep signed lane integrals."""
    if n<0 or k<0:raise ValueError("moment domain")
    row=tuple(F(c*8**k*factorial(k),prod(8*n+a+1+8*j for j in range(k+1)))
              for a,c in LANES)
    value=sum(row)
    # A second exact construction from the finite Pascal difference.
    alt=tuple(sum(((-1)**j*comb(k,j)*x for j,x in enumerate(col)),F(0))
              for col in zip(*(lanes(n+j) for j in range(k+1))))
    assert row==alt
    assert 0<value<=15*8**k*beta_unit(n,k+1)
    return Moment(n,k,row,value)


@dataclass(frozen=True)
class Tail:
    clock:int
    order:int
    low:F
    high:F
    terms:tuple
    signed_sum:F
    next_term:F
    beta_bound:F


def newton_tail(n,K):
    """Strict enclosure by expanding about denominator 15, not 16.

    t_n=integral x^(8n)P/(16-x^8).  K terms, next signed bracket;
    error O(n^(-K-2)) for fixed K.  K=0 is the native source budget.
    """
    if n<0 or K<0:raise ValueError("tail order")
    ms=tuple(newton_moment(n,k) for k in range(K+1))
    partial=sum((F((-1)**k,15**(k+1))*m.total for k,m in enumerate(ms[:-1])),F(0))
    term=ms[-1].total/15**(K+1)
    low,high=(partial,partial+term) if K%2==0 else (partial-term,partial)
    bound=F(8,15)**K*beta_unit(n,K+1)
    assert 0<=low<high and high-low==term<=bound
    assert high<=newton_moment(n,0).total/15
    return Tail(n,K,low,high,ms,partial,term,bound)


def mixed_tail(n,lags,K):
    """Positive oriented mixed finite difference of t_n.

    Retain every subset sign and tail enclosure; analytic positivity
    and Beta bounds independently control cancellation.
    """
    lags=tuple(lags);r=len(lags)
    if n<0 or any(type(h)!=int or h<1 for h in lags):
        raise ValueError("positive lag cube")
    records=[];lo=F(0);hi=F(0)
    for mask in range(1<<r):
        shift=sum(h for i,h in enumerate(lags) if mask>>i&1)
        sign=(-1)**mask.bit_count()
        u=newton_tail(n+shift,K)
        records.append((mask,shift,sign,u))
        if sign==1:lo+=u.low;hi+=u.high
        else:lo-=u.high;hi-=u.low
    base=beta_unit(n,r+1)
    lower=base/4
    upper=min(beta_unit(n,1),8**r*prod(lags)*base)
    lo,hi=max(lo,lower),min(hi,upper)
    assert 0<lo<=hi
    return lo,hi,lower,upper,tuple(records)


def phase_pair_budget(n,h,k):
    """Absolute character error between complete and raw h-displacement.

    |exp(2 pi i k tau)-1| <= min(2,8 |k| |tau|).
    The actual tail difference is positive and O(h/n^3).
    """
    if n<0 or h<1 or type(k)!=int:raise ValueError("phase domain")
    bound=min(beta_unit(n,1),8*h*beta_unit(n,2))
    return min(F(2),8*abs(k)*bound),bound


def spectral_budget(n,K):
    """Squared ell² discrepancy of normalized Fourier vectors k=1..K."""
    if n<0 or K<0:raise ValueError("nonnegative aperture")
    t=newton_tail(n,0).high
    return 64*t*t*K*(K+1)*(2*K+1)/6


def gamma_tail_sew(n,h,K):
    """Cross-cut t_n= sum_{i=1..h}16^-i r(n+i)+16^-h t_(n+h)."""
    if h<1:raise ValueError("positive horizon")
    a=newton_tail(n,K);b=newton_tail(n+h,K)
    paid=tuple(tuple(x/16**i for x in lanes(n+i-1)) for i in range(1,h+1))
    partial=sum((sum(row) for row in paid),F(0))
    lo,hi=partial+b.low/16**h,partial+b.high/16**h
    intersection=(max(lo,a.low),min(hi,a.high))
    assert intersection[0]<=intersection[1]
    return a,b,paid,(lo,hi),intersection


def determinant(A):
    """Exact rational elimination, no numeric rank in proof diagnostics."""
    v=[list(map(F,row)) for row in A];n=len(v);d=F(1)
    if any(len(row)!=n for row in v):raise ValueError("square matrix")
    for i in range(n):
        p=next((j for j in range(i,n) if v[j][i]),None)
        if p is None:return F(0)
        if p!=i:v[p],v[i]=v[i],v[p];d=-d
        x=v[i][i];d*=x
        for j in range(i+1,n):
            a=v[j][i]/x
            if a:
                for k in range(i+1,n):v[j][k]-=a*v[i][k]
                v[j][i]=0
    return d


def forcing_gram(n,k):
    """Hankel matrix of positive moments and exact leading minors."""
    if n<0 or k<1:raise ValueError("gram domain")
    mat=tuple(tuple(sum(lanes(n+i+j)) for j in range(k)) for i in range(k))
    minors=tuple(determinant(tuple(row[:r] for row in mat[:r])) for r in range(1,k+1))
    assert min(minors)>0
    return mat,minors


def recover_lanes(clocks,values):
    """Four distinct exact force samples recover four fixed rail coefficients."""
    clocks=tuple(clocks);values=tuple(map(F,values))
    if len(clocks)!=4 or len(set(clocks))!=4 or min(clocks)<0 or len(values)!=4:
        raise ValueError("four distinct nonnegative source clocks")
    mat=tuple(tuple(F(1,8*n+a+1) for a,c in LANES) for n in clocks)
    d=determinant(mat)
    assert d
    out=tuple(determinant(tuple(tuple(values[i] if j==k else mat[i][j]
                     for j in range(4)) for i in range(4)))/d for k in range(4))
    assert all(sum(a*b for a,b in zip(row,out))==value for row,value in zip(mat,values))
    return out,mat,d


@dataclass(frozen=True)
class Realization:
    completed:Completed
    tail:Tail
    endpoint_raw:F
    origin:tuple
    thresholds:tuple
    signed_extension:tuple
    original_states:tuple
    raw_growth:tuple
    completed_growth:tuple


def realize(o,d,*,scaled=None,max_order=64):
    """Complete actual chart using the independent Newton moment enclosure.

    No target digit used to fit a tail. Returns certified floor or raises.
    """
    if d<1 or max_order<0:raise ValueError("invalid realization domain")
    vals=source_states(o) if scaled is None else tuple(scaled)
    if len(vals)!=o.N or any((z-o.scaled[n])%o.Q for n,z in zip(range(o.start,o.end+1),vals)):
        raise ValueError("changed primary bank")
    if any(vals[i+1]-16*vals[i]!=o.Q*o.complement_force(o.start+i) for i in range(o.N-1)):
        raise ValueError("changed literal forces")
    end=o.end+d;U=F(vals[-1],o.D);ext=[]
    for n in range(o.end+1,end+1):
        row=lanes(n-1);U=16*U+sum(row);ext.append((n,row,U))
    K=0
    while True:
        t=newton_tail(end,K);floor=(U+t.low).__floor__()
        # True tail strictly inside both endpoints.
        if U+t.high<=floor+1:break
        if K==max_order:raise ArithmeticError("Newton enclosure still ambiguous")
        K=min(max_order,max(1,2*K))
    M=16**d;raw=[];completed=[];carry=[]
    for i,v in enumerate(vals):
        n=o.start+i
        full=floor//16**(end-n-d)
        base=M*v//o.D
        raw.append(base%M);completed.append(full%M);carry.append(full-base)
        assert full>=base
    done=Completed(d,end,floor,K,tuple(completed),tuple(raw),tuple(carry))
    # Only use one-bit threshold when its domain is certified.
    thresholds=tuple(seam_threshold(a,b,d,c) if c in (0,1) else None
                     for a,b,c in zip(raw,completed,carry))
    H=history(o,d,scaled=vals)
    assert H.words[-1]==done.raw
    return Realization(done,t,U,origin_ledger(o,vals),thresholds,tuple(ext),vals,
                       ladder(raw,d),ladder(completed,d))


def rational_control(n):
    """P'=(1-x)(1-x^8/16), same general functional, rational result 1/2.

    Nonzero continuous positive moment density and infinite Hankel rank
    do not imply transcendence or selected normality.
    """
    if n<0:raise ValueError("clock")
    # P' lanes at powers 0,1,8,9, not the genuine BBP four lanes.
    a=beta_unit(n,1);b=beta_unit(n+1,1)
    r=a-b/16
    t=a/16
    assert 16*t-beta_unit(n+1,1)/16==r
    return r,t


def seam_continuations(o,d,k,*,scaled=None):
    """A one-unit carry can force k zero continuation digits.

    No inference about seam frequency. Compare the SAME endpoint at the
    extended aperture, retaining the exact smallness and carry witnesses.
    """
    if k<1:raise ValueError("positive continuation length")
    a=realize(o,d,scaled=scaled)
    b=realize(o,d+k,scaled=scaled)
    M=16**d;K=16**k;rows=[]
    for i,(w,v,c) in enumerate(zip(a.completed.completed,b.completed.completed,a.completed.carry)):
        n=o.start+i
        bound=M*newton_tail(n,0).high
        assert v//K==w
        eligible=bound<=F(1,K)
        suffix=v%K
        if eligible and c==1:assert suffix==0
        rows.append((n,c,bound,eligible,suffix))
    return a,b,tuple(rows)


def completion_seam_control(o,d):
    """Positive artificial completion seam on the full-window entry grid.

    Independent of the inherited primary seam. Wrong zero origin, not an
    admissible authentic source. Force the entry just below an integer.
    """
    n=o.start;U=F(o.scaled[n],o.D);target=U.__floor__()+1
    t=newton_tail(n,1);grid=F(1,o.L)
    if t.low/2<=grid or 16**d*t.high>=1:
        raise ValueError("insufficient grid or tail budget")
    shift=F((o.L*(target-t.low/2-U)).__floor__(),o.L)
    v=U+shift
    assert 0<target-v<t.low and shift
    z=o.D*v
    assert z.denominator==1
    out=[int(z)]
    for n in range(o.start,o.end):
        out.append(16*out[-1]+o.Q*o.complement_force(n))
    return tuple(out)
