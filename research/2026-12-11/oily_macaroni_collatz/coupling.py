"""Finite data for the binary echo, actual phase multiplication, and branch overlap."""
from collections import Counter, defaultdict
from fractions import Fraction as F
import json
from itertools import product

counts = Counter()


def test(tag, value):
    assert value, tag
    counts[tag] += 1


def journal(w, r):
    b = []
    for _ in range(r):
        b.append(w % 2)
        w = (3*w+1 if w % 2 else w)//2
    return tuple(b)


def echo():
    rows = []
    for r, m in product(range(1, 7), range(1, 5)):
        delta = 2**(r-1)*3**m
        classes = defaultdict(list)
        for v in range(241, 3827):
            if v % 3 == 2:
                classes[journal(v, r-1), v % 3**m].append(v)
        missing = signed = 0
        for items in classes.values():
            for w, v in zip(items, items[1:]):
                test("spacing", v-w == delta)
                test("flip", journal(w, r)[-1] != journal(v, r)[-1])
            missing += len(items) % 2
            for i, w in enumerate(items):
                j = i ^ 1
                partner = items[j] if j < len(items) else w
                signed += (-1)**(journal(w, r)[-1] + journal(partner, r)[-1])
        N = sum(map(len, classes.values()))
        test("trace", signed == 2*missing-N)
        rows.append([r, m, delta, N, missing])
    return rows


def phase():
    rows = []
    for seed in (3, 5, 27, 97, 871, 6171, 77031, 2**137-1):
        w, seen, steps, corr = seed, set(), 0, F(1)
        while w not in seen and w > 1 and len(seen) < 256:
            seen.add(w)
            z = 3*w+1
            e = (z & -z).bit_length()-1
            v = z >> e
            ratio = F(3*w+1, 3*w)
            test("oriented", F(v, w) == F(3, 1 << e)*ratio)
            test("raw_rotation_refuted", F(v, w) != F(3, 1 << e))
            corr *= ratio
            steps += e
            w = v
            test("finite_cocycle", F(v, seed) == F(3**len(seen), 1 << steps)*corr)
            test("reverse", 1/corr == F(seed*3**len(seen), v << steps))
        rows.append([seed, len(seen), steps, w])
    return rows


def branches():
    # Haar terminal on a finite quotient. Depth d costs at most d ternary digits.
    table = [F(1)]
    rows = []
    for d in range(1, 10):
        old = table
        Q = len(old)
        pairs = [(old[2*x % Q]/2, 3*old[(2*x-1)//3 % Q]/2 if x % 3 == 2 else F(0))
                 for x in range(3*Q)]
        table = [max(F(1), a, b) for a, b in pairs]
        for t in (F(1), F(3, 2), F(2), F(4)):
            joint = sum(min(a, b) > t for a, b in pairs)
            tail = sum(z > t for z in table)
            test("renewal", tail+joint == 3*sum(z > 2*t for z in old) +
                 sum(z > 2*t/3 for z in old))
            test("upper_tail", t*t*tail <= 3*Q)
            rows.append([d, str(t), tail, joint])
    test("overlap_present", any(row[-1] for row in rows))
    return rows


if __name__ == "__main__":
    data = dict(echo=echo(), phase=phase(), renewal=branches())
    print(json.dumps(dict(data=data, checks=counts, total=sum(counts.values())),
                     sort_keys=True, indent=2))
