"""Exact ordered CRT shadows of the native BBP source; no pi digit oracle."""
from fractions import Fraction as Q
from collections import defaultdict
from math import gcd, lcm
import json
from pathlib import Path

B = 16


def lanes(n):
    if n < 1:
        raise ValueError("positive source tick required")
    return ((4,16*(8*n-7)),(-2,16*(8*n-4)),
            (-1,16*(8*n-3)),(-1,16*(8*n-2)))


def native_force(n):
    return sum((Q(a,d) for a,d in lanes(n)), Q())


def powers(d):
    """Prime powers of the unreduced positive lane denominator."""
    if d < 1:
        raise ValueError("positive denominator required")
    p = 2
    while p*p <= d:
        if d % p == 0:
            s, q = 0, 1
            while d % p == 0:
                d //= p
                s += 1
                q *= p
            yield p,s,q
        p += 1 if p == 2 else 2
    if d > 1:
        yield d,1,d


def lane_atoms(a,d):
    """Canonical real CRT lifts, including the signed integer carry."""
    out = {(p,s):Q((a*pow(d//q,-1,q))%q,q) for p,s,q in powers(d)}
    carry = Q(a,d)-sum(out.values(),Q())
    assert carry.denominator == 1
    out[("Z",0)] = carry
    return out


def tick_atoms(n):
    for lane,(a,d) in enumerate(lanes(n)):
        for (p,s),value in lane_atoms(a,d).items():
            yield (lane,p,s),value


def weight(n,j):
    return Q(B)**(n-j)


def completed_prefix(n,J):
    """All past atoms AND finite future shadows, retaining marked lane."""
    out = defaultdict(Q)
    for j in range(1,J+1):
        w = weight(n,j)
        for key,value in tick_atoms(j):
            out[key] += w*value
    return dict(out)


def direct_prefix(n,J):
    return sum((weight(n,j)*native_force(j) for j in range(1,J+1)),Q())


def absolute_remainder_bound(n,J):
    """Absolute sum of all CRT lifts at j>J, n<=J; includes carries."""
    if not 0 <= n <= J:
        raise ValueError("require 0 <= n <= J")
    A = 8*(7+(J+1).bit_length())+1
    return weight(n,J)*(Q(A,15)+Q(8,225))


def native_remainder_bound(n,J):
    """Signed native tail from j>J using the exact analytic kernel."""
    if not 0 <= n <= J:
        raise ValueError("require 0 <= n <= J")
    return weight(n,J)*Q(1,16*(8*J+1)*(8*J+2))


def shell_force(n,p,s):
    q = p**s
    v = Q()
    for a,d in lanes(n):
        if d%q == 0 and d%(p*q) != 0:
            v += Q((a*pow(d//q,-1,q))%q,q)
    return v


def order16(p):
    if p < 3 or p%2 == 0:
        raise ValueError("odd prime required")
    a,d = B%p,1
    while a != 1:
        a = a*B%p
        d += 1
        if d >= p:
            raise ValueError("prime required")
    return d


def periodic_shadow(force,T,initial=0):
    """Bounded backwards solution at tick zero for periodic real forcing."""
    if T <= 0:
        raise ValueError("positive period required")
    # Horner avoids repeated powers of B for large T.
    S = Q()
    for j in range(1,T+1):
        S = B*S+force(initial+j)
    return S/(B**T-1)


def integer_shadow_numerator(force,T):
    """Integer numerator in units of common denominator q is caller's job."""
    x = Q()
    for j in range(1,T+1):
        x = B*x+force(j)
    return x


def birth(n,q):
    if q < 9 or (q+7)%8:
        raise ValueError("use an even positive ternary depth")
    # Validate exact even ternary depth, not merely congruence.
    t=q
    while t%9==0:
        t//=9
    if t!=1:
        raise ValueError("use an even positive ternary depth")
    tau = (q+7)//8
    return weight(n,tau)*Q((4*pow(16,-1,q))%q,q)


def cohort_bank(S):
    return lcm(16,*(order16(p)*p**(2*s) for p,s in S))


def vacuum_labels(q,M,start):
    tau=(q+7)//8
    if start < tau or M < 1:
        raise ValueError("post-birth positive stride")
    a=pow(B,M,q)
    g=gcd(q,a-1)
    L=q//g
    v=4*pow(B,start-tau-1,q)%q
    vals=[]
    for _ in range(L):
        vals.append(v)
        v=v*a%q
    return g,L,vals


def harmonic_histogram(values,q,h=1):
    """Exact exponent histogram; no numerical cancellation inference."""
    out=defaultdict(int)
    for v in values:
        out[h*v%q]+=1
    return dict(sorted(out.items()))


def run():
    # Independently census the raw CRT lift, including negative integer carry.
    carries=0
    for n in range(1,258):
        atoms=dict(tick_atoms(n))
        assert sum(atoms.values(),Q())==native_force(n)
        carries += sum(v!=0 for k,v in atoms.items() if k[1]=="Z")
    splits=[]
    for n,J in [(0,19),(7,39),(16,47),(103,173)]:
        a=completed_prefix(n,J)
        assert sum(a.values(),Q())==direct_prefix(n,J)
        diff=direct_prefix(n,J+8)-direct_prefix(n,J)
        assert 0<diff<native_remainder_bound(n,J)
        absolute=sum(abs(v)*weight(n,j) for j in range(J+1,J+9)
                     for _,v in tick_atoms(j))
        assert absolute<absolute_remainder_bound(n,J)
        splits.append(dict(n=n,J=J,forms=len(a),absolute_bound=str(absolute_remainder_bound(n,J)),
                           native_bound=str(native_remainder_bound(n,J))))
    periods=[]
    for p,s in [(3,1),(5,1),(7,1),(7,2),(11,1),(17,1)]:
        q=p**s
        T=order16(p)*q*q
        f=lambda n:shell_force(n,p,s)
        x=integer_shadow_numerator(f,T)
        assert x.denominator==1
        t=x/(B**T-1)
        assert (B**T-1)*t==x
        # Source-derived shadow recurrence with an exact period, using
        # independent rotated polynomial numerator at one shifted tick.
        assert periodic_shadow(f,T,1)==B*t-f(1)
        periods.append(dict(p=p,s=s,period=T,integer_return=True,
                            shadow_period_divides_T=True))
    # Actual historical vacuum vs an adversarial coherent residual.
    vac=[]
    M=cohort_bank([(3,1)])
    for q in (81,729,6561):
        start=(q+7)//8+M
        g,L,vals=vacuum_labels(q,M,start)
        assert len(set(vals))==L
        assert sorted(vals)==list(range(vals[0]%g,q,g))
        H0=harmonic_histogram(vals,q)
        Hcancel=harmonic_histogram([v-v for v in vals],q)
        Hreinforce=harmonic_histogram([v+v for v in vals],q)
        assert Hcancel=={0:L}
        assert len(Hreinforce)==L
        vac.append(dict(q=q,M=M,g=g,L=L,uniform_coset=True,
                        cancellation_control=Hcancel,reinforcement_distinct=len(Hreinforce)))
    # The integer lift is invisible after its tick, visible before it.
    J=7
    assert weight(J-1,J)==Q(1,16) and weight(J,J)==1
    return dict(native_atom_ticks=257,nonzero_integer_lane_carries=carries,
                splits=splits,periodic_shells=periods,vacuum=vac,
                integer_lift_counterexample={"before": "1/16", "at":"0 mod 1"},
                swap_counterexample=str((B-1)*(Q(1,3)-Q(1,5))),
                claim="finite exact receipts; no asymptotic cancellation certificate")


if __name__=="__main__":
    result=run()
    print(json.dumps(result,indent=2,sort_keys=True))
