"""Compare a sparse ternary BBP readout with the exact chronological rational."""
import json
from collections import Counter
from fractions import Fraction


LANES = {1: 4, 4: -2, 5: -1, 6: -1}


def top_power(n):
    exponent, power = 0, 1
    while 3 * power <= 8 * n:
        exponent, power = exponent + 1, 3 * power
    return exponent, power


def v3(x):
    count = 0
    while x and x % 3 == 0:
        x //= 3
        count += 1
    return count


def read_rational(x, mod):
    return x.numerator * pow(x.denominator, -1, mod) % mod


def sparse(n, digits, skip_edge=False):
    exponent, top = top_power(n)
    stride = 3 ** max(0, exponent - digits + 1 + int(skip_edge))
    mod = 3 ** digits
    value = 0
    for a in range(stride, 8*n + 1, stride):
        lane = a % 8
        if lane not in LANES:
            continue
        clock = (a + 7) // 8
        valuation = v3(a)
        unit = a // 3 ** valuation
        value += (top // (3 ** valuation)) * LANES[lane] * pow(unit, -1, mod) * pow(16, -clock, mod)
    return value % mod


def predicted_depth(n):
    exponent, top = top_power(n)
    if exponent % 2 == 0 or 8*n >= 2*top:
        return exponent
    return exponent - 1 - int(8*n >= 5 * (top // 3))


def run():
    x = Fraction()
    checks = 0
    mutation_witness = {}
    losses = Counter()
    for n in range(1, 1025):
        x *= 16
        x += sum(Fraction(w, 8*(n-1) + j) for j,w in LANES.items())
        exponent, top = top_power(n)
        depth = v3(x.denominator)
        assert depth == predicted_depth(n)
        loss = exponent - depth
        losses[loss] += 1
        for r in range(1,6):
            mod = 3**r
            phase = pow(16, n, mod)
            want = read_rational(top*x,mod) * pow(phase, -1, mod) % mod
            assert sparse(n,r) == want
            want_unit = read_rational((3**depth)*x,mod)
            normalized = sparse(n,r+2)
            assert normalized % (3**loss) == 0
            untwisted = normalized // (3**loss)
            assert untwisted * phase % mod == want_unit
            if 'omitted_address_layer' not in mutation_witness and sparse(n,r,True) != want:
                mutation_witness['omitted_address_layer'] = [n,r]
            if 'omitted_clock_factor' not in mutation_witness and untwisted % mod != want_unit:
                mutation_witness['omitted_clock_factor'] = [n,r]
            if loss == 2 and 'truncated_guard_digit' not in mutation_witness:
                wrong = (sparse(n,r+1) // 9) * phase % mod
                if wrong != want_unit:
                    mutation_witness['truncated_guard_digit'] = [n,r]
            checks += 1
    assert len(mutation_witness)==3 and set(losses)=={0,1,2}

    # Check each potential birth, plus its neighboring constant intervals, directly
    # at distant address shells. The clock after the birth sees no further birth
    # when stride>8 and two consecutive occupied clocks differ by at least two.
    around_births = 0
    for exponent in (13,24,41):
        top = 3**exponent
        for r in (1,2,3,5):
            stride = 3**(exponent-r+1)
            for a in range(top,3*top,stride):
                n = (a+7)//8
                if top <= 8*(n-2) and 8*(n+1) < 3*top:
                    before, after = sparse(n-1,r), sparse(n,r)
                    assert before == sparse(n-2,r)
                    assert after == sparse(n+1,r)
                    assert (before != after) == (a%8 in LANES)
                    around_births += 1
    print(json.dumps({"chronological_full_fraction_clocks":1024,
                      "exact_sparse_and_unit_checks_each":checks,
                      "rational_prefix_depth_loss_counts":dict(sorted(losses.items())),
                      "distant_shell_levels":[13,24,41],
                      "distant_birth_neighborhoods_checked":around_births,
                      "mutation_witness_clock_and_digits":mutation_witness},indent=2))


if __name__ == '__main__':
    run()
