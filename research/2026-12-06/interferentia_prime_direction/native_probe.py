"""Prime-filtered radial BBP field at positive damping. Python 3 with mpmath."""
import json
from fractions import Fraction
from math import gcd
import mpmath as mp


def weight(q, k):
    r = k % 8
    if r in (0, 4):
        return -4
    return 4 if r in (q % 8, (-q) % 8) else 0


def coefficient(r):
    # Original P and Q charts, with 0 represented by lane 8.
    j = 1+(r-1) % 8
    p = (4, 0, 0, -2, -1, -1, 0, 0)[j-1]
    q = (0, 4, 2, 2, 0, 0, Fraction(-1, 2), 0)[j-1]
    d = Fraction(p-q)
    return mp.power(2, mp.mpf(j)/2)*d.numerator/d.denominator


def direct(q, alpha, u):
    # Bound the absolute tail by 16 times the geometric majorant from its
    # first omitted index; the successive absolute envelope ratio decreases.
    a = mp.re(alpha)
    cutoff = max(1, int(2*(a+1)/(q*u)))
    while True:
        j = cutoff+1
        ratio = (1+mp.mpf(1)/j)**a * mp.exp(-q*u)
        bound = 16*(q*j)**a*mp.exp(-q*u*j)/(1-ratio)
        if bound < mp.mpf('1e-58'):
            break
        cutoff *= 2
    terms = (coefficient(q*n)*(q*n)**alpha*mp.exp(-q*n*u)
             for n in range(1, cutoff+1))
    return mp.fsum(terms)


def dual(q, alpha, u):
    # Independently group positive and negative frequencies into Hurwitz sums.
    n = 1+alpha
    omega = mp.pi/(4*q)
    result = weight(q, 0)*u**(-n)
    for b in range(1, 9):
        w = weight(q, b)
        if not w:
            continue
        for sign in (1, -1):
            spacing = sign*8*mp.j*omega
            shift = mp.mpf(b)/8 + u/spacing
            result += w * spacing**(-n)*mp.zeta(n, shift)
    return mp.gamma(n)/q * result


def high_raw_ratio(alpha, u):
    # Work directly in physical address order near the scaled gamma peak.
    n = alpha+1
    observations = []
    for p in (37, 73):
        cutoff = int(2*n/(p*u))+10
        norm = n*mp.log(u)-mp.loggamma(n)+mp.log(p)
        value = mp.fsum(coefficient(p*j)*mp.exp(alpha*mp.log(p*j)-p*j*u+norm)
                        for j in range(1, cutoff+1))
        first = 1 if p == 73 else 3
        delta = u + mp.j*mp.pi*first/(4*p)
        first_pair = 8*mp.re((u/delta)**n)
        observations.append(value)
        assert abs(value+4-first_pair) < mp.mpf('1e-38')
    return mp.mpf(73)/37 * observations[0]/observations[1]


def integer_efolds():
    # Outward rational bounds from alternating atan and the positive atanh
    # series. The Machin identity fixes pi = 16 atan(1/5)-4 atan(1/239).
    def atan_bounds(x):
        lo = sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(18))
        return lo, lo+x**37/37
    a, b = atan_bounds(Fraction(1, 5))
    c, d = atan_bounds(Fraction(1, 239))
    pi_lo, pi_hi = 16*a-4*d, 16*b-4*c
    t = Fraction(1, 3)
    ln_lo = 2*sum(t**(2*j+1)/(2*j+1) for j in range(20))
    ln_hi = ln_lo+2*t**41/(41*(1-t*t))
    out = {}
    for q, b, expected in ((37, 3, 60), (73, 1, 2076), (109, 3, 515),
                           (2701, 3, 315681)):
        lo = (pi_lo*b/(2*q*ln_hi))**2
        hi = (pi_hi*b/(2*q*ln_lo))**2
        assert 0 < lo < hi < 1
        log_lo = lo-lo**2/2+lo**3/3-lo**4/4
        log_hi = hi-hi**2/2+hi**3/3
        assert expected*log_hi < 2 < (expected+1)*log_lo
        out[q] = expected
    return out


def main():
    mp.mp.dps = 75
    # Each reconstruction uses the original rational lane taps.
    for q in (1, 37, 73, 109, 2701):
        for t in range(1, 9):
            inverse = sum(weight(q, k)*mp.exp(mp.j*mp.pi*k*t/4) for k in range(8))
            assert abs(inverse-coefficient(q*t)) < mp.mpf('1e-70')
    comparisons = []
    for q in (37, 73):
        for u in (mp.log(2)/2, mp.mpf('0.03125')):
            for alpha in (mp.mpf('0.5'), mp.mpf('1.5'), mp.mpf(4),
                          mp.mpc('0.75','0.625')):
                native = direct(q, alpha, u)
                reflected = dual(q, alpha, u)
                error = abs(native-reflected)
                assert error < mp.mpf('2e-53')*(1+abs(native))
                comparisons.append(error/(1+abs(native)))
    q = 37*73
    for k in range(-4*q, 4*q+1):
        selected = weight(q, k)
        if k % 37 == 0:
            selected -= weight(73, k//37)
        if k % 73 == 0:
            selected -= weight(37, k//73)
        if k % q == 0:
            selected += weight(1, k//q)
        assert selected == (weight(q, k) if gcd(k,q) == 1 else 0)
    for prime in (37, 73):
        for e in range(1, 9):
            power = prime**e
            first = next(k for k in range(1, 5) if weight(power, k) and gcd(k,power)==1)
            assert first == (3 if prime == 37 and e % 2 else 1)
    for h in range(-64, 65):
        assert weight(37,37*h) == weight(73,73*h) == weight(1,h)
    assert weight(2701,1) == 0 and weight(2701,3) == 4
    u = mp.log(2)/2
    ratio = high_raw_ratio(50000,u)
    assert abs(ratio-mp.mpf(73)/37) < mp.mpf('5e-10')
    return dict(first_integer_orders_one_efold=integer_efolds(), lane_reconstructions=40, real_and_complex_comparisons=len(comparisons),
                largest_relative_scaled_error=mp.nstr(max(comparisons),5),
                mixed_primitive_coefficients_checked=8*q+1,
                prime_power_first_pairs_checked=16, common_sublattice_checks=129,
                native_raw_37_over_73_order_minus_50000=mp.nstr(ratio,23),
                limiting_ratio='73/37')


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))
