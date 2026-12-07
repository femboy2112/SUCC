"""Rational checks of BBP boundary transport and a certified full-shell Gram control.

Run with Python 3.8 or newer. Output JSON to stdout.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import factorial, isqrt
import json

B_RADIX = 16
BETA = B_RADIX**4
D = 16
UNIT = 100_000
BINS = 1024


@lru_cache(None)
def kick(n):
    return F(4, 8*n-7) - F(2, 8*n-4) - F(1, 8*n-3) - F(1, 8*n-2)


@lru_cache(None)
def boundary(k):
    return sum(B_RADIX**(4-i) * (kick(k+i)-kick(k+D+i)) for i in range(1, 5))


def ledger(n, r):
    return sum(BETA**j * boundary(n-4*j-4) for j in range(r))


def coefficients():
    # The two unit uniform laws, fixed offset, integer numerator law J,
    # and geometric block 8G are independent in the normalized measure.
    weights = (4, 4, 4, 2, 1)
    j1 = sum(F(j*w, 15) for j, w in enumerate(weights))
    j2 = sum(F(j*j*w, 15) for j, w in enumerate(weights))
    first_second = [(1, 1), (F(1, 2), F(1, 3)), (4*D, F((8*D)**2, 3)),
                    (j1, j2), (F(8, 15), F(64*17, 225))]
    mean = sum(first for first, second in first_second)
    variance = sum(second-first**2 for first, second in first_second)
    moments = (8*D, 8*D*mean, 8*D*(mean**2+variance))
    out = [F((-1)**j * factorial(j+2), factorial(j) * 8**(j+3))*moment
           for j, moment in enumerate(moments)]
    assert out == [F(D, 32), -F(3*D*(8*D+7), 512),
                   F(D*(64*D**2+84*D+55), 1024)]
    return out


def check_transport():
    total = wrong_address = missing_weight = 0
    for seed in (F(0), F(3, 7), F(-11, 19)):
        path = [seed]
        for n in range(1, 164):
            path.append(B_RADIX*path[-1]+kick(n))
        increments = [b-a for a, b in zip(path, path[D:])]
        for n in range(32, 129, 4):
            for r in range(1, 7):
                observed = BETA**r*increments[n-4*r]-increments[n]
                assert observed == ledger(n, r)
                wrong_address += int((observed-ledger(n+1, r)).denominator != 1)
                missing_weight += int((observed-sum(boundary(n-4*j-4)
                                                    for j in range(r))).denominator != 1)
                total += 1
    assert wrong_address == total
    assert missing_weight == total * 5//6  # At r=1 the only weight equals 1.
    return dict(identity_checks=total, shifted_address_detected=wrong_address,
                unit_weights_detected=missing_weight,
                unit_weights_identical_single_rung=total-missing_weight)


def check_tail(coeffs):
    checks = 0
    for n in (8, 31, 128, 1025, 65536, 262149):
        m = 64
        low = sum((kick(n+j)-kick(n+j+D))/B_RADIX**j for j in range(1, m+1))
        # Positive differences via the integral; |g(n)|<=8 for every n>=1.
        high = low + F(16, (B_RADIX-1)*B_RADIX**m)
        partial = F(0)
        for p, coeff in enumerate(coeffs):
            following = partial + coeff/F(n**(p+3))
            assert min(partial, following) < low < high < max(partial, following)
            checks += 1
            partial = following
    return checks


def character_table():
    # Machin and alternating bounds certify the pi bracket used below.
    def atan_bounds(x):
        approx = sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(9))
        return approx - x**19/19, approx
    lo5, hi5 = atan_bounds(F(1, 5))
    lo239, hi239 = atan_bounds(F(1, 239))
    pi_lo = F(314159, 100000)
    assert pi_lo < 16*lo5-4*hi239 < 16*hi5-4*lo239 < pi_lo+F(1, 100000)
    quarter = BINS//4
    tab = []
    for i in range(BINS):
        quadrant, j = divmod(i, quarter)
        x = pi_lo*j/(2*quarter)
        cos = sum(F((-1)**k, factorial(2*k))*x**(2*k) for k in range(8))
        sin = sum(F((-1)**k, factorial(2*k+1))*x**(2*k+1) for k in range(8))
        real, imag = ((cos, sin), (-sin, cos), (-cos, -sin), (sin, -cos))[quadrant]
        tab.append((round(real*UNIT), round(imag*UNIT)))
    # Taylor remainder (both), angular pi approximation, integer rounding,
    # and the nearest bin each bound a component. sqrt(2) < 1.42.
    component_error = F(2)**16/factorial(16)+F(1, 100000)+F(1, 2*UNIT)+F(22, 7*BINS)
    assert F(142, 100)*component_error < F(1, 200)
    return tab


def certified_gram(coeffs):
    # An unweighted Gram entry of boundary characters, with V_0 as reference.
    # This is the matrix used in the upper bound, not a pi digit statistic.
    B = BETA
    Q = B**2
    tab = character_table()
    rungs = range(1, 5)
    sums = {(p, r): [0, 0] for p in (0, 1) for r in rungs}
    for n in range(B, 2*B, 4):
        replay = F(0)
        for r in rungs:
            replay += BETA**(r-1)*boundary(n-4*r)
            correction = BETA**r*coeffs[0]/(n-4*r)**3 - coeffs[0]/n**3
            for p, phase in enumerate((Q*replay, Q*(replay-correction))):
                cell = round(phase*BINS) % BINS
                real, imag = tab[cell]
                sums[p, r][0] += real
                sums[p, r][1] += imag
    count = len(range(B, 2*B, 4))
    rows = []
    for (p, r), (real, imag) in sums.items():
        truncated = isqrt(real*real+imag*imag)//count
        lo = max(0, truncated-UNIT//200)
        hi = min(UNIT, truncated+1+UNIT//200)
        rows.append(dict(p=p, r=r, abs_gram_interval_1e5=[lo, hi]))
    return dict(B=B, shell_points=count, clock=Q, bin_count=BINS, rows=rows)


def main():
    coeffs = coefficients()
    print(json.dumps(dict(coefficients=[str(x) for x in coeffs],
                          transport=check_transport(), alternating_tail_brackets=check_tail(coeffs),
                          gram=certified_gram(coeffs)), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
