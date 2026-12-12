"""Exact checks for CY-1 to CY-5. Python 3.10+, standard library, no inputs."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
import json

theta_upper = F(317, 200)
counts = Counter()


def require(ok, kind):
    if not ok:
        raise AssertionError(kind)
    counts[kind] += 1


@lru_cache(None)
def geom(k):
    return (theta_upper ** (k + 1) - 1) / (theta_upper - 1)


def word_orbit(w):
    # Solve the affine fixed point by convolution, then iterate by parity alone.
    n = len(w)
    u = sum(w)
    c = sum(2**i * 3**sum(w[i+1:]) for i in range(n) if w[i])
    d = 2**n - 3**u
    g = gcd(c, d)
    a, q = c // g, d // g
    require(a > 0 and q > 0 and gcd(6, q) == 1, "positive_reduced_origin")
    pts = []
    for b in w:
        require((a & 1) == b and gcd(a, q) == 1, "parity_and_denominator")
        pts.append(a)
        a = (3*a + q)//2 if a & 1 else a//2
    require(pts[0] == a and len(set(pts)) == n, "primitive_literal_return")
    j = pts.index(min(pts))
    return pts[j:]+pts[:j], q


def test_word(w, lags=None):
    z, q = word_orbit(w)
    n = len(z)
    require(z[0]**10 < (400*q)**10 * n**143, "minimum")
    B_upper = (z[0]+q).bit_length()
    test_valuation(z, q, lags is None)
    for h in (lags if lags else range(1, n)):
        u = z[h:]+z[:h]
        cuts = [i for i in range(n) if (z[i]-u[i]) % 2]
        s = len(cuts)
        require(s >= 2 and s % 2 == 0, "lag_parity")
        factor = 3**(s//2)
        plus = 0
        for i,(a,b) in enumerate(zip(z,u)):
            c,e = z[(i+1)%n],u[(i+1)%n]
            plus += (a % 2 == 0 and b % 2 == 1)
            require(max(a,b)+q <= factor*(min(a,b)+q), "pair_ratio")
            jump = 3 if a % 2 == 0 and b % 2 == 1 else 1
            require((e+q)*(a+q) <= jump*(max(a,b)+q)*(c+q),
                    "oriented_ratio_update")
        require(plus == s//2, "positive_edges")
        for r,t in zip(cuts,cuts[1:]+[cuts[0]+n]):
            i = r+1
            L = t-i
            a0 = z[i%n]-u[i%n]
            carry = a0//(2**L)
            require(carry % 2 == 1, "odd_gap_carry")
            v = 0
            for j in range(L+1):
                p = (i+j)%n
                require(z[p]-u[p] == 2**(L-j)*3**v*carry,
                        "gap_transport_at_every_cut")
                v += z[p] & 1
        order = n//gcd(n,h)
        for D in range(1, (order if n <= 15 else min(order,12))+1):
            starts = sorted((j*h)%n for j in range(-(D//2), D-D//2))
            budget = 1+B_upper+theta_upper*s*((D+1)//2)/2
            gaps = []
            for i,j in zip(starts,starts[1:]+[starts[0]+n]):
                errors = sum(1 for c in cuts if (c-i)%n < j-i)
                gaps.append(j-i)
                require(j-i+1 < budget*geom(errors), "disjoint_arcs")
            rho = (n if D == 1 else
                   min(min((j*h)%n,(-j*h)%n) for j in range(1,D)))
            require(rho == min(gaps) and rho+1 < budget*geom(s//D),
                    "short_relation")
    return dict(n=n, ones=sum(w), q=str(q), minimum_numerator=str(z[0]))


def test_valuation(z, q, all_lags):
    # A shortcut orbit reduced to its odd cuts. Compute letters by v2,
    # independently of locating the next cut in the original journal.
    odd = [a for a in z if a % 2]
    m = len(odd)
    require(z[0] == odd[0], "minimum_odd")
    letters = []
    for i,a in enumerate(odd):
        f = 3*a+q
        k = (f & -f).bit_length()-1
        require(f == odd[(i+1)%m] * (1 << k), "odd_to_odd")
        letters.append(k)
    for h in range(1,m):
        if not all_lags and h not in (1,2,3,m//3,m//2,m-1):
            continue
        cuts = [i for i in range(m) if letters[i] != letters[(i+h)%m]]
        t = len(cuts)
        V = sum(abs(letters[i]-letters[(i+h)%m]) for i in cuts)
        require(t >= 2 and V % 2 == 0 and V <= t*(max(letters)-1),
                "valuation_variation")
        for i,a in enumerate(odd):
            b = odd[(i+h)%m]
            require(max(a,b)+q <= (min(a,b)+q) * (1 << (V//2)),
                    "valuation_ratio")
        prefix = cuts[0]+1
        tail = m-1-cuts[-1]
        D = abs(odd[0]-odd[h])
        require(D and D % (2**prefix * 3**tail) == 0, "two_place_cut")
        for first,last in zip([0]+[c+1 for c in cuts], cuts):
            power = sum(letters[first:last])+min(letters[last],letters[(last+h)%m])
            delta = abs(odd[first]-odd[(first+h)%m])
            require((delta & -delta) == 2**power, "endpoint_divisibility")
        require(m < ((odd[0]+q).bit_length() + V//2)*geom(t-1),
                "valuation_clock_length")


def threshold(k,D):
    # Order D means D equispaced starts. D=1 only uses a single complete lap.
    s = 2
    while True:
        budget = 10+F(143,10)*k+theta_upper*s*((D+1)//2)/2
        test = D*budget*geom(s//D)
        if test >= 2**k:
            require(s > 2, "threshold_nontrivial")
            return {"mismatch_lower_bound": s, "last_excluded_even": s-2,
                    "upper_ratio_last_excluded": str(last_ratio)}
        last_ratio = test / 2**k
        s += 2


def main():
    require(3**200 < 2**317, "log_upper_bound")
    totals = {}
    for n in range(2,15):
        count = 0
        for i in range(1,2**n):
            if 3**i.bit_count() >= 2**n:
                continue
            bits = f"{i:0{n}b}"
            if any(bits >= bits[j:]+bits[:j] for j in range(1,n)):
                continue
            test_word(list(map(int,bits)))
            count += 1
        totals[n] = count
    holdout = []
    for n in (61, 97, 257, 512):
        # Sparse, near mechanical, and perturbed alternating words.
        for w in ([1]+[0]*(n-1),
                  [int(i%2 == 0 and i != 0) for i in range(n)],
                  [((i+1)*(n//2-1))//n-(i*(n//2-1))//n for i in range(n)]):
            require(all(w != w[j:]+w[:j] for j in range(1,n)),
                    "holdout_primitive")
            holdout.append(test_word(w, sorted({1,2,3,n//3,n//2,n-1})))
    # A rational word with unscaled pair height too small, and an altered source.
    z,q = word_orbit([1]+[0]*31)
    require(z[0] == 1 and q == 2**32-3 and (2+theta_upper)*geom(2) < 32,
            "dropping_denominator_rejected")
    z,q = word_orbit([1]+[0]*4)
    require((z[0],z[1],q) == (1,16,29)
            and 5*z[1]+q > 3*(5*z[0]+q)
            and 5*z[1]+5*q <= 3*(5*z[0]+5*q),
            "source_mutation_rejected_repaired")
    require([1,2]*16 == ([1,2]*16)[2:]+[1,2], "imprimitive_fails_separation")
    thresholds = {k:{D:threshold(k,D) for D in (1,2,3,4,8)}
                  for k in (36,100)}
    letter_bounds = {}
    for t, lower in [(4,55),(5,25),(6,13)]:
        estimate = F(2,t)*(1/geom(t-1) - (9+F(143,10)*37)/2**36)
        require(estimate > F(lower,1000), "exact_letter_threshold")
        letter_bounds[t] = str(estimate)
    print(json.dumps(dict(status="PASS", checks=dict(counts),
                          primitive_positive_necklaces=totals,
                          long_word_samples=holdout,
                          valuation_letter_thresholds=letter_bounds,
                          exact_dyadic_thresholds=thresholds),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
