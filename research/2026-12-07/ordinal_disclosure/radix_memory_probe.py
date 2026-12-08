"""Native radix register and finite prime/jet observations of actually omitted digits."""
from fractions import Fraction
from itertools import product
import json
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "inferential_dichotomies"))
from marked_holdout import read_streams


def source_steps():
    taps = ((1, 4), (4, -2), (5, -1), (6, -1))
    trials = 0
    for seed in range(16):
        phase = Fraction(seed, 16)
        memory = 3
        for n in range(1, 32):
            force = sum(Fraction(w, 8*(n-1)+r) for r, w in taps)
            d = (16*phase).__floor__()
            new_phase = (16*phase+force) % 1
            new_memory = 16*memory+d
            assert (new_memory % 16 + (new_phase-force) % 1)/16 == phase
            assert (new_memory-new_memory % 16)//16 == memory
            phase, memory = new_phase, new_memory
            trials += 1
    for age, depth in product(range(31), range(130)):
        outputs = {(16**age * d) % 2**depth for d in range(16)}
        assert len(outputs) == 2**max(0, min(4, depth-4*age))
        for digit in (0, 4, 5, 15):
            tail = (16**age * digit) % 100
            assert (tail * pow(16, -age, 25)) % 25 == digit
    return trials


def jet_test():
    p = 43
    checks = 0
    for j in range(6):
        d, critical = 7*p**j, p**j
        for precision in range(1, j+3):
            mod = p**precision
            weight = pow(16, d, mod)
            values = {(a+weight*b) % mod for a, b in product(range(16), repeat=2)}
            assert len(values) == (256 if precision == j+2 else 31)
        # Lucas coefficients are computed from base-p digits, without dense giant jets.
        def lucas(n, k):
            result = 1
            while k:
                n, nd = divmod(n, p)
                k, kd = divmod(k, p)
                if kd > nd:
                    return 0
                result = result * comb(nd, kd) % p
            return result
        for k in {0, 1, max(0, critical-1), critical, critical+1}:
            coefficient = lucas(d, k)
            if k < 7000 and d <= 7*p**2:
                assert coefficient == comb(d, k) % p
            if 0 < k < critical:
                assert coefficient == 0
            if k == critical:
                assert coefficient == 7
                assert len({((a+b) % p, coefficient*b % p)
                            for a, b in product(range(16), repeat=2)}) == 256
            checks += 1
    return checks


def run():
    pairs = list(product(range(16), repeat=2))
    m = 2701
    mins, cardinalities = [], []
    for d in range(9):
        g = pow(16, d, m)
        mins.append(min(min(g*v % m, -g*v % m) for v in range(1, 16)))
        cardinalities.append(len({(a+g*b) % m for a, b in pairs}))
    assert cardinalities == [31] + [256]*8
    for d in range(63):
        count = len({tuple((a+pow(16, d, p)*b) % p for p in (37, 73, 43)) for a,b in pairs})
        assert count == (31 if d == 0 else 256)

    (stream, _), guard = read_streams(512)
    actual = [int(c, 16) for c in stream]
    cases = []
    for earlier, gap, age in [(3, 9, 117), (10, 42, 263), (27, 63, 187), (18, 301, 28)]:
        later = earlier + gap
        full = masked = 0
        for i, d in enumerate(actual[:later+age+1]):
            full = 16*full+d
            masked = 16*masked+(0 if i in (earlier,later) else d)
        diff = full-masked
        a, b = actual[later], actual[earlier]
        assert diff == 16**age*(a+16**gap*b)
        ports = (37, 73, 43)
        observed = [diff*pow(16, -age, p) % p for p in ports]
        possible = [(x,y) for x,y in pairs
                    if all((x+pow(16, gap, p)*y) % p == t for p,t in zip(ports,observed))]
        assert (a,b) in possible
        assert (len(possible) == 1) if gap % 63 else (len(possible) > 1)
        cases.append(dict(earlier_zero_based=earlier, gap=gap, age=age, digits=[a,b],
                          matches=len(possible), residues=observed))
    return dict(source_inverse_checks=source_steps(), dyadic_grid_cases=31*130,
                minimum_residues=mins, paired_37_73_cardinalities=cardinalities,
                triple_gap_classes=63, jet_checks=jet_test(), pi_digits=512,
                guard=guard, actual_omissions=cases)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
