"""Two independent series for ST19-21. Integer and rational certificates only."""
from fractions import Fraction as Q
from hashlib import sha256
import json

from fold import pole


def gaussian(R=27, terms=3072, bits=760):
    # Integrate Taylor polynomial under directed rounding. Lagrange remainder
    # <= x^(2*terms)/terms! on [0,R]. Tail <= exp(-R^2)/(2R) < 2^-R^2/(2R).
    scale = 1 << bits
    power, factorial = R, 1
    lo = hi = 0
    for j in range(terms):
        d = factorial*(2*j+1)
        x = (-1)**j * power * scale
        lo += x//d
        hi -= (-x)//d
        factorial *= j+1
        power *= R*R
    error = Q(power, factorial*(2*terms+1))
    tail = Q(1, (2*R) << (R*R))
    lower = Q(lo, scale)-error
    upper = Q(hi, scale)+error+tail
    assert 0 < lower < upper
    # G(0) is the half-line Gaussian integral, alpha=G(0)^2/4.
    return lower**2/4, upper**2/4


def bbp_prefix(m):
    """Return a proven prefix of pi/16 and both rational endpoints."""
    U = Q(0)
    n = 0
    while True:
        lo, hi = U/16**n, (U+Q(1, (8*n+1)**2))/16**n
        if (16**m*lo)//1 == (16**m*hi)//1:
            return (16**m*lo)//1, n, lo, hi
        n += 1
        U = 16*U+pole(n)


def noisy_prefix(m, seed):
    """LM1 replay, deterministic exact seed for checking a pathwise claim."""
    X = R = seed
    weight = 1
    code = missing = 0
    for j in range(1, m+100):
        a, b = (16*X)//1, (16*R)//1
        X, R = 16*X-a, 16*R-b+pole(j)
        w = R//1
        R -= w
        weight *= 16
        code = 16*code+b+w-a
        missing = 16*missing+b-a
        pad = 1+Q(1, (8*j+1)**2)
        l, u = [((code+x)*16**m/weight)//1 for x in (-pad, pad)]
        if l == u:
            assert code-missing >= 3*(weight//16)
            return l, j
    raise ValueError("replay budget")


def run():
    low, high = gaussian()
    target = 160
    code, depth, x, y = bbp_prefix(target)
    assert max(low, x) < min(high, y)
    assert (16**target*low)//1 == code == (16**target*high)//1
    rows = {}
    for m in (1, 2, 7, 16, 47, 73, 144, 160):
        expected = code//16**(target-m)
        digits, n, _, _ = bbp_prefix(m)
        assert digits == expected
        horizons = []
        for seed in (Q(0), Q(1, 3), Q(37, 73), 1-Q(1, 16**201)):
            result, cutoff = noisy_prefix(m, seed)
            assert expected == result
            horizons.append(cutoff)
        rows[m] = dict(bbp=n, coupled_tapes=horizons)
    # Dropping the twofold curvature factor would give one quarter the value.
    assert (16*high/4)//1 != (16*low)//1
    # Quantize outward, preserving a short, verifiable envelope.
    def enclose(a, b):
        return [str((a*16**166)//1), str(-((-b*16**166)//1))]
    return dict(gaussian=dict(radius=27, terms=3072, rounding_bits=760),
                scaled_by_16_to_166=dict(gaussian=enclose(low, high),
                                         four_poles=enclose(x, y)),
                digits=target, initial_3_included=True, depth=depth,
                hexadecimal=format(code, "x"),
                sha256=sha256(format(code, "x").encode()).hexdigest(),
                prefix_checks=rows)


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
