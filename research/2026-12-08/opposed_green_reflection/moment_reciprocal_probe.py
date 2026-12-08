"""Reconstruct finite binary digits of the raw register from genuine integer moments."""
from fractions import Fraction as Q
from math import comb, factorial
import json

D = (1, 4, 5, 6)
W = (4, -2, -1, -1)


def multiply(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for j, a in enumerate(p):
        for k, b in enumerate(q):
            out[j+k] += a*b
    return out


def moment_list(n, degree):
    # G(1+x) denominator 1 - 2x - 2x^3 - x^4, numerator -x-x^2.
    g = []
    for j in range(degree+1):
        value = -int(j in (1, 2))
        value += sum(w*g[j-i] for i, w in ((1,2), (3,2), (4,1)) if i <= j)
        g.append(value)
    shifted = multiply(g, [comb(8*n, i) for i in range(min(8*n, degree)+1)])
    stirling = [1]
    out = []
    for m in range(degree+1):
        out.append(sum(s*factorial(j)*shifted[j] for j, s in enumerate(stirling)))
        stirling = [0] + [stirling[j-1] + (j*stirling[j] if j < len(stirling) else 0)
                          for j in range(1, len(stirling)+1)]
    return out


def main():
    native = [Q(0)]
    for n in range(1, 20):
        native.append(16*native[-1] + sum(Q(w, 8*(n-1)+d) for d, w in zip(D, W)))
    quartic = [1]
    for d in D:
        quartic = multiply(quartic, [1, -Q(1,d)])
    power = [1]
    orders = [1, 2, 3, 4, 5, 8, 12, 16]
    moments = [moment_list(n, 4*max(orders)-1) for n in range(len(native))]
    rows = []
    for order in range(1, max(orders)+1):
        power = multiply(power, quartic)
        if order not in orders:
            continue
        readings = []
        for n, state in enumerate(native):
            value = -sum(c*m for c, m in zip(power[1:], moments[n]))
            error = state + value
            assert error and error.denominator % 2
            depth = (abs(error.numerator) & -abs(error.numerator)).bit_length() - 1
            assert depth >= order
            assert value > 0
            readings.append(depth)
        rows.append({"order": order, "clock_count": len(native),
                     "minimum_binary_depth": min(readings),
                     "maximum_binary_depth": max(readings)})
    print(json.dumps({"source_checks": rows, "coefficient_derivation": "Stirling transform of shifted rational germ"},
                     indent=2))


if __name__ == "__main__":
    main()
