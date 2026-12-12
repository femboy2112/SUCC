"""ST11-14. Check literal and alternative label laws by integer and rational cuts."""
from fractions import Fraction as Q
from math import isqrt
from hashlib import sha256
import json
from fold import pole, area

B = 16


def marks(k, clock):
    s = 8*k+1
    if clock == "adjacent":
        for j, c in enumerate((4, 4, 4, 2, 1)):
            yield from [Q(1, (s+j)*(s+j+1))]*c
    else:
        for j, c in zip((3, 4, 5), (6, 4, 5)):
            yield from [Q(1, s*(s+j))]*c


def rank(k, clock, label, u):
    """Translate uniform suffix u using the clock and the slot."""
    slots = list(marks(k, clock))
    low = sum(pole(i+1)/B**(i+1) for i in range(k))
    high = low+Q(1, B**k)
    w = Q(1, B**(k+1))
    hit = u < slots[label]
    if hit:
        return low+w*(sum(slots[:label])+u), True
    return high-w*(label-sum(slots[:label])+u-slots[label]), False


def inverse(z, clock):
    low, high = Q(0), Q(1)
    for k in range(64):
        w = Q(1, B**(k+1))
        for label, g in enumerate(marks(k, clock)):
            if z < low+w*g:
                return k, label, (z-low)/w, True
            if z > high-w*(1-g):
                return k, label, (high-z)/w+g, False
            low += w*g
            high -= w*(1-g)
    raise ValueError("endpoint or budget")


def coupling():
    n = diff = 0
    low = Q(0)
    for k in range(16):
        assert area(Q(1), k, True)/4 == pole(k+1)/B**(k+1)
        end = low+pole(k+1)/B**(k+1)
        for clock, other in (("adjacent", "gap"), ("gap", "adjacent")):
            for j, q in enumerate(marks(k, clock)):
                for u in (q/3, (1+q)/2):
                    z, hit = rank(k, clock, j, u)
                    assert (low < z < end) == hit
                    assert inverse(z, clock) == (k, j, u, hit)
                    a, i, t, click = inverse(z, other)
                    assert hit == click and (not hit or a == k)
                    assert rank(a, other, i, t) == (z, click)
                    diff += i != j
                    n += 1
        low = end
    assert diff
    return dict(ranks=n, changed_labels=diff)


def residual(n, clock):
    # V-02 after removing just the all-zero cylinder. Give directed bounds
    # for W_n including that cylinder using 0 < T_n < 1/(8n+1)^2.
    scale = 10**9
    lo = slots = 0
    for k in range(n):
        qs = list(marks(k, clock))
        assert sum(qs) == pole(k+1)
        for q in qs:
            d = q.denominator
            t = pow(B, n-k-1, d)
            lo += (t*(d-t)*scale)//(d*d)
            slots += 1
            assert (t+(-t % d)) % d == 0
            assert t*(d-t) == (-t % d)*(d-(-t % d))
    return lo, lo+slots+scale//(8*n+1)**2+1


def prime(p):
    return p >= 2 and all(p % a for a in range(2, isqrt(p)+1))


def directed(b, h, length):
    # Compute a certified lower bound for ST12 from directed pairs, with
    # 1-cos(2*pi*t) >= 8*||t||^2 on the circle. No float or angle input.
    I = range((b+3)//4, (b+1)//2)
    score = [0]*length
    scale = 10**9
    good = pairs = visits = 0
    for k in I:
        s = 8*k+1
        if not prime(s) or h % s == 0 or any(
                pow(B, j, s) == 1 for j in range(1, length+1)):
            continue
        good += 1
        for l in I:
            if any((8*l+j) % s == 0 for j in (1, 4, 5, 6)):
                continue
            a = h*(B**(b-k-1)*pole(k+1)-B**(b-l-1)*pole(l+1)) % 1
            d = a.denominator
            assert d % s == 0 and d <= (6*b)**8
            t = a.numerator
            seen = set()
            for r in range(length):
                assert t not in seen
                seen.add(t)
                m = min(t, d-t)
                visits += 2*B*m >= d
                score[r] += (scale*8*m*m)//(d*d)
                t = t*B % d
            pairs += 1
    assert good and pairs and visits
    lower = sum(Q(v, (b+i)**2) for i, v in enumerate(score))//length
    assert lower > 0
    result = dict(start=b, h=h, length=length, prime_rows=good,
                  directed_pairs=pairs, interior=visits,
                  gap_lower_billionths=lower)
    for clock in ("adjacent", "gap"):
        raw = [residual(b+i, clock) for i in range(length)]
        assert min(x for x, y in raw) > scale//4
        assert all(4*y <= (15*(b+i)+1)*scale for i, (x, y) in enumerate(raw))
        result[clock] = dict(mean_W_lower_nano=sum(x for x, y in raw)//length,
                             mean_W_upper_nano=-(-sum(y for x, y in raw)//length),
                             sha256=sha256(str(raw).encode()).hexdigest())
    return result


if __name__ == "__main__":
    print(json.dumps(dict(**coupling(), windows=[directed(*a) for a in (
        (128, 1, 13), (285, 15, 21), (512, 16**11*37*73, 25))]),
        sort_keys=True, indent=2))
