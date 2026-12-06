"""Independent boundary reflection checks. The default pass uses exact arithmetic."""
import argparse
from fractions import Fraction
from functools import lru_cache
import json
from math import comb


# P and Q in the original (pre-normalization) lane basis, with residue 0 at index 0.
P = [0, 4, 0, 0, -2, -1, -1, 0]
Q = [0, 0, 4, 2, 2, 0, 0, Fraction(-1, 2)]


def bernoulli_numbers(degree):
    values = [Fraction(1)]
    for k in range(1, degree + 1):
        values.append(-sum(comb(k + 1, j) * values[j] for j in range(k)) / (k + 1))
    return values


def hurwitz_value(degree, r, numbers):
    x = Fraction(r, 8)
    polynomial = sum(comb(degree + 1, i) * numbers[i] * x ** (degree + 1 - i)
                     for i in range(degree + 2))
    return -polynomial / (degree + 1)


def original_chart(taps, prime, degree, numbers):
    # Store rational and sqrt(2) coefficients separately. This computes
    # 8^k sum_{r=1}^8 v_W(pr) zeta(-k,r/8) with no functional equation.
    pair = [Fraction(0), Fraction(0)]
    for r in range(1, 9):
        j = 1 + (prime * r - 1) % 8
        coeff = taps[j % 8] * 2 ** (j // 2)
        pair[j % 2] += 8 ** degree * coeff * hurwitz_value(degree, r, numbers)
    return pair


def cosine_jets(cutoff):
    # Multiplication of exponential series: sech(u)*cosh(u)=1 and
    # (cosh(u)/cosh(2u))*cosh(2u)=cosh(u).
    euler = [1]
    quotient = [1]
    for m in range(1, cutoff + 1):
        euler.append(-sum(comb(2*m, 2*j)*euler[j] for j in range(m)))
        quotient.append(1 - sum(comb(2*m, 2*j)*quotient[j]*4**(m-j)
                                for j in range(m)))
    return euler, quotient


def reflected_coefficients(prime):
    twist = 1 if prime == 73 else -1
    chi8 = (0, 1, 0, -1, 0, -1, 0, 1)
    chi_minus8 = (0, 1, 0, 1, 0, -1, 0, -1)
    chi_minus4 = (0, 1, 0, -1)
    radial, angular = [], []
    for n in range(1, 9):
        raw_radial = (n % 2) - 2 * (n % 4 == 0) + twist * chi8[n % 8]
        raw_angular = chi_minus4[n % 4] + twist * chi_minus8[n % 8]
        assert raw_radial % 2 == raw_angular % 2 == 0
        radial.append(raw_radial // 2)
        angular.append(raw_angular // 2)
    return radial, angular


def exact_probe():
    maximum = 14
    numbers = bernoulli_numbers(2*maximum + 2)
    euler, quotient = cosine_jets(maximum)
    examples = []
    for m in range(maximum + 1):
        x, y = 4**m * euler[m], quotient[m]
        assert y % 2 == 1
        assert 0 < x*y and x*x < 2*y*y
        for prime, twist in [(37, -1), (73, 1)]:
            expected = [2*x, twist*2*y]
            for taps in (P, Q):
                assert original_chart(taps, prime, 2*m, numbers) == expected
            # At negative odd integers it is the angular combination that vanishes.
            left = original_chart(P, prime, 2*m + 1, numbers)
            right = original_chart(Q, prime, 2*m + 1, numbers)
            assert left == [-term for term in right]
        if m < 4:
            examples.append([x, y, x*x - 2*y*y])
    r37, a37 = reflected_coefficients(37)
    r73, a73 = reflected_coefficients(73)
    assert r37 == [0, 0, 1, -1, 1, 0, 0, -1]
    assert r73 == [1, 0, 0, -1, 0, 0, 1, -1]
    assert a37 == [0, 0, -1, 0, 1, 0, 0, 0]
    assert a73 == [1, 0, 0, 0, 0, 0, -1, 0]
    # Mutating the 37 sign preserves its even lanes but spoils its first frequency
    # and the sqrt(2) coefficient already at s=0.
    assert r73.index(1) != r37.index(1)
    assert original_chart(P, 37, 0, numbers) != original_chart(P, 73, 0, numbers)
    return {"negative_even_chart_comparisons": 4*(maximum+1),
            "negative_odd_chart_comparisons": 2*(maximum+1),
            "reflected_lanes_checked": 32, "integer_examples_X_Y_norm": examples}


@lru_cache(maxsize=256)
def moment_pair(prime, precision, m):
    modulus = prime ** precision
    exponent = 2*m
    powers = [pow(r, exponent, modulus) for r in range(modulus)]
    sums = []
    for offset in (1, 2, 3):
        sums.append(sum((1 if j % 2 == 0 else -1) * powers[(4*j+offset) % modulus]
                        for j in range(modulus)) % modulus)
    return sums[1], ((sums[0] + sums[2]) * pow(2, -1, modulus)) % modulus


def spectral_norm_probe():
    euler, quotient = cosine_jets(72)
    tables = {}
    for prime in (37, 73):
        zero_classes = []
        period = (prime-1)//2
        for m in range(1, period+1):
            x, y = moment_pair(prime, 1, m)
            assert (x, y) == (4**m * euler[m] % prime, quotient[m] % prime)
            assert moment_pair(prime, 1, m+period) == (x, y)
            if (x*x-2*y*y) % prime == 0:
                zero_classes.append(m % period)
                assert x == y == 0
        tables[prime] = zero_classes
    assert tables == {37: [], 73: [0]}
    p = 73
    x0, y0 = moment_pair(p, 2, 36)
    assert (x0, y0) == (p*59, p*70)
    assert (4**36 * euler[36] % p**2, quotient[36] % p**2) == (x0,y0)
    for c in (2, 5, 73, 146):
        a = int(c % p == 0)
        precision = a+2
        modulus = p**precision
        x, y = moment_pair(p, precision, 36*c)
        assert (x,y) == (c*x0 % modulus,c*y0 % modulus)
        for root, residue in ((32,36),(41,9)):
            assert root*root % p == 2
            assert ((x+root*y) // p**(a+1)) % p == c//p**a * residue % p
    # A one-place sign flip in the first precision-two coordinate is detected
    # even though it would preserve the squared norm.
    assert ((-x0 + 32*y0)//p) % p != 36
    return {"spectral_zero_classes": tables, "first_73_reduced_units_X_Y": [59,70],
            "split_embedding_units": [36,9], "higher_moment_multipliers": [2,5,73,146]}


def interpolation_probe():
    p = 73
    first = [set() for _ in range(4)]
    slopes = (59,70,36,9)
    for c in range(1, p+1):
        x,y = moment_pair(p, 2, 36*c)
        # The multiplier 1-p^(72c) is 1 at these two finite precisions.
        values = (x, y, x+32*y, x-32*y)
        for seen, value, slope in zip(first, values, slopes):
            assert value % p == 0
            digit = (value//p) % p
            assert digit == (c*slope) % p
            seen.add(digit)
    assert all(len(seen)==p for seen in first)
    # A genuine distance-p^-1 holdout away from the zero at c=0.
    # Hensel-lift sqrt(2) by one digit for the conjugate outputs.
    root = next(x for x in range(32, p*p, p) if x*x % (p*p) == 2)
    for c in (1,2):
        x1,y1 = moment_pair(p, 3, 36*c)
        x2,y2 = moment_pair(p, 3, 36*(c+p))
        dx,dy = x2-x1,y2-y1
        for diff, slope in zip((dx,dy,dx+root*dy,dx-root*dy), slopes):
            assert diff % (p*p) == 0
            assert (diff//(p*p)) % p == slope
    return {"first_digit_interpolation_permutations": [len(seen) for seen in first],
            "second_digit_isometry_comparisons": 8}


def analytic_probe():
    import mpmath as mp
    mp.mp.dps = 65

    def field(s, prime, channel):
        total = 0
        for r in range(1, 9):
            j = 1 + (prime*r - 1) % 8
            qj = Q[j % 8]
            qj = mp.mpf(qj.numerator) / qj.denominator
            tap = P[j % 8] + (qj if channel == "A" else -qj)
            total += tap * mp.power(2, mp.mpf(j)/2) * mp.zeta(s, mp.mpf(r)/8)
        return total * 8**(-s)

    def dual(t, coeffs):
        # The grouped Dirichlet series at t=1 is the finite part of the
        # corresponding sum of Hurwitz functions, whose common pole cancels.
        if t == 1:
            return -sum(c*mp.digamma(mp.mpf(r)/8)
                        for r, c in enumerate(coeffs, 1))/8
        return 8**(-t) * sum(c*mp.zeta(t,mp.mpf(r)/8)
                              for r, c in enumerate(coeffs, 1))

    def reflection(s, prime, channel):
        rs, ang = reflected_coefficients(prime)
        odd = int(channel == "A")
        return (32*8**(-s) * mp.pi**(s-mp.mpf("0.5"))
                * mp.gamma((1-s+odd)/2) * mp.rgamma((s+odd)/2)
                * dual(1-s, ang if odd else rs))

    positions = [mp.mpf(-k)/2 for k in (1, 2, 3, 5, 11)]
    positions += [mp.mpc("-0.37","1.25"), mp.mpc("0.42","-0.82")]
    checks = 0
    for prime in (37, 73):
        for channel in ("A", "Y"):
            for s in positions:
                assert abs(field(s, prime, channel) - reflection(s, prime, channel)) < mp.mpf("1e-50")
                checks += 1
        for m in (0, 1, 3, 8):
            s = mp.mpf(-2*m)
            c_m = 16 * (-1)**m * mp.factorial(2*m) * (4/mp.pi)**(2*m)
            expected = c_m * dual(1-s, reflected_coefficients(prime)[0])
            if m == 0:
                # Lerch's formula avoids numerical differentiation at s=0.
                actual = mp.mpf(0)
                for r in range(1, 9):
                    j = 1 + (prime*r - 1) % 8
                    qj = Q[j % 8]
                    coeff = (P[j % 8] - mp.mpf(qj.numerator)/qj.denominator) * mp.power(2, mp.mpf(j)/2)
                    actual += coeff * (mp.loggamma(mp.mpf(r)/8) - mp.log(2*mp.pi)/2)
            else:
                actual = mp.diff(lambda w: field(w, prime, "Y"), s)
            assert abs(actual-expected) < mp.mpf("1e-49") * max(1, abs(expected))
            checks += 1
    return {"analytic_checks": checks, "mpmath_dps": mp.mp.dps}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--analytic", action="store_true", help="also check off-grid values and jets with mpmath")
    args = parser.parse_args()
    result = exact_probe()
    result.update(spectral_norm_probe())
    result.update(interpolation_probe())
    if args.analytic:
        result.update(analytic_probe())
    print(json.dumps(result, indent=2))
