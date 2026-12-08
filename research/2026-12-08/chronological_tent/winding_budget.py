"""Check simultaneous real winding and binary signatures on selected registers."""
from fractions import Fraction as F
from math import lcm
import json


def injection(n):
    return F(4, 8*n-7)-F(2, 8*n-4)-F(1, 8*n-3)-F(1, 8*n-2)


def mod2(x, bits):
    modulus = 1 << bits
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def main():
    U, H = [F(0)], [1]
    for n in range(1, 280):
        U.append(16*U[-1]+injection(n))
        H.append(lcm(H[-1], 3, 2*n-1))
    recoveries = changed = histories = differences = wrong_winding = 0
    for B in (9, 23, 57, 101, 219):
        I = U[B].__floor__()
        k = (H[B]*(U[B]-I)).__floor__()
        a = U[B]-I-F(k, H[B])
        threshold = (H[B]-1).bit_length()
        for bits in sorted({0, 3, threshold//2, threshold-2, threshold}):
            ticks = (bits+3)//4
            recent = sum((16**j*injection(B-j) for j in range(ticks)), F(0))
            assert mod2(recent-U[B], bits) == 0
            residue = mod2(H[B]*(recent-I-a), bits)
            modulus = 1 << bits
            assert residue == k % modulus
            count = 1+(H[B]-1-residue)//modulus
            assert abs(count*modulus-H[B]) <= modulus
            assert bits < threshold or count == 1
            recoveries += 1
            bad = mod2(H[B]*(recent-I-1-a), bits)
            wrong_winding += bad != k % modulus
            for q in {residue, residue+(count-1)*modulus} - {k}:
                precision = 4*B+85
                d = (k-q)*pow(H[B], -1, 1 << precision) % (1 << precision)
                seed = F(d*H[B]+q-k, 16**B*H[B])
                assert mod2(seed, 85) == 0
                assert (16**B*seed+U[B]) == I+d+a+F(q, H[B])
                assert d % modulus == 0
                for j in range(9):
                    n = B+j
                    other = U[n]+16**n*seed
                    assert (H[n]*other)%1 == (H[n]*U[n])%1
                    histories += 1
                for j in (1, 2, 5, 11):
                    # An explicit even-step difference applied to the actual
                    # two histories, separately from the closed seed formula.
                    row = [U[B+2*i]+16**(B+2*i)*seed-U[B+2*i] for i in range(j+1)]
                    while len(row)>1:
                        row = [y-x for x, y in zip(row,row[1:])]
                    assert row[0] == 16**B*255**j*seed
                    differences += 1
                changed += 1
    assert wrong_winding == recoveries-5
    print(json.dumps(dict(recoveries=recoveries, realized_alternatives=changed,
                          future_remainders=histories, difference_checks=differences,
                          altered_winding_detected=wrong_winding), indent=2))


if __name__ == "__main__":
    main()
