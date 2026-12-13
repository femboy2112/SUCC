"""Check finite lemmas of ST25-26 with exact arithmetic."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import isqrt
import json


def multiplier(n):
    if n == 1:
        return 1
    j = n.bit_length()-1
    d, p = isqrt(j), j**4
    word, i = divmod(n-2**j, d)
    return 1+(word//p**(d-i-1)) % p


def multiplicities():
    cells = 0
    for p, d in ((3, 4), (5, 5), (7, 4)):
        for h in ((1,), (16, -1), (1, -2, 1), (1, -3, 3, -1)):
            for i in range(d-len(h)+1):
                law = Counter(sum(x*y for x, y in zip(h, word[i:]))
                              for word in product(range(1, p+1), repeat=d))
                assert max(law.values()) <= p**(d-1)
                cells += sum(law.values())
    for j in range(1, 22):
        p, d = j**4, isqrt(j)
        seq = (x for word in product(range(1, p+1), repeat=d) for x in word)
        for t in range(min(d*p**d, 2**j, 109)):
            assert multiplier(2**j+t) == next(seq)
    # Forbidden adaptation erases every observed angle.
    g = Q(37, 73)
    for n in range(1, 150):
        offset = (-multiplier(n)*g) % 1
        assert (offset+multiplier(n)*g) % 1 == 0
    return cells


def edges():
    b = 16
    seen = 0
    for k in range(1, 7):
        eps = Q(1, b**(k+2))
        for edge, side in product(range(b), (-1, 1)):
            x = (Q(edge, b)+side*eps/2) % 1
            y = (x-side*eps*Q(3, 4)) % 1
            assert int(b*x) != int(b*y)
            for i in range(1, k+1):
                for noise in (-eps, 0, eps):
                    z = (b**i*x+noise) % 1
                    assert int(b*z) in (0, b-1)
                    seen += 1
    return seen


if __name__ == "__main__":
    print(json.dumps(dict(word_checks=multiplicities(), seam_checks=edges(),
                          adaptive_cancellations=149), sort_keys=True, indent=2))
