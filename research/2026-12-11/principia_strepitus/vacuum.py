"""Exact finite controls for VACUUM.md. Run with Python 3.10+ and no -O."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from json import dumps
from math import comb, isqrt, lcm

LABELS = (4,) * 6 + (5,) * 4 + (6,) * 5
CODES = (0, 0, 6, 4, 5, 0, 0)


def p(k):
    return Q(1, 16 ** (k + 1))


def gap(k, j):
    return (8 * k + 1) * (8 * k + j)


def g(k, j):
    return Q(1, gap(k, j))


@cache
def t(k):
    return sum(g(k, j) for j in LABELS)


@cache
def chi(n):
    return sum((p(k) * t(k) for k in range(n)), Q(0))


def remainder(n):
    return Q(1, 16**n) * g(n, 4)


def root_bracket(x, bits):
    scale = 1 << bits
    a = isqrt(x.numerator * scale**2 // x.denominator)
    lo, hi = Q(a, scale), Q(a + 1, scale)
    assert lo**2 <= x < hi**2
    return lo, hi


def vacuum():
    # Group the 2^15 equally likely signs by the three positive counts.
    sizes = tuple(Counter(LABELS).values())
    total = 0
    mean = [0] * 3
    cov = [[0] * 3 for _ in range(3)]
    for counts in product(*(range(m + 1) for m in sizes)):
        weight = 1
        for m, c in zip(sizes, counts):
            weight *= comb(m, c)
        signs = [2 * c - m for m, c in zip(sizes, counts)]
        total += weight
        for i in range(3):
            mean[i] += signs[i] * weight
            for j in range(3):
                cov[i][j] += weight * signs[i] * signs[j]
    assert total == 2**15 and mean == [0, 0, 0]
    assert cov == [[total * sizes[i] * (i == j) for j in range(3)] for i in range(3)]
    raw = 0
    for k in range(160):
        s = 8 * k + 1
        split = Q(4, s) - Q(2, s + 3) - Q(1, s + 4) - Q(1, s + 5)
        raw = 16 * raw + split
        assert raw == 16 ** (k + 1) * chi(k + 1)
        assert t(k) == split == sum(Q(cov[i][i], total) * g(k, i + 4) for i in range(3))
        assert 0 < t(k + 1) < t(k)
        assert t(k) / 15 <= g(k, 4)
    fields = (Q(1, 64), Q(-1, 2), Q(3, 2), Q(16))
    levels = (1, 3, 16)
    for n, u in product(levels, fields):
        low = high = Q(0)
        for k in range(n):
            for j in LABELS:
                d = gap(k, j)
                a, b = root_bracket(d * d + 4 * u * u * p(k), 160)
                low += (a - d) / 2
                high += (b - d) / 2
        assert 0 <= chi(n) - high / u**2 <= chi(n) - low / u**2 <= u**2 / 64
    return {
        "signs_per_layer": total,
        "group_sum_covariance": [[v // total for v in row] for row in cov],
        "levels_checked_for_raw_and_variance": 160,
        "finite_field_levels": levels,
        "fields": list(map(str, fields)),
        "sqrt_bracket_bits": 160,
    }


def hex_window(n, delta=0):
    for extra in range(3, 36):
        m = n + extra
        y = (chi(m) - delta) * 16 ** (n + 2)
        if int(y) == int(y + 16 ** (n + 2) * remainder(m)):
            return f"{int(y) % 256:02x}"
    raise ArithmeticError("uncertified hex window")


def bernoulli(p0, q0, bits):
    assert 0 < q0 < p0 <= Q(1, 4)
    a, b = root_bracket(p0 * q0, bits)
    c, d = root_bracket((1 - p0) * (1 - q0), bits)
    lo, hi = 1 - b - d, 1 - a - c
    rate = (p0 - q0) ** 2 / p0
    assert rate / 8 <= lo <= hi <= rate
    return lo, hi


def faults():
    assert "".join(hex_window(n) for n in range(0, 32, 2)) == "3243f6a8885a308d313198a2e0370734"
    examples = []
    for k in range(129):
        ell = (8 * k + 1) * (8 * k + 4) * (8 * k + 5)
        n = k + 1 + ((ell // 2).bit_length() - 1) // 4
        delta = p(k) * (g(k, 4) - g(k, 5))
        assert delta == p(k) / ell
        separation = 16**n * delta
        assert Q(1, 32) < separation <= Q(1, 2)
        raw = [int((chi(n) - d) * 16 ** (n + 2)) % 256 for d in (0, delta)]
        assert raw[0] != raw[1]
        clean, changed = hex_window(n), hex_window(n, delta)
        assert clean != changed
        lo, hi = bernoulli(g(k, 4), g(k, 5), 160)
        # For the unmarked control, reject all clocks past k and emit zero.
        # The coordinate weights at clocks through k are unchanged.
        a, b = bernoulli(chi(k + 1), chi(k + 1) - delta, 8 * k + 160)
        d, e = gap(k, 4), gap(k, 5)
        shift_integral = Q(d * d, 2*d - 4) + Q(e * e, 2*e - 4) - Q(2*d*e, d + e - 4)
        factored = Q((e - d)**2, 2*(d + e - 4)) * (1 + Q(4, (d - 2)*(e - 2)))
        assert shift_integral == factored and 0 < shift_integral <= 1
        x, y = root_bracket(Q(4*d*e, (d + e)**2), 128)
        rate = Q((e - d)**2, d*d)
        assert rate / 16 <= 1 - y <= 1 - x <= rate / 4
        if k in (0, 1, 2, 7, 16, 64, 128):
            examples.append({
                "K": k,
                "window_at_n": n,
                "completed_hex": [clean, changed],
                "raw_hex": [f"{v:02x}" for v in raw],
                "separation": str(separation),
                "jump_weighted_square_integral": str(shift_integral),
                "jump_addressed_inverse_deficit_floor": [int(1/(1-x)), int(1/(1-y))],
                "floor_reciprocal_affinity_deficit": {
                    "addressed": [int(1 / hi), int(1 / lo)],
                    "joint": [int(1 / (p(k) * hi)), int(1 / (p(k) * lo))],
                    "unmarked_truncated": [int(1 / b), int(1 / a)],
                },
            })
    return {"K_inclusive": [0, 128], "examples": examples}


def codes():
    labels = range(2, 9)
    scales = tuple(lcm(*(gap(k, j) for j in labels)) for k in (0, 1))
    coeff = [[s // gap(k, j) for j in labels] for k, s in enumerate(scales)]
    target = [int(s * t(k)) for k, s in enumerate(scales)]
    assert [Q(y, s) for y, s in zip(target, scales)] == [Q(47, 15), Q(106, 819)]
    count = first = second = pair = 0
    best = None
    closest = []
    for bars in combinations(range(21), 6):
        cuts = (-1, *bars, 21)
        m = tuple(y - x - 1 for x, y in zip(cuts, cuts[1:]))
        count += 1
        u, v = [sum(w * z for w, z in zip(row, m)) - y for row, y in zip(coeff, target)]
        first += u == 0
        second += v == 0
        if u == v == 0:
            pair += 1
            assert m == CODES
            continue
        dist = max(abs(u) * scales[1], abs(v) * scales[0])
        if best is None or dist < best:
            best = dist
            closest = []
        if dist == best:
            closest.append(m)
    sep = Q(best, scales[0] * scales[1])
    assert (count, first, second, pair) == (comb(21, 6), 38, 4, 1)
    assert sep == Q(2, 27027) and (0, 1, 2, 9, 3, 0, 0) in closest
    return {
        "codes": count, "t0_matches": first, "t1_matches": second, "pair_matches": pair,
        "nearest_max_norm": str(sep), "closest_distinct": closest,
    }


def three_way():
    cases = []
    for k0 in (0, 1, 3, 17, 64):
        cells = list(product((k0, k0 + 1), (4, 6)))
        eps = min(g(k, j) for k, j in cells) * p(k0 + 1) / 4
        change = {}
        parity = {}
        for k, j in cells:
            sign = (1 if k == k0 else -1) * (1 if j == 4 else -1)
            base = g(k, j)
            after = base + eps * sign / p(k)
            assert 0 < after < 1
            for y in (0, 1):
                before_mass = p(k) * (base if y else 1 - base)
                after_mass = p(k) * (after if y else 1 - after)
                change[k, j, y] = after_mass - before_mass
                parity[k, j, y] = sign * (2 * y - 1)
        for pair in combinations(range(3), 2):
            diff = Counter()
            for atom, delta in change.items():
                diff[tuple(atom[i] for i in pair)] += delta
            assert len(diff) == 4 and all(d == 0 for d in diff.values())
        contrast = sum(change[x] * parity[x] for x in change)
        tv = sum(map(abs, change.values())) / 2
        assert contrast == 8 * eps and tv == 4 * eps
        cases.append({"first_clock": k0, "contrast": str(contrast), "TV": str(tv)})
    return cases


def budget(k):
    return Q(1, 2 ** (k + 2)) * g(k, 6)


def tail_program():
    cases = []
    for start in (0, 1, 4, 12, 31):
        radius = p(start) * budget(start) / 2
        scale = 16
        while Q(1, scale) >= radius / 4:
            scale *= 16
        # Choose a terminating target provably below the true response.
        target = Q(int(chi(start + 40) * scale) - 1, scale)
        correction = 0
        for k in range(start, start + 33):
            bound = p(k) * budget(k) / 2
            m = k + 1
            while remainder(m) > p(k + 1) * budget(k + 1) / 4:
                m += 1
            upper = target - correction - chi(m)
            lower = upper - remainder(m)
            assert -bound <= lower <= upper <= bound
            if k == start:
                assert upper < 0
            if k == start + 32:
                break
            error = (upper + lower) / (2 * p(k))
            assert abs(error) < budget(k) and 0 < g(k, 6) + error < Q(1, 4)
            correction += p(k) * error
        cases.append({"first_clock": start, "target": str(target), "final_error_bound": str(bound)})
    return {"corrections_per_case": 32, "cases": cases}


def machin_control():
    def atan_inv(d, terms):
        a = sum(Q((-1) ** i, (2 * i + 1) * d ** (2 * i + 1)) for i in range(terms))
        b = a + Q((-1) ** terms, (2 * terms + 1) * d ** (2 * terms + 1))
        return min(a, b), max(a, b)

    a, b = atan_inv(5, 240)
    c, d = atan_inv(239, 90)
    lower, upper = a - d / 4, b - c / 4
    n = 150
    assert max(lower, chi(n)) < min(upper, chi(n) + remainder(n))
    scale = 16**144
    prefix = int(lower * scale)
    assert prefix == int(upper * scale) == int(chi(n) * scale)
    assert prefix == int((chi(n) + remainder(n)) * scale)
    return {"atan_terms": [240, 90], "layers": n, "certified_common_hex": f"{prefix:0144x}"}


def timed_decode():
    def pos(k, j):
        return k + 1 + gap(k, j)

    n = 9
    m = pos(n - 1, 8)
    tables = {
        "stationary": [CODES] * (n + 1),
        "all_max": [(0, 0, 0, 0, 0, 0, 15)] * (n + 1),
        "moving": [tuple(15 * (i == (k + 1) % 7) for i in range(7)) for k in range(n + 1)],
        "mixed": [tuple([k, 1, 0, 0, 1, 0, 13-k]) for k in range(n + 1)],
    }
    for table in tables.values():
        q = sum(p(k) * Q(v, 16**gap(k, j)) for k, row in enumerate(table)
                for j, v in enumerate(row, 2) if v)
        scaled = q * 16**m
        assert 0 < scaled - int(scaled) <= Q(1, 16)
        for err in (-Q(1, 4), 0, Q(1, 4)):
            raw = round(scaled + err)
            for k in range(n):
                decoded = tuple((raw >> (4 * (m - pos(k, j)))) % 16 for j in range(2, 9))
                assert decoded == table[k]
        ell = pos(n - 1, 7)
        scaled = q * 16**ell
        assert 0 < scaled - int(scaled) <= Q(1, 16)
        for err in (-Q(1, 4), 0, Q(1, 4)):
            raw = round(scaled + err)
            row = tuple((raw >> (4 * (ell - pos(n - 1, j)))) % 16 for j in range(2, 8))
            assert (*row, 15 - sum(row)) == table[n - 1]
    return {"decoded_rows": n, "last_hex_position": m, "sufficient_hex_position": ell,
            "tables": list(tables)}


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    print(dumps({
        "schema": "strepitus.vacuum.v1",
        "vacuum": vacuum(),
        "independent_pi_interval": machin_control(),
        "faults": faults(),
        "stationary": codes(),
        "timed_survival": timed_decode(),
        "three_way": three_way(),
        "tail_program": tail_program(),
    }, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
