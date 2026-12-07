"""Exact trials on adversarial periodic clocks, without importing digit data."""
import json
from collections import Counter
from fractions import Fraction as F


def de_bruijn(radix, depth):
    # Euler circuit of the directed graph on words of length depth-1.
    vertices = radix**(depth-1)
    next_digit = [0] * vertices
    stack = [(0, None)]
    labels = []
    while stack:
        vertex, label = stack[-1]
        if next_digit[vertex] < radix:
            digit = next_digit[vertex]
            next_digit[vertex] += 1
            stack.append(((radix*vertex + digit) % vertices, digit))
        else:
            stack.pop()
            if label is not None:
                labels.append(label)
    return labels[::-1]


def counts(word, radix, depth):
    out = [0] * radix**depth
    for start in range(len(word)):
        address = 0
        for step in range(depth):
            address = radix*address + word[(start+step) % len(word)]
        out[address] += 1
    return out


def windows(hist, radix):
    size = len(hist)
    width = size // radix
    vals = []
    acc = sum(hist[:width])
    for i, value in enumerate(hist):
        vals.append(acc)
        acc += hist[(i+width) % size] - value
    return vals


def main():
    records = []
    for b in (2, 3, 16):
        for m in (1, 2, 3):
            orbit = de_bruijn(b, m)
            size = b**m
            assert len(orbit) == size
            for level in range(1, m+1):
                hist = counts(orbit, b, level)
                assert set(hist) == {size//b**level}
                assert set(windows(hist, b)) == {size//b}
            fine = windows(counts(orbit, b, m+1), b)
            jumps = Counter(fine[(i+1) % len(fine)]-w for i, w in enumerate(fine))
            failed = sum(v != size//b for v in fine)
            assert jumps[1] == jumps[-1] == size
            assert jumps[0] == size*(b-2) and failed >= size
            records.append({"b": b, "depth": m, "period": size,
                            "finer_nonzero_jumps": 2*size, "finer_failed": failed})
    # Off-grid atomic law, exact origin integral from elementary pair tents.
    law = [F(0), F(1, 14), F(2, 3), F(2, 3), F(13, 16)]
    checks = 0
    for b in (2, 3, 16):
        d = F(1, b)
        overlaps = [max(0, d-min((x-y) % 1, (y-x) % 1)) for x in law for y in law]
        integral = b*b*sum(overlaps)/len(law)**2 - 1
        for K in (b, 5*b, 19*b):
            for origin in (F(0), F(1, 11), F(3, 7)):
                reports = [F(sum((x-origin-F(i,K)) % 1 < d for x in law), len(law))
                           for i in range(K)]
                assert sum(reports)/K == d
                sampled = sum((b*v-1)**2 for v in reports)/K
                assert abs(sampled-integral) <= F(b*b, K)
                checks += 1
    print(json.dumps({"cyclic_observers": records, "exact_quadratures": checks}, indent=2))


if __name__ == "__main__":
    main()
