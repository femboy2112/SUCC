"""Deterministic checks for UC-J. No floating point, zeros or digit tables."""
from fractions import Fraction as F
from itertools import accumulate
from collections import Counter
import json


def odd(y, q=3):
    z = q*y+1
    a = (z & -z).bit_length()-1
    return z >> a, a


def words(m, cap, low=0, w=()):
    if len(w) == m:
        yield w
        return
    for a in range(1, cap-low-(m-len(w))+2):
        yield from words(m, cap, low+a, w+(a,))


def code(w, q=3):
    b, c, k = 1, 0, 0
    for a in w:
        b, c, k = q*b, q*c+(1 << k), k+a
    p = 2 << k
    r = ((p//2-c)*pow(b, -1, p)) % p
    return b, c, k, r


def aperture(m, h):
    # All positive odd labels in [h,8h). Wind through m, using no logs.
    cap = (8*(3*h+1)**m // h**m).bit_length()-1
    direct = {}
    for x in range(h|1, 8*h, 2):
        y, k, gate, above = x, 0, True, True
        for i in range(1, m+1):
            y, a = odd(y)
            k += a
            gate &= (h**(i+1)<<k) <= (3*h+1)**i*x
            above &= y >= h
        assert not above or gate
        if gate:
            direct[x] = (y, k, x < (2 << k), above)
    bank = {}
    for w in words(m, cap):
        b, c, k, r = code(w)
        for x in range(r, 8*h, 2 << k):
            if x < h or any((h**(i+1)<<ki) > (3*h+1)**i*x
                            for i, ki in enumerate(accumulate(w), 1)):
                continue
            assert x not in bank
            above = all(code(w[:i])[0]*x+code(w[:i])[1] >= (h<<ki)
                        for i, ki in enumerate(accumulate(w), 1))
            bank[x] = ((b*x+c)>>k, k, x==r, above)
    assert bank == direct
    mini = {x: y % 3**m for x, (y, k, a, g) in bank.items() if a and g}
    return dict(m=m, H=h, gate=len(bank), true=sum(t[3] for t in bank.values()),
                minimal_true=len(mini), max_residue_load=max(Counter(mini.values()).values(),default=0),
                raw_odd_weight_floor_2pow64=int((1<<64)*sum((F(1,(2*x-1)**2) for x in mini),F(0))))


def pressure(m):
    # Entire gaps by geometric progression modulo the exact order, base two.
    rows = [[F(1)]]
    for i in range(1, m+1):
        b, period = 3**i, 2*3**(i-1)
        row = [F(0)]*b
        for a in range(1, period+1):
            f = F(3 << (period-a), (1<<period)-1)
            for z, p in enumerate(rows[-1]):
                row[((3*z+1)*pow(2,-a,b))%b] += p*f
        assert sum(row) == b
        rows.append(row)
    return rows


def splits(m):
    rows = pressure(m)
    edges = Counter()
    caps = Counter()
    n = 0
    for k in range(1, m+1):
        for w in words(k, 3*k+2):
            b, c, K, x = code(w)
            z = c*pow(2,-K,b)%b
            y = x
            for a in w:
                y, aa = odd(y)
                assert a == aa
            assert y% b == z
            l = [F(1)]+[F(3**i, 1<<ki) for i,ki in enumerate(accumulate(w),1)]
            j = l.index(min(l))
            u, v = w[:j], w[j:]
            bv, cv, kv, _ = code(v)
            bu, cu, ku, _ = code(u)
            assert (z*(1<<kv)-cv)%bv == 0
            assert ((z*(1<<kv)-cv)//bv - cu*pow(2,-ku,bu)) % bu == 0
            if j == k:
                assert c*3 <= k*(1<<K)
                caps[k,z] += l[k]
            edges[k,z] += l[k]
            n += 1
    for (k,z), val in caps.items():
        assert val <= (10*k+1)*(1+F(k,3))+1
    for (k,z), val in edges.items():
        assert val <= rows[k][z]
    return dict(words=n, prefix_min_cells=len(caps), all_cells=len(edges),
                exact_pressure_at_minus_one=str(rows[-1][-1]))


def bounds(h, m, depth=36):
    # Enclose all lifts. Uniform upper weight 8/27 (x-1/2)^(-2).
    total = F(0)
    for d in range(depth):
        left = h << d
        counts = [1]
        for i in range(1,m+1):
            last = ((3*h+1)**i*(2*left)//h**(i+1)).bit_length()-1
            counts = list(accumulate([0]+counts+[0]*(last-len(counts))))[:last+1]
        num = sum(c*((left+(2<<k)-1)//(2<<k)) for k,c in enumerate(counts))
        total += min((left+1)//2, num)*F(32,27*(2*left-1)**2)
    return total + F(16,27*(2*(h<<depth)-3))


def controls():
    for q, seed, period in [(3,1,1),(3,-1,1),(3,-5,2),(3,-17,7),(5,13,3)]:
        y, w = seed, []
        for _ in range(period):
            y,a = odd(y,q)
            w.append(a)
        b,c,k,_ = code(w,q)
        assert y==seed and F(c,(1<<k)-b)==seed
    assert F(1,2**3-3)==F(1,5) and odd(5)==(1,4)
    for j in range(1,129):
        b,c,k,x = code((1,)*j)
        assert x==(2<<j)-1 and (b*x+c)>>j == 2*b-1
        assert ((x+1)&-(x+1)) == (2<<j)
        assert 3**j > 2**j and ((2*b-1)+1)%b==0
    assert odd(3)==(5,1) and odd(3,5)==(1,4)
    return dict(signed_and_mutant_cycles=5, long_prefixes=128, fractional="1/5",
                changed_source="3 -> 5 vs 3 -> 1")


def certificate():
    h = 8192
    largest = 0
    for x in range(1,h,2):
        y = x
        for i in range(1000):
            if y==1:
                largest = max(largest, i)
                break
            y,_ = odd(y)
        else:
            raise AssertionError(x)
    b,m = min((bounds(h,m),m) for m in range(1,16))
    assert b < F(24,10**6)
    return dict(H=h, verified_odd=h//2,max_odd_hit=largest, m=m,
                shell_depth=36, exact_bound=str(b), upper_in_1e_minus_12=-(-b.numerator*10**12//b.denominator))


if __name__=='__main__':
    print(json.dumps(dict(windows=[aperture(i,3**(i-1)) for i in range(2,9)],
                          splits=splits(6), hostile=controls(), certificate=certificate()), indent=2))
