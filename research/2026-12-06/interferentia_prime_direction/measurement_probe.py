"""Direct prime-scale controls and explicitly sampled loss-depth statistics."""
import argparse
import importlib.util
import json
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

TAPS = (4, 0, 0, -2, -1, -1, 0, 0)
ORDER_NINE = (19, 37, 73, 109)


def prefix_values(p, precision, exponent, endpoints):
    """Literal layer prefixes, folded only by a proved full period."""
    mod = p**precision
    step = p**exponent
    period = 72*mod
    needed = {u % period for u in endpoints}
    cutoff = period if any(u >= period for u in endpoints) else max(needed)
    seeds = []
    for j in range(1, 9):
        a = step*j
        seeds.append(TAPS[(a-1) % 8] * pow(16, -((a-1)//8), mod) % mod)
    multiplier = pow(16, -step, mod)
    octave = 1
    running = 0
    recorded = {0: 0}
    for u in range(1, cutoff+1):
        j = (u-1) % 8
        if seeds[j] and u % p:
            running = (running + octave*seeds[j]*pow(u, -1, mod)) % mod
        if u in needed:
            recorded[u] = running
        if j == 7:
            octave = octave*multiplier % mod
    return {u: ((u//period)*running + recorded[u % period]) % mod for u in endpoints}


def cell_values(p, depth, cells, parity):
    residues = dict.fromkeys(cells, 0)
    for h in range(depth):
        precision = depth-h
        exponent = precision-1 + (parity-depth+1) % 2
        scale = p**(precision-1)
        ends = {m//scale for m in cells}
        layer = prefix_values(p, precision, exponent, ends)
        for m in cells:
            residues[m] += p**h * layer[m//scale]
    return {m: total % p**depth for m, total in residues.items()}


def classify(p, parity):
    cells = list(range(1, p))
    history = []
    for depth in range(1, 5):
        residues = cell_values(p, depth, cells, parity)
        dark = [m for m, residue in residues.items() if residue == 0]
        history.append(dark)
        if not dark:
            return history
        cells = [p*m+d for m in dark for d in range(p)]
    raise AssertionError('four-digit certificate insufficient')


def source_at_clock(p, n, k):
    """Sum the finite physical prefix after splitting each address by v_p."""
    end = 8*n
    total = 0
    for v in range(k+1):
        h = k-v
        hi = end//p**v
        prefix = prefix_values(p, v+1, v, [hi])
        total += p**h * prefix[hi]
    return total % p**(k+1)


def exact_controls():
    # Factor (16^9−1)/(16^3−1) and eliminate the order-1 factor 3.
    assert 16**6+16**3+1 == 3*19*37*73*109
    assert all(pow(16, 9, p) == 1 and pow(16, 3, p) != 1 for p in ORDER_NINE)
    expected = {19: ([[]], [[1, 4, 5, 6, 15, 16, 17], [37, 316], [706], []]),
                73: ([[30, 31, 32], []],)*2,
                109: ([[97, 98, 99], [10820], [1179452], []],)*2}
    controls = {}
    for p, phases in expected.items():
        histories = [classify(p, parity) for parity in (0, 1)]
        assert histories == list(phases)
        k = max(map(len, histories))-1
        first_max_parent = histories[k % 2][-2][0]
        n = (p*first_max_parent+7)//8
        assert p**k <= 8*n < p**(k+1)
        value = source_at_clock(p, n, k)
        prior = source_at_clock(p, n-1, k)
        assert value % p**k == 0 and value != 0 and prior % p**k != 0
        unit = (value//p**k)*pow(16, n-1, p) % p
        assert (n, unit) == {19: (1677, 1), 73: (274, 47), 109: (16070034, 8)}[p]
        controls[str(p)] = dict(phase_cells=histories, first_max_clock=n, state_unit=unit)
    return controls


def first_losses():
    state = Fraction(0)
    first = {}
    for n in range(1, 275):
        state = 16*state + sum(Fraction(w, 8*(n-1)+j)
                               for j, w in enumerate(TAPS, 1) if w)
        for p in (37, 73):
            if p in first:
                continue
            # At these cutoffs k is at most 2; use the exact power envelope.
            envelope = 1
            while envelope*p <= 8*n:
                envelope *= p
            if state.denominator % envelope:
                first[p] = n
    assert first == {37: 116, 73: 274}
    return first


def log_pulse():
    def transform(s):
        numerator = Fraction(30)**(-s) - Fraction(33)**(-s)
        return numerator/(s*(1-Fraction(73)**(-s)))

    h = Fraction(990, 73)
    for s in range(1, 15):
        at_s = transform(s)
        assert transform(-s) == -h**s*at_s
        partial = sum(((Fraction(30*73**j)**(-s) - Fraction(33*73**j)**(-s))/s)
                      for j in range(4))
        assert at_s-partial == Fraction(73)**(-4*s)*at_s
        assert -s*(1-73**s)*transform(-s) == 30**s-33**s
    assert transform(-2) == Fraction(-21, 1184)
    return dict(negative_two=str(transform(-2)), paired_integer_samples=14,
                finite_window_checks=14, scale=str(h))


def statistics(source):
    spec = importlib.util.spec_from_file_location('prior_resolution', source/'resolution_probe.py')
    prior = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prior)
    cert = json.loads((source/'receipt.json').read_text())['resolution']
    results = {}
    with localcontext() as ctx:
        # Smallest probability is 1e-95. Retain the increment to 1 and >35 display digits.
        ctx.prec = 145
        for p in (37, 73):
            depths = prior.DARK_COUNTS[p]
            parents = cert[str(p)]['last_unresolved']
            assert len(parents) == depths[-2] and depths[-1] == 0 and sorted(parents) == parents
            k = len(depths)-1
            first_max = (p*parents[0]+7)//8
            assert first_max == cert[str(p)]['witness']['n']
            survivors = [Fraction(num, (p-1)*p**i) for i,num in enumerate(depths)]
            masses = [a-b for a,b in zip([Fraction(1)]+survivors, survivors)]
            assert sum(masses) == 1 and sum(i*x for i,x in enumerate(masses)) == sum(survivors)
            entropy = Decimal(0)
            for mass in masses:
                if mass:
                    f = Decimal(mass.numerator)/mass.denominator
                    entropy -= f*f.ln()/Decimal(2).ln()
            logmass = sum((1 + Decimal(1)/m).ln() for m in parents)/Decimal(p).ln()
            steps = 1+sum(survivors)
            average = Decimal(steps.numerator)/steps.denominator
            results[str(p)] = dict(max_loss=k, first_max_clock=first_max,
                                   mean_uniform_digits=str(average)[:20],
                                   loss_entropy_uniform_bits=str(entropy)[:20],
                                   uniform_max_probability=str(survivors[-2]),
                                   log_max_probability=format(logmass,'.17E'))
    return results


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=Path(__file__).resolve().parents[1]/'interferentia_nine_clock')
    args = parser.parse_args()
    print(json.dumps(dict(controls=exact_controls(), first_loss_clocks=first_losses(), log_pulse=log_pulse(),
                          loss=statistics(args.source)), indent=2))
