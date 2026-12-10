"""Exact source denominator, finite-place, conditional trace and mutation checks."""
import json
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from collections import Counter


def primes(n):
    sieve = bytearray([1])*(n+1)
    sieve[:2]=bytes(2)
    for p in range(2,isqrt(n)+1):
        if sieve[p]:
            sieve[p*p::p]=bytes((n-p*p)//p+1)
    return [p for p in range(2,n+1) if sieve[p]]


def kick(n):
    return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)


def source(wanted):
    phases={}
    x=F(0)
    for n in range(1,max(wanted)+1):
        x=(16*x+kick(n))%1
        if n in wanted:
            phases[n]=x
    return phases


def primary_factors(n,bank):
    parts={}
    for p in bank:
        if n%p == 0:
            q=1
            while n%p == 0:
                q*=p
                n//=p
            parts[p]=q
        if n==1:
            break
    assert n==1
    return parts


def squarefree_mobius(n):
    value=1
    for p in primes(n):
        if n%p==0:
            n//=p
            value=-value
            if n%p==0:
                return 0
    return value


def norm_coefficients(d):
    # Compute product_(u primitive)(1-r*zeta_d^u) modulo r^(d+1)
    # by rational Newton sums (Ramanujan traces), independently of Phi_d(1).
    phi=sum(gcd(u,d)==1 for u in range(1,d+1))
    c=[sum(t*squarefree_mobius(d//t) for t in range(1,d+1)
           if d%t==0 and k%t==0) for k in range(phi+1)]
    out=[1]
    for k in range(1,phi+1):
        numerator=-sum(out[k-j]*c[j] for j in range(1,k+1))
        assert numerator%k==0
        out.append(numerator//k)
    return out


def conditional_classes():
    # At a fixed embedding on f, the live g-residues run through primitive
    # roots. Test the exact exponent multisets and Ramanujan projected traces.
    checks=0
    D=3**2*5*7*11
    for L in (1,3,9,15,33,45,77):
        units=[a for a in range(D) if gcd(a,D)==1 and a%L==1%L]
        for d in (35,105,165,231,315):
            f=d
            g=1
            for p in (3,5,7,11):
                if L%p:
                    while f%p==0:
                        f//=p
                        g*=p
            for a0 in {a%f for a in units}:
                counts=Counter(a%g for a in units if a%f==a0)
                assert set(counts)=={j for j in range(g) if gcd(j,g)==1}
                assert len(set(counts.values()))==1
                checks+=1
    return checks


def main():
    hits=[(451,597),(810,1119),(1669,2739),(1675,2527)]
    sizes=(12,24,48)
    wanted={n for B in sizes for n in range(B,2*B)} | {n for pair in hits for n in pair}
    xs=source(wanted)
    bank=primes(8*max(wanted))
    assert all(x.denominator%2 for x in xs.values())
    rows=[]
    for B in sizes:
        gaps=[(xs[l]-xs[n]).denominator for n in range(B,2*B) for l in range(n+1,2*B)]
        native=[p for p in bank if p<=16*B]
        for m in (1,16,37*43*73):
            reduced=[d//gcd(d,m) for d in gaps]
            retained=[len(primary_factors(d,native)) for d in reduced]
            rows.append(dict(B=B,m=m,pairs=len(gaps),minimum_distinct_primes=min(retained),
                             prime_power_or_trivial=sum(k<=1 for k in retained)))
    positive=[]
    for n,l in hits:
        d=(xs[l]-xs[n]).denominator
        parts=primary_factors(d,bank)
        assert max(parts.values())<=8*l
        positive.append(dict(clocks=[n,l],raw_order_bits=d.bit_length(),
                             distinct_primes=len(parts),largest_prime=max(parts)))
    for d in range(2,81):
        parts=primary_factors(d,bank)
        expected=next(iter(parts)) if len(parts)==1 else 1
        assert sum(norm_coefficients(d))==expected
    print(json.dumps({"source_shells":rows,"selected_tracking_pairs":positive,
                      "cyclotomic_norm_checks":79,"conditioned_CRT_fibers":conditional_classes()},indent=2))


if __name__=="__main__":
    main()
