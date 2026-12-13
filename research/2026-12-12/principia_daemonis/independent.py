from itertools import product, permutations
from fractions import Fraction as F
from collections import Counter
from math import prod
import json

# Independent verification of least-visible packing using enumerated injections
# instead of occupancy enumeration. Each physical field cell has a coarse label.
packing_cases = 0
injections = 0
for c in (2, 3):
    for bins in (2, 3):
        M = c * bins
        for d in range(1, min(M, 7) + 1):
            best = 0
            for cells in permutations(range(M), d):
                counts = Counter(j // c for j in cells)
                best = max(best, prod(n**n for n in counts.values()))
                injections += 1
            q, r = divmod(d, c)
            assert best == (c**c)**q * (r**r if r else 1)
            packing_cases += 1

# Four-state holdout, deterministic generator, independent equivalence oracle:
# compare finite trace signatures to the partition from iterative pair deletion.
seed = 0xC0FFEE

def nextint(n):
    global seed
    seed = (1664525 * seed + 1013904223) & 0xffffffff
    return seed % n

machines = pair_checks = 0
for i in range(1024):
    n = 4
    tr = [[nextint(n + 1) for _ in range(3)] for _ in range(n)]
    obs = [nextint(3) for _ in range(n)]
    def trace(x, word):
        out = [obs[x]]
        for a in word:
            x = tr[x][a]
            if x == n:
                out.append(None)
                break
            out.append(obs[x])
        return tuple(out)
    words = [w for k in range(n) for w in product(range(3), repeat=k)]
    sig = [tuple(trace(x,w) for w in words) for x in range(n)]
    rel = {(x,y) for x in range(n) for y in range(n) if obs[x] == obs[y]}
    while True:
        new = {(x,y) for x,y in rel if all((tr[x][a] == n and tr[y][a] == n) or (tr[x][a],tr[y][a]) in rel for a in range(3))}
        if new == rel: break
        rel = new
    for x in range(n):
        for y in range(n):
            assert ((x,y) in rel) == (sig[x] == sig[y])
            pair_checks += 1
    machines += 1

# Finite field capacity and exact radix likelihood-ratio transport with nonuniform reference.
lift_cases = ratio_checks = 0
for b in (7, 11):
    for n in (3, 5, 7):
        for i in range(100):
            p = [nextint(20) + 1 for _ in range(n)]
            q = [nextint(20) + 1 for _ in range(n)]
            P = [F(x,sum(p)) for x in p]
            Q = [F(x,sum(q)) for x in q]
            for depth in (1, 2):
                B = b**depth
                pp = [P[j%n]/B for j in range(n*B)]
                qq = [Q[j%n]/B for j in range(n*B)]
                ratios = Counter()
                for j, (a,c) in enumerate(zip(pp,qq)):
                    assert a/c == P[j%n]/Q[j%n]
                    ratios[a/c] += a
                    ratio_checks += 1
                original = Counter()
                for a,c in zip(P,Q): original[a/c] += a
                assert ratios == original
                assert sum(abs(a-c) for a,c in zip(pp,qq)) == sum(abs(a-c) for a,c in zip(P,Q))
                lift_cases += 1

# Clock metric propagation: exact rational matrix-free one-dimensional paths;
# the affine holonomy test has distinct positive and negative controls.
metric_checks = anchored_loops = 0
for a,b,c,d,o,G in product((F(1,2),F(2),F(3)), (F(1,3),F(2)), range(-2,3),range(-1,2),range(-3,4),(F(1),F(7,3))):
    # f(x)=a*x+c, g(x)=b*x+d
    u = a*o+c
    v = b*u+d
    Gu = G/a**2
    Gv = Gu/b**2
    assert Gv*(a*b)**2 == G
    assert (v-b*c-d)/(b*a) == o
    # Compose reverse of g∘f after itself; true anchor returns.
    assert (v-d)/b == u and (u-c)/a == o
    anchored_loops += 1
    # Interchange f,g. Equal derivative; origin differs unless translation cancels.
    w = a*(b*o+d)+c
    assert w-v == (a-1)*d-(b-1)*c
    assert (w == v) == ((a-1)*d == (b-1)*c)
    metric_checks += 1

print(json.dumps(dict(packing_holdouts=packing_cases,injections=injections,machines=machines,pair_checks=pair_checks,lift_cases=lift_cases,ratio_checks=ratio_checks,metric_checks=metric_checks,anchored_loops=anchored_loops),sort_keys=True))
