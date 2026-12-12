"""First crossings and literal terminal record gains, using integers and rationals."""
from fractions import Fraction as F
from collections import Counter
import json

checks = Counter()


def check(tag, valid):
    assert valid, tag
    checks[tag] += 1


def stopped(G, depth):
    stack = [(0, 0, 0, ())]
    while stack:
        j, s, p, w = stack.pop()
        if 3**j >= G << s:
            yield j, s, p, w
            continue
        if j == depth:
            continue
        for e in range(1, 2*depth+1):
            # Retain the record barrier. Every admissible gap is < 2*depth.
            if not j and e != 1:
                continue
            if j and 3**j <= 1 << (s+e-1):
                break
            stack.append((j+1, s+e, (p << e)+3**j, w+(e,)))


def step(x):
    return (3*x+1 if x % 2 else x)//2


def experiment(G, depth):
    marks = Counter()
    costs = Counter()
    seen = {}
    mixed = None
    for j, s, p, w in stopped(G, depth):
        scale = F(3**j, 1 << s)
        mass = F(3**j, 4**s)
        mod = 3**j
        mark = p*pow(2, -s, mod) % mod
        check("overshoot", G <= scale < F(3*G, 2))
        check("tilt", mass == scale**2/mod)
        check("clock", seen.setdefault(j, s) == s)
        costs[j] += mass
        v = mark+mod
        x = v
        for e in w:
            num = (x << e)-1
            check("legal", num > 0 and num % 3 == 0)
            x = num//3
        z = x
        for _ in range(s):
            check("strict", x < v)
            x = step(x)
        check("literal", x == v and v >= G*z and (v << s) == p+mod*z)
        for i in range(j+1):
            lower = mark % 3**i
            if (i, lower) in marks and i != j and mixed is None:
                mixed = [i, lower, j, mark]
        marks[j, mark] += 1
    # Include overlaps across depths in the other order too.
    union = second = F(0)
    for j, mark in marks:
        hits = [(i, mark % 3**i) for i in range(1, j) if (i, mark % 3**i) in marks]
        m = marks[j, mark]
        second += F(m*m+2*m*sum(marks[k] for k in hits), 3**j)
        if not hits:
            union += F(1, 3**j)
        elif mixed is None:
            mixed = [*hits[0], j, mark]
    raw = sum(F(v, 3**j) for (j, _), v in marks.items())
    check("union", 0 < union <= raw <= sum(costs.values())/G**2 <= F(1, G**2))
    check("cauchy", raw*raw <= union*second and second <= 400*raw)
    # Literal enumeration for all ternary residues at small depth.
    if depth <= 10:
        check("direct_union", union == F(sum(any((j, v % 3**j) in marks
              for j in seen) for v in range(3**depth)), 3**depth))
        check("direct_second", second == F(sum(sum(marks[j, v % 3**j]
              for j in seen)**2 for v in range(3**depth)), 3**depth))
    return dict(second=str(second), gain=G, horizon=depth, words=sum(marks.values()), classes=len(marks),
                raw=str(raw), union=str(union), max_multiplicity=max(marks.values()),
                different_lengths=mixed)


def collision():
    # Holdout obtained by searching for two positive-slope forward words.
    suffixes = ["1221212121221213112121", "3341221211211121111111"]
    results = []
    for raw in suffixes:
        w = [1]*11 + list(map(int, raw))
        p = s = 0
        for i, e in enumerate(w):
            p = (p << e) + 3**i
            s += e
            W = F(3**(i+1), 1 << s)
            check("record_filter", i == 0 or W > F(3, 2))
            check("first_crossing", (W >= 157) == (i+1 == len(w)))
        mod = 3**len(w)
        v = p*pow(2, -s, mod) % mod + mod
        x, rem = divmod((v << s) - p, mod)
        check("real_gain", not rem and v >= 157*x > 0 and x % 2 == 1)
        results.append([len(w), s, v, x])
        for _ in range(s):
            check("strict", x < v)
            x = step(x)
        check("actual_terminal", x == v)
    left, right = results
    check("same_length_control", left[:3] == right[:3] and right[3]-left[3] == 4)
    return dict(equal_length=results, gain=157, variable_suffixes=suffixes)


def main():
    cases = [experiment(g, k) for g, k in [(2, 8), (4, 10), (5, 16), (11, 18), (23, 18)]]
    check("different_length_control", any(c["different_lengths"] for c in cases))
    cases.append(collision())
    for i in range(1, 201):
        # Exact expectations from geometric tails, including the unobserved tail.
        block_mass = 1-F(1, 4**i)
        check("normalization", block_mass + F(1, 4**i) == 1)
        check("martingale", sum(F(1, 2**e) for e in range(1, i+1))+F(1, 2**i) == 1)
        check("growth", sum(F(9, 8**e) for e in range(1, i+1))+F(9, 7*8**i) == F(9, 7))
    print(json.dumps(dict(cases=cases, assertions=checks, total=sum(checks.values())),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
