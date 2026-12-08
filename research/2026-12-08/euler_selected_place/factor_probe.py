"""Exact arithmetic checks of the divisor and period gradings of x -> 16x."""
from fractions import Fraction as F
from math import gcd, prod
import json


def factor(n):
    result = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            result[p] = result.get(p,0)+1
            n //= p
        p = 3 if p == 2 else p+2
    if n > 1:
        result[n] = 1
    return result


def divisors(factors):
    ds = [1]
    for p,k in factors.items():
        ds = [d*p**a for d in ds for a in range(k+1)]
    return ds


def phi(d):
    return prod((p-1)*p**(a-1) for p,a in factor(d).items())


def period(d,s):
    return next(k for k in range(1,s+1) if (16**k-1)%d == 0)


def main():
    rows = []
    for s in range(1,13):
        q = 16**s-1
        fs = factor(q)
        bank = divisors(fs)
        for w in (-1,0,2,3):
            point_total = sum(phi(d)*F(d)**(-w) for d in bank)
            local = prod(1+sum((p-1)*p**(a-1)*F(p)**(-a*w)
                               for a in range(1,k+1)) for p,k in fs.items())
            assert point_total == local
        cycles = {}
        for d in bank:
            k = period(d,s)
            assert phi(d)%k == 0
            cycles[k] = cycles.get(k,0) + phi(d)//k
        assert sum(k*c for k,c in cycles.items()) == q
        if s <= 3:
            census = {}
            for j in range(q):
                d = q//gcd(j,q)
                k = period(d,s)
                census[k] = census.get(k,0)+1
            assert census == {k:k*v for k,v in cycles.items()}
        rows.append([s,q,cycles[s]])
    for A in (0,1,2):
        for s in (1,2):
            N = 16**A*(16**s-1)
            for d in range(1,min(401,N+10)):
                e = d
                a = 0
                while e%2 == 0:
                    e //= 2
                    a += 1
                assert (N%d==0) == ((a+3)//4<=A and (16**s-1)%e==0)
    # Compare equal-denominator grading with a direct finite sum of preperiods.
    x = F(1,4)
    u = F(2,3)
    for A in (1,3,7):
        finite = sum(u**((a+3)//4)*x**a for a in range(4*A+1))
        packed = 1+u*sum(x**k for k in range(1,5))*sum((u*x**4)**i for i in range(A))
        assert finite == packed
    assert F(1,12)*(1+14)/(1-16) == -F(1,12)
    interaction = []
    for d,s in ((37,9),(73,9),(43,7),(37*73,9),(37*43,63)):
        h=period(d,s)
        assert pow(16,h,d)==1
        cycles=phi(d)//h
        interaction.append((d,h,cycles))
    assert [count for _,_,count in interaction] == [4,8,6,288,24]
    print(json.dumps({"finite_dirichlet_products":48, "period_fixed_points_primitive_cycles":rows,
                      "dyadic_ladder_checks":3, "prime_grid_cycles":interaction, "all_points_at_one_tick":15},indent=2))


if __name__ == "__main__":
    main()
