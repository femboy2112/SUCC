"""Exact two-place moving-center, winding CRT and coherent-offset tests."""
from fractions import Fraction as F
from functools import lru_cache
from math import ceil, comb, factorial, floor, gcd, lcm, prod
import json


def valuation2(x):
    x = F(x)
    if x == 0:
        raise ValueError("valuation requires a nonzero input")
    lo = abs(x.numerator) & -abs(x.numerator)
    den = x.denominator & -x.denominator
    return lo.bit_length() - den.bit_length()


def residue(x, mod):
    x = F(x)
    return x.numerator * pow(x.denominator, -1, mod) % mod


@lru_cache(None)
def force(n):
    return (F(4, 8*n-7) - F(2, 8*n-4)
            - F(1, 8*n-3) - F(1, 8*n-2))


def circle(x):
    return min(x % 1, (-x) % 1)


def tent(x):
    return 16*max(0, 1-16*circle(x))-1


def replay(last):
    states = [F(0)]
    history = [1]
    anchors = [F(0)]
    keys = [0]
    kicks = [0]
    for n in range(1, last+1):
        u = 16*states[-1]+force(n)
        h = lcm(history[-1], 3, 2*n-1)
        k = floor(h*(u % 1))
        a = u % 1 - F(k, h)
        # The local transducer differs from the original by 3 only at clock 1.
        c = h*(16*anchors[-1] + force(n) - 3*(n == 1) - a)
        assert c.denominator == 1
        assert (16*(h//history[-1])*keys[-1]+int(c)) % h == k
        states.append(u)
        history.append(h)
        anchors.append(a)
        keys.append(k)
        kicks.append(int(c))
    return states, history, anchors, keys, kicks


@lru_cache(None)
def center(n, m):
    row = [16*force(n+2*i+1)+force(n+2*i+2) for i in range(m)]
    ans = F(0)
    for j in range(m):
        ans += row[0] / (255**(j+1))
        row = [v-u for u, v in zip(row, row[1:])]
    return ans


def raw_difference(arr, n, m):
    return sum((-1)**(m-i)*comb(m, i)*arr[n+2*i] for i in range(m+1))


def certified_theta(n, h, terms):
    known = sum((force(n+j)-force(n+h+j))/16**j for j in range(1, terms+1))
    return known, known + F(1, 16**terms*(8*(n+terms)+1)**2)


def counts_in_tube(H, period, r0, center_value, eps):
    """Intervals in integer R space; R always ranges from 0 to H-1."""
    c = center_value % 1
    out = 0
    for lift in (-1, 0, 1):
        left = max(0, ceil(H*(c+lift-eps)))
        right = min(H-1, floor(H*(c+lift+eps)))
        if left <= right:
            out += max(0, (right-r0)//period - ceil(F(left-r0, period)) + 1)
    return out


def crt_pair(Rd, d, Rq, q):
    return Rd + d*((Rq-Rd)*pow(d, -1, q) % q)


def selected_exclusion_shell(B, H, keys):
    """Retrospective exact cost of disproving a hit from its two remainders."""
    W = B.bit_length()
    orders = []
    tracked = 0
    zero_at_log = 0
    # Recover the moving-center prediction separately from the original two taps.
    for n in range(B, 2*B-2):
        for h in range(2, 2*B-n, 2):
            l = n+h
            ring = H[l]
            R = (keys[l]-ring//H[n]*keys[n]) % ring
            d = ring//H[n]*gcd(H[n], 16**h-1)
            target = (force(n+1)-force(l+1))/15
            radius = F(h, B**3*W)
            if circle(F(R, ring)-target) <= radius:
                tracked += 1
                continue

            def has_candidate(m):
                # Legendre: v2((m+1)!) = m+1 - popcount(m+1).
                kappa = 3*m+1-(m+1).bit_count()+valuation2(h)
                period = d << (kappa+1)
                return counts_in_tube(ring,period,R % period,target,radius)>0

            zero_at_log += not has_candidate(W)
            lo, hi = 0, 1
            while has_candidate(hi):
                hi *= 2
            while hi-lo > 1:
                m = (hi+lo)//2
                if has_candidate(m):
                    lo = m
                else:
                    hi = m
            assert not has_candidate(hi) and (hi==1 or has_candidate(hi-1))
            orders.append(hi)
    orders.sort()
    return {"pairs":len(orders)+tracked, "tracked":tracked,
            "excluded_by_order_B_bit_length":zero_at_log,
            "first_excluding_order_min_lower_median_max":
                [orders[0],orders[(len(orders)-1)//2],orders[-1]]}


def main():
    u, H, a, k, kick = replay(280)
    identities = centers = odd = binary = lost_winding = bad_orientation = 0
    counts = {}
    # Controls use separate injection-only and full unwrapped calculations.
    for B in (11, 29, 53):
        for n in range(B, 2*B-2, 3):
            for h in range(2, min(2*B-n, 12), 2):
                l = n+h
                R = (k[l]-(H[l]//H[n])*k[n]) % H[l]
                Fhead = sum(16**(l-i)*(H[l]//H[i])*kick[i]
                            for i in range(n+1, l+1))
                d = H[l]//H[n]*gcd(H[n], 16**h-1)
                assert R % d == Fhead % d
                odd += 1
                w = u[l]-u[n]-(a[l]-a[n])-F(R, H[l])
                assert w.denominator == 1
                for m in (1, 2, 4, 7):
                    c = center(n,m)-center(l,m)
                    exact = u[l]-u[n]-c
                    comparison = F(raw_difference(u,l,m)-raw_difference(u,n,m), 255**m)
                    assert exact == comparison
                    identities += 1
                    kap = 2*m+valuation2(factorial(m+1))+valuation2(h)
                    assert valuation2(exact) == kap
                    Q = 2**(kap+1)
                    rhs = H[l]*(2**kap-w-a[l]+a[n]+c)
                    r0 = crt_pair(Fhead % d, d, residue(rhs,Q), Q)
                    assert R % (d*Q) == r0
                    binary += 1
                    lost_winding += (R % Q != residue(rhs+H[l]*w,Q))
                    bad_orientation += (R % Q != residue(rhs-2*H[l]*c,Q))
                    eps = F(h, B**3*B.bit_length())
                    amount = counts_in_tube(H[l], d*Q, r0, c, eps)
                    assert abs(amount - 2*eps*F(H[l],d*Q)) <= 2
                    if m == 7:
                        counts.setdefault(str(B), []).append(amount.bit_length())
                    low, high = certified_theta(n,h,35)
                    next_c = center(n,m+1)-center(l,m+1)
                    assert min(c,next_c) < low < high < max(c,next_c)
                    bound = F(factorial(m+2)*8*h*16**m,
                              255**m*prod(8*n+i for i in range(1,m+4)))
                    assert max(abs(c-low), abs(c-high)) < bound
                    centers += 1

    # Enumerate the full old carry (including required binary lifts) cheaply.
    aggregate_checks = 0
    lifted_fiber = 0
    worst_brute = 0
    for B in (3,4,5,6):
        base = H[B]
        for n in range(B,2*B-1):
            for h in range(1,2*B-n):
                l=n+h
                t=F(k[l],H[l])-F(k[n],H[n])
                N=base//gcd(base,16**h-1)
                shifted=[(t+F(16**(n-B)*(16**h-1)*j,base)) % 1
                         for j in range(base)]
                observed=sum(map(tent, shifted), F(0))/base
                width=circle(F(N,16))
                predicted=F(256,N*N)*(max(0,width-circle(N*t))-width**2)
                assert observed == predicted
                for x,width_t in ((center(n,2)-center(l,2),F(1,17)), (F(0),F(1,8))):
                    success=sum(circle(y-x)<=width_t for y in shifted)
                    assert abs(F(success,base)-2*width_t) <= F(2,N)
                aggregate_checks += 1
                if n!=B or h%2:
                    continue
                m=2
                kap=2*m+valuation2(factorial(m+1))+valuation2(h)
                Q=2**(kap+1)
                R=(k[l]-(H[l]//base)*k[n])%H[l]
                w0=u[l]-u[n]-(a[l]-a[n])-F(R,H[l])
                c=center(n,m)-center(l,m)
                d=H[l]//N
                rhs=H[l]*(2**kap-w0-a[l]+a[n]+c)
                r0=crt_pair(R%d,d,residue(rhs,Q),Q)
                expected=set(range(r0,H[l],d*Q))
                actual=set()
                for j,y in enumerate(shifted):
                    lift=F(Q*(j*pow(Q,-1,base)%base),base)
                    walk=u[l]-u[n]+(16**h-1)*lift
                    assert valuation2(walk-c)==kap
                    w=walk-(a[l]-a[n])-y
                    assert w.denominator==1
                    if int(w-w0)%Q==0:
                        actual.add(int(H[l]*y))
                assert actual==expected
                for x in (c,F(0),F(1,3)):
                    for width_t in (F(1,17),F(1,8)):
                        matched=sum(circle(F(y,H[l])-x)<=width_t for y in actual)
                        assert matched==counts_in_tube(H[l],d*Q,r0,x,width_t)
                        lifted_fiber+=1
                worst_brute=max(worst_brute,base)
    assert lost_winding and bad_orientation
    print(json.dumps({
        "selected_finite_exclusion":{str(B):selected_exclusion_shell(B,H,k)
                                    for B in (41,83,137)},
        "actual_lag_carry_checks":odd,"selected_binary_CRT_checks":binary,
        "fresh_and_unwrapped_identities":identities,
        "rational_tail_brackets_and_beta_bounds":centers,
        "dropping_winding_detected":lost_winding,"reversing_center_detected":bad_orientation,
        "order_7_tube_candidate_count_bit_lengths":{b:[min(xs),max(xs)] for b,xs in counts.items()},
        "exact_old_carry_tent_means":aggregate_checks,"lifted_fiber_tube_counts":lifted_fiber,
        "largest_exhaustively_enumerated_old_grid":worst_brute
    },indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
