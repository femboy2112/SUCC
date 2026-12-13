"""Finite controls for QUANTITATIVE.md. Python 3.10+, standard library only."""
from fractions import Fraction as F
from itertools import permutations
from math import gcd, prod
import json

if not __debug__:
    raise RuntimeError("Run without -O so all assertions are active")


def val(x, p):
    assert x
    if p == 2:
        return (x & -x).bit_length() - 1
    j = 0
    while x % p == 0:
        x //= p
        j += 1
    return j


def cluster(events, L, R):
    """Trim singleton disagreements and join close neighbors."""
    spans = []
    for j in events:
        if spans and (j - spans[-1][1]) * 128 * R <= L:
            spans[-1][1] = j + 1
        else:
            spans.append([j, j + 1])
    l = L
    if spans and (L - spans[-1][1]) * 128 * R <= L:
        l = spans.pop()[0]
    gaps = [b[0] - a[0] for a, b in zip(spans, spans[1:] + [[l, l]])]
    assert all(t * 128 * R > L for t in gaps)
    return l, spans


def row(x, p, L):
    orbit = [x]
    for _ in range(L+p):
        a = orbit[-1]
        orbit.append((3*a+1)//2 if a & 1 else a//2)
    if orbit[L] == orbit[L+p]:
        return None
    w = [a & 1 for a in orbit]
    events = [j for j in range(L) if w[j] != w[j+p]]
    R = len(events)+1
    l, blocks = cluster(events, L, R)
    assert 128*R*(L-l+sum(b-a for a,b in blocks)-len(events)) <= L*len(events)

    def denom(i):
        return 2**p-3**sum(w[i:i+p])

    def z(i):
        return F(orbit[i]-orbit[i+p], denom(i))

    D = abs(denom(0)*prod(denom(a)*denom(b) for a,b in blocks))
    X = 3**sum(w[:l])*D*z(0)
    U = []
    for a,b in blocks:
        B = 2**(b-a)*z(b)-3**sum(w[a:b])*z(a)
        u = 2**a * 3**sum(w[b:l]) * D * B
        assert u.denominator == 1 and val(u.numerator, 2) == a
        U.append(u.numerator)
    Z = 2**l*D*z(l)
    assert X.denominator == Z.denominator == 1
    assert X + sum(U) == Z and Z and X
    assert val(Z.numerator, 2) >= l
    return [X.numerator] + U


def floor_ratio(num, den, H, B):
    """Floor of B log_H(num/den), via integer powers."""
    assert num >= den > 0 and H > 1
    left, right = num**B, den**B
    low, high = 0, 1
    while right * H**high <= left:
        high *= 2
    while high - low > 1:
        mid = (low+high)//2
        if right*H**mid <= left:
            low = mid
        else:
            high = mid
    assert right*H**low <= left < right*H**(low+1)
    return low


def profile(y):
    a = gcd(*y)
    u = [v//a for v in y]
    H = max(map(abs, u))
    d = len(y)
    B = 128*d
    m = []
    for ratios in ([(H, abs(v)) for v in u],
                   [(2**val(v, 2), 1) for v in [sum(u)] + u[1:]],
                   [(3**val(v, 3), 1) for v in u]):
        vals = [floor_ratio(n, b, H, B) for n, b in ratios]
        assert vals[0]+sum(abs(t-s) for s,t in zip(vals, vals[1:])) <= 10000*d
        m.extend(vals)
    target = B*d+B//32
    if sum(m) < target:
        return None
    original = m[:]
    debt = sum(m)-target
    for j,v in enumerate(m):
        cut = min(v, debt)
        debt -= cut
        m[j] -= cut
    assert sum(m) == target and all(0 <= c <= z for c,z in zip(m,original))
    return m


def raw(y):
    """Product at the three places with the exceptional sum at two."""
    return F(prod(map(abs,y)), 2**sum(val(v,2) for v in [sum(y)]+y[1:]) *
             3**sum(val(v,3) for v in y))


def det_check(rows):
    terms = []
    for p in permutations(range(len(rows))):
        swaps = sum(i>j for a,i in enumerate(p) for j in p[a+1:])
        terms.append((-1)**swaps*prod(v[j] for v,j in zip(rows,p)))
    least = min(val(x,2) for x in terms)
    if sum(val(x,2) == least for x in terms) != 1:
        return None
    assert val(sum(terms),2) == least
    return least


def main():
    valid = merged = 0
    for x in range(-25,100):
        for p in range(1,9):
            for L in (8,16,32,64):
                witness = row(x,p,L)
                if witness is None:
                    merged += 1
                    continue
                assert raw([35*a for a in witness]) == 35**len(witness)*raw(witness)
                valid += 1
    for p in (7, 39, 101):
        assert row((2**1024)-1,p,512) is not None
    assert row(1,2,8) is None and row(-1,1,8) is None
    # Artificial sparse cuts close to the merge and trailing thresholds.
    l, intervals = cluster([1,18,36,37,120,16200,16368],16384,8)
    assert l == 16368 and intervals == [[1,19],[36,38],[120,121],[16200,16201]]
    # Small arithmetic vector has a deficit but misses the height threshold.
    good = [3**5,13]
    assert sum(good) == 2**8 and raw(good) == F(13,256)
    assert raw(good)**4 <= F(1, 2**8) and max(good) < 2**64
    mesh = profile(good)
    assert mesh and profile([3**5,15]) is None
    # Large-height control, insufficient product deficit. Do not infer
    # that any particular large exceptional scale exists.
    large = [3**200, 2**320-3**200]
    assert max(large) > 2**64 and profile(large) is None
    # Formal rows isolated from the orbit tests. Valuations alone are varied.
    scales = (4,4*3072,4*3072**2)
    rows = [[3,5 << (L//4),1 << L] for L in scales]
    det = det_check(rows)
    assert det == 4+scales[1]//4 and det_check([rows[0]]*3) is None
    assert 3**5 < 2**8 and F(5,8)+F(6,128)+F(1,256)+F(1,512) < F(11,16)
    for d in range(2,257):
        assert 10**9 * 2**(2*d)*d**14*32**3*(96*(d+1))**2 < 2**(60*d)
        assert 4096*d*d > 5*32*d*d and 60*128*d+d < 10000*d
        assert d*d*(1024*d-1).bit_length() <= 2**(20*d)
    return dict(nonmerged_rows=valid, excluded_merged_rows=merged,
                signed_seed_range=[-25,99], lags=[1,8], windows=[8,16,32,64],
                mersenne_holdout_lags=[7,39,101],
                formal_joined=intervals, formal_cut=l, formal_mesh=mesh,
                raw_deficit_control=str(raw(good)), formal_determinant_v2=det,
                mutations=["changed sum rejected","repeated rows rejected",
                           "large height alone rejected"],
                scope="Exact finite interfaces only. No large EF witness or infinite conclusion.")


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
