"""Check the first invisible 73-adic spectral digit with ordinary rational heat kernels.

Apply Euler derivatives at z=1 to the two rational functions via their Taylor
coefficients in z-1 and forward differences of integer powers. The calculation
does not use a p-adic measure or the spectral probe's finite signed moments.
"""
import json
from math import comb


def evaluate(order, prime, digits):
    modulus = prime ** digits
    # D^N = sum_j S(N,j) z^j partial_z^j for D=z partial_z.
    # partial_z^j at 1 is j! times a p-integral coefficient.
    stop, fact_val = 0, 0
    while fact_val < digits and stop <= order:
        stop += 1
        quotient = stop
        while quotient % prime == 0:
            fact_val += 1
            quotient //= prime
    # Denominator 1+(1+x)^4, invertible constant 2 at either prime.
    inverse_two = pow(2, -1, modulus)
    columns = []
    for source in ({2: 2}, {1: 1, 3: 1}):
        coeffs = []
        for j in range(stop):
            numerator = sum(c * comb(q, j) for q, c in source.items() if j <= q)
            known = sum(comb(4, h) * coeffs[j-h] for h in range(1, min(j, 4)+1))
            coeffs.append((numerator - known) * inverse_two % modulus)
        columns.append(coeffs)
    row = [pow(x, order, modulus) for x in range(stop)]
    result = [0, 0]
    for j in range(stop):
        for col in range(2):
            result[col] = (result[col] + row[0] * columns[col][j]) % modulus
        # Reducing the differences at every stage keeps their size bounded.
        row = [(b - a) % modulus for a, b in zip(row, row[1:])]
    return result


def check():
    expected = [[1, 1], [-4, -3], [80, 57], [-3904, -2763]]
    for p in (37, 73):
        for m, pair in enumerate(expected):
            assert evaluate(2*m, p, 3) == [x % p**3 for x in pair]
    p = 73
    digits = 75
    modulus = p ** digits
    base = evaluate(72, p, digits)
    close = evaluate(72 * (1 + p ** 74), p, digits)
    delta = [(later - start) % modulus for later, start in zip(close, base)]
    for start, difference in zip(base, delta):
        assert difference == -p**72 * start % modulus
        assert difference % p**73 == 0 and difference % p**74 != 0
    mismatching = [(x // p**73) % p for x in delta]
    assert mismatching == [14, 3]
    # Neither a smooth raw order interpolation nor an opposite Euler sign fits.
    assert close != base and close != [(1+p**72)*x % modulus for x in base]
    return dict(precision_in_base_73=digits, orders=["72", "72*(1+73^74)"],
                first_changed_digit_zero_based=73, difference_digits_X_Y=mismatching,
                direct_low_order_pairs=8)


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
