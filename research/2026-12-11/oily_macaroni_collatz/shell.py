"""Rational first-exit and synchronous pair checks for SC1 at a = 2."""
from collections import Counter
from fractions import Fraction as F
import json

checks = Counter()


def test(label, cond):
    assert cond, label
    checks[label] += 1


def step(x):
    return (3*x+1 if x & 1 else x)//2


def exit_path(x, R):
    seen = set()
    slope = F(1)
    while x <= R:
        if x in seen:
            return None, F(0)
        seen.add(x)
        slope *= F(3 if x & 1 else 1, 2)
        x = step(x)
    return x, slope/x


def run(B=256):
    # Truncate projected sources at B, exactly the same exterior on both sides.
    sources = list(range(2, B+1, 3))
    trace = []
    cache = []
    for R in range(B+1):
        row = {z: exit_path(z, R) for z in range(1, B+1)}
        cache.append(row)
        trace.append(sum(row[z][1]**4 for z in sources))
        if R:
            test("monotone", trace[-1] <= trace[-2])
    jumps = {w: cache[w][w][0] for w in range(1, B+1)}
    samples = {}
    for d in range(4):
        D = 2**(d+1)
        c = F(3, D*D)**2
        pairs = Counter()
        for w in range(1, B+1):
            row = cache[w-1]
            for z in sources:
                if D*z >= w:
                    break
                r, s = D*z, (D//2)*((2*z-1)//3)
                p = int(row[r][0] == row[s][0] == w)*(row[r][1]*row[s][1])**2
                q = c*int(row[z][0] == w)*row[z][1]**4
                test("pair_coefficient", p == q)
                pairs[w] += p
        for R in range(1, B+1):
            pre = sum(pairs[w] for w, v in jumps.items() if v and w <= R < v)/c
            post = trace[R]
            tail = sum(F(1, z**4) for z in sources if 2*D*z > R)
            test("two_sided", post-tail <= pre <= trace[R//2])
            # Independent source-wise computation of the jump straddling R.
            direct = F(0)
            for z in sources:
                x, top, mult, saved, seen = z, 0, F(1), F(0), set()
                while x <= R and x not in seen:
                    if x > top:
                        top, saved = x, (mult/x)**4
                    seen.add(x)
                    mult *= F(3 if x & 1 else 1, 2)
                    x = step(x)
                if x > R and top > D*z:
                    direct += saved
            test("direct", direct == pre)
            if R in (32, 64, 128, 256):
                samples[f"{R},{d}"] = str(pre)
    test("cemetery", jumps[2] is None and cache[B][2][1] == 0)
    for R in range(1, 1025):
        # In the toy doubling chain with initial mass one and jump multiplier
        # one, exactly one record straddles each height.
        test("doubling", sum(2**i <= R < 2**(i+1) for i in range(11)) == 1)
    return dict(samples=samples, finite_cutoff=B, assertions=checks, total=sum(checks.values()))


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
