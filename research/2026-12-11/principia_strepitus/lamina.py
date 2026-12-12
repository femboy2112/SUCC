"""Exact finite controls for LAMINA.md. Python standard library, stdout only."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import json
from math import floor, isqrt, prod

B = 16


def require(condition):
    if not condition:
        raise AssertionError("Lamina control failed")


def v(t):
    return t * (1 - t)


def drive(j):
    s = 8 * j - 7
    result = F(4, s) - F(2, s + 3) - F(1, s + 4) - F(1, s + 5)
    require(result == sum(F(k, s * (s + a)) for k, a in [(6, 3), (4, 4), (5, 5)]))
    require(result.denominator % 2 == 1)
    return result


def heads(depth):
    values = [F(0)]
    for j in range(1, depth + 1):
        values.append(B * values[-1] + drive(j))
    return values


def integrate(depth):
    u = heads(depth)
    r = [None] + [drive(j) for j in range(1, depth + 1)]
    # Include every input, pre-rotation output and post-rotation branch cut.
    cuts = {F(1)}
    for j in range(1, depth + 1):
        for shift in (F(0), B * u[j - 1], u[j]):
            cuts.update((k + (-shift) % 1) / B**j for k in range(B**j))
    edges = sorted(cuts)
    a_mass, b_mass = defaultdict(F), defaultdict(F)
    mean_w = [F(0)] * depth
    moment = [F(0)] * depth
    mean = [F(0)] * depth
    drop_gap = F(0)
    joint = set()
    for left, right in zip(edges, edges[1:]):
        mass = right - left
        # Half-open branches allow evaluation at the left endpoint.
        x = y = left
        a = c = signed = bare = 0
        for idx in range(depth):
            j = idx + 1
            digit_a, x = divmod(B * x, 1)
            digit_b, pre = divmod(B * y, 1)
            w, y = divmod(pre + r[j], 1)
            a = B * a + digit_a
            c = B * c + digit_b
            signed = B * signed + digit_b + w - digit_a
            bare = B * bare + digit_b - digit_a
            require(signed == floor(B**j * left % 1 + u[j]))
            require(signed - u[j] == x - y)
            require((y - x) % 1 == u[j] % 1)
            mean_w[idx] += mass * w
            mean[idx] += mass * signed
            moment[idx] += mass * (signed - u[j])**2
        a_mass[a] += mass
        b_mass[c] += mass
        joint.add((a, c))
        require(signed - bare >= 3 * B**(depth - 1))
        drop_gap += mass * F(signed - bare, B**depth)
    for law in (a_mass, b_mass):
        require(len(law) == B**depth and set(law.values()) == {F(1, B**depth)})
    require(mean == u[1:] and mean_w == r[1:])
    require(moment == [v(z % 1) for z in u[1:]])
    require(drop_gap == u[-1] / B**depth)
    return {
        "depth": depth,
        "atoms": len(edges) - 1,
        "words_per_tape": len(a_mass),
        "mass_each_word": str(a_mass[0]),
        "observed_joint_support": len(joint),
        "independent_joint_support": B**(2 * depth),
        "mean_pulses": list(map(str, mean_w)),
        "scaled_rounding_variances": list(map(str, moment)),
        "mean_loss_delete_all_pulses": str(drop_gap),
    }


def stream(depth):
    """Resolve the three channels using only an integer prefix. Exact test seeds."""
    u = heads(depth)
    seeds = [F(0), F(1, 7), F(83, 97), F(4095, 4096), F(54321, 65537)]
    # On either side of the final threshold, inside the same long cylinder.
    threshold = (1 - (u[depth] % 1)) / B**depth
    seeds.extend(threshold + sign * F(1, B**(depth + 24)) for sign in (-1, 1))
    reads = []
    for seed in seeds:
        digits = prefix = old = 0
        x = y = seed

        def consume():
            nonlocal prefix, digits
            # Source only. The reader receives a single symbol each call.
            digits += 1
            prefix = B * prefix + floor(B**digits * seed) % B

        for j in range(1, depth + 1):
            if digits < j:
                consume()

            def carry(t):
                while digits <= depth + 64:
                    size = B**(digits - j)
                    low = F(prefix % size, size)
                    if low + t >= 1:
                        return 1
                    if low + F(1, size) + t <= 1:
                        return 0
                    consume()
                raise AssertionError("excess delay for fixed control")

            report = floor(u[j]) + carry(u[j] % 1)
            extra = carry((B * u[j-1]) % 1)
            a = (prefix // B**(digits - j)) % B
            c = (a + floor(B * u[j-1]) + extra) % B
            w = report - B * old + a - c
            old = report
            # Oracle for tests only, with the whole rational seed.
            aa, x = divmod(B * x, 1)
            cc, rem = divmod(B * y, 1)
            ww, y = divmod(rem + drive(j), 1)
            require((a, c, w) == (aa, cc, ww))
        reads.append(digits)
    require(max(reads) > depth + 12)
    return {"horizon": depth, "input_reads_in_fixture_order": reads}


def reverse_grid():
    # Periodic reference for the conditioning lemma only.
    angle = F(7, 19)
    tests = 0
    for i in range(1, 9):
        x = B**i * angle % 1
        for lag in range(1, 4):
            d = B**lag
            z = d * x % 1
            cov = 0
            # The count can only change at 1-z.
            for a, c in ((0, 1 - z), (1 - z, 1)):
                y = (a + c) / 2
                count = sum(k + y >= d * (1 - x) for k in range(d))
                later = int(y >= 1 - z) - z
                cond = F(count, d) - x
                require(d * cond == later)
                cov += (c - a) * cond * later
                tests += 1
            require(cov == v(z) / d)
    require(F(3, 28) * v(F(5, 15)) + F(25, 28) * v(F(3, 15)) == F(1, 6))
    return {"reference": str(angle), "conditional_cells": tests,
            "hostile_variance_rate": "1/6", "hostile_missing_digits": 14}


def pulse_pairs(n):
    # Finite completion by setting subsequent drives to zero. All endpoints exact.
    t = [F(0)] * (n + 1)
    for i in range(n, 0, -1):
        t[i - 1] = (drive(i) + t[i]) / B
    excluded = other = 0
    total = 0
    for i in range(2, n):
        lo, hi = t[i], B * t[i - 1]
        require(hi - lo == drive(i) and hi < 1)
        if i >= 3:
            require(B * hi < 1 and B * lo / B == hi - drive(i))
        for j in range(i + 1, n + 1):
            p, q = t[j], B * t[j - 1]
            d = B**(j - i)

            def area(x):
                k, u = divmod(d * x, 1)
                return (k * (q - p) + max(0, min(q, u) - p)) / d

            joint = area(hi) - area(lo)
            require(0 <= joint <= F(47, 15) * (hi - lo) * (q - p))
            if d * hi <= 1:
                excluded += 1
                require(joint == 0)
            else:
                other += 1
            total += joint
    require(excluded and other and total > 0)
    return {"zero_tail_after": n, "excluded_pairs": excluded,
            "other_pairs": other, "sum_joint_probabilities": str(total)}


def finite_cost(n):
    # Finite necessary primes, incl. the extra classes above 4N-1.
    primes = [p for p in range(7, 8 * n - 6)
              if (p <= 4 * n - 1 or p % 8 in (1, 5))
              and all(p % k for k in range(2, isqrt(p) + 1))]
    for p in primes:
        j = {1: (p + 7) // 8, 5: (p + 3) // 8}.get(p % 8, (p + 1) // 4)
        require(1 <= j <= n and drive(j).denominator % p == 0)
    necessary = prod(primes)
    bound = ((necessary - 1).bit_length() + 3) // 4
    require(B**(bound - 1) < necessary <= B**bound)
    return {"N": n, "required_prime_count": len(primes), "states_at_least": bound}


def silent_test():
    # Small complete factorial with a self-loop, 2-cycle and emitting edges.
    hist = defaultdict(int)
    for edges in product((None, 0, 1), repeat=4):
        a, c, d, f = edges
        det = ((2 - (a, c).count(0)) * (2 - (d, f).count(1))
               - (a, c).count(1) * (d, f).count(0))
        good = sum(x != 0 and y != 1 and (x, y) != (1, 0)
                   for x, y in product((a, c), (d, f)))
        require(det == good)
        hist[det] += 1
    return {"binary_two_state_choices_by_determinant": dict(sorted(hist.items()))}


if __name__ == "__main__":
    print(json.dumps({
        "exact_rational_partition": integrate(3),
        "buffered_reader": stream(32),
        "pulse_intersections": pulse_pairs(24),
        "conditioning": reverse_grid(),
        "homogeneous_emitter": [finite_cost(n) for n in (8, 16, 64, 256, 1024)],
        "determinant": silent_test(),
    }, sort_keys=True, indent=2))
