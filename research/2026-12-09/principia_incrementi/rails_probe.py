"""Exact reverse-chain and path-conditioning controls. Python 3.10+."""
from collections import Counter, defaultdict
from fractions import Fraction as F
import json

b = 16
checks = Counter()


def check(test, name):
    if not test:
        raise ArithmeticError(name)
    checks[name] += 1


def positive(tab):
    return {k: v for k, v in tab.items() if v}


def rounded_joint(xs, q, records, m):
    """Integer masses on (W, S), normalized by len(xs) * q."""
    joint = Counter()
    for x, w in zip(xs, records, strict=True):
        a, r = divmod(m*x, q)
        joint[w, a % m] += q-r
        joint[w, (a+1) % m] += r
    return positive(joint)


def project(joint, key):
    out = Counter()
    for (w, a), v in joint.items():
        out[key(w, a)] += v
    return out


def entropy(tab):
    """Formal coefficients of total mass times entropy, indexed by log base."""
    total = sum(tab.values())
    logs = Counter({total: total})
    for v in tab.values():
        logs[v] -= v
    return logs


def chain(xs, q, records, depth):
    full = rounded_joint(xs, q, records, b**depth)
    bits = project(full, lambda w, a: a)
    paths = project(full, lambda w, a: w)
    total = len(xs)*q
    check(sum(full.values()) == total, "joint mass")
    cost = Counter({b: total*depth})
    cost.subtract(entropy(full))
    cost.update(entropy(paths))
    # Compute total mass times D(S) + I(S;W) by expanding likelihoods.
    separated = Counter({b: total*depth})
    for v in bits.values():
        separated[v] += v
        separated[total] -= v
    for (w, a), v in full.items():
        separated[v] += v
        separated[total] += v
        separated[bits[a]] -= v
        separated[paths[w]] -= v
    check(positive(cost) == positive(separated), "deficit plus information")
    branch = Counter()
    wrong = 0
    for j in range(depth):
        m = b**(depth-1-j)
        shifted = [b**j*x % q for x in xs]
        actual = rounded_joint(shifted, q, records, b*m)
        check(actual == project(full, lambda w, a: (w, a % (b*m))),
              "conditional low digits")
        wrong += actual != project(full, lambda w, a: (w, a//(b**j)))
        # The likelihood ratio for an occupied branch is b*v/fiber.
        fibers = project(actual, lambda w, a: (w, a % m))
        for (w, a), v in actual.items():
            branch[b] += v
            branch[v] += v
            branch[fibers[w, a % m]] -= v
    check(positive(branch) == positive(cost), "reverse-chain log cancellation")
    return wrong


def green(xs, q, labels):
    """Average J over labels. Use the Bernoulli kernel on ordered pairs."""
    cells = defaultdict(list)
    for x, label in zip(xs, labels, strict=True):
        cells[label].append(x)
    total = F()
    for row in cells.values():
        s = sum((x-y)*(q-x+y) for x in row for y in row if x > y)
        total += F(len(row), 6)-F(2*s, len(row)*q*q)
    return total/len(xs)


def run(name, xs, q, labels, depth=4, span=3):
    B = len(xs)
    check(len(labels) == B+span-1 and all(0 <= x < q for x in xs),
          "input ranges")
    check([b*x % q for x in xs[:-1]] == xs[1:], "literal radix action")
    W = [tuple(labels[i:i+span]) for i in range(B)]
    wrong = chain(xs, q, W, depth)
    root = green(xs, q, [0]*B)
    initial = green(xs, q, labels[:B])
    bound = []
    for j in range(span):
        shifted = [b**j*x % q for x in xs]
        new = green(shifted, q, labels[j:j+B])
        path = green(shifted, q, W)
        check(path >= new, "record refinement")
        check(abs(new-initial) <= F(j, 2*B), "endpoint comparison")
        check(path >= initial-F(j, 2*B), "path Green lower bound")
        bound.append(path)
    def unit(x):
        return x.numerator*10**12//x.denominator
    return dict(name=name, B=B, L=depth, span=span, high_digit_failures=wrong,
                root_J=unit(root), label_J=unit(initial), path_J=list(map(unit, bound)))


def leader(B):
    """Zero-root rational R_N at N=2B+1, divided by b^t for t=B,...,1."""
    R = F()
    for n in range(1, 2*B+2):
        R = b*R+sum(F(c,8*n-k) for c,k in ((60,7),(-30,4),(-15,3),(-15,2)))
    q = R.denominator*b**B
    return [R.numerator*b**j % q for j in range(B)], q


def main():
    rows = []
    # A periodic orbit covering a translated uniform grid, by 16^n=1+15n mod 225.
    xs = [1+15*n for n in range(15)]
    check(b*xs[-1] % 225 == xs[0] and green(xs,225,[0]*15) == F(1,6*15**2),
          "translated uniform orbit")
    rows.append(run("grid", xs, 225, [i % 3 for i in range(17)]))
    rows.append(run("zero lock", [0]*32, 1, [0]*34))
    # Order-two de Bruijn cycle. Concatenate the singletons and ascending pairs.
    digits = []
    for a in range(b):
        digits.append(a)
        for c in range(a+1,b):
            digits.extend([a,c])
    n = len(digits)
    q = b**n-1
    start = sum(v*b**(n-1-i) for i,v in enumerate(digits))
    orbit = [start*b**j % q for j in range(n)]
    check(sorted(n*x//q for x in orbit) == list(range(n)), "uniform hard pairs")
    check(green(orbit,q,list(range(n))) == F(1,6), "period reveals every phase")
    rows.append(run("de Bruijn period", orbit, q, [j % n for j in range(n+2)]))
    for B in (31,64):
        xs,q = leader(B)
        rows.append(run("rational leader",xs,q,[(B+1+i) % 8 for i in range(B+2)]))
        check(rows[-1]["high_digit_failures"] == 3, "wrong high digits detected")
    print(json.dumps(dict(checks=checks, rows=rows,
                          scope="Exact finite checks. J entries floored in units 1e-12. "
                                "Leader labels are n mod 8. No completion tail added."),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
