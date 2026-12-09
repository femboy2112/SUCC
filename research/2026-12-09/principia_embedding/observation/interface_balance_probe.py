#!/usr/bin/env python3
"""Exact finite-field calibrations for CAUSAL_INTERFACE_BALANCE.md.

The raw enumerator never calls the affine-fiber reconstructor. Universal
claims are proved in the paper; this script is an exact finite calibration.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path


def points(q, d):
    return list(product(range(q), repeat=d))


def eye(d):
    return [tuple(int(i == j) for j in range(d)) for i in range(d)]


def dot(a, b, q):
    return sum(x*y for x, y in zip(a, b)) % q


def mv(a, x, q):
    return tuple(dot(row, x, q) for row in a)


def add(x, y, q):
    return tuple((a+b) % q for a, b in zip(x, y))


def mm(a, b, q):
    cols = list(zip(*b))
    return [tuple(dot(row, col, q) for col in cols) for row in a]


def rref(a, q, width=None):
    a = [list(row) for row in a]
    width = len(a[0]) if a else (width or 0)
    pivots = []
    r = 0
    for c in range(width):
        found = next((j for j in range(r, len(a)) if a[j][c] % q), None)
        if found is None:
            continue
        a[r], a[found] = a[found], a[r]
        inv = pow(a[r][c] % q, -1, q)
        a[r] = [(v*inv) % q for v in a[r]]
        for j in range(len(a)):
            if j != r:
                coeff = a[j][c]
                a[j] = [(v-coeff*w) % q for v, w in zip(a[j], a[r])]
        pivots.append(c)
        r += 1
        if r == len(a):
            break
    return a, pivots


def rank(a, q, width=None):
    return len(rref(a, q, width)[1])


def kernel(a, q, width):
    rows, pivots = rref(a, q, width)
    basis = []
    for c in range(width):
        if c not in pivots:
            v = [0]*width
            v[c] = 1
            for row, p in zip(rows, pivots):
                v[p] = -row[c] % q
            basis.append(tuple(v))
    return basis


def inverse(a, q):
    d = len(a)
    rows, pivots = rref([tuple(a[i])+tuple(eye(d)[i]) for i in range(d)], q, d)
    assert pivots == list(range(d))
    return [tuple(row[d:]) for row in rows]


def span(basis, q, width):
    result = set()
    for coefficients in product(range(q), repeat=len(basis)):
        result.add(tuple(sum(c*v[j] for c, v in zip(coefficients, basis)) % q
                         for j in range(width)))
    return result


def power_dimension(size, q):
    d = 0
    while size > 1 and size % q == 0:
        size //= q
        d += 1
    assert size == 1
    return d


def initial_offset(q, d, seed):
    return tuple((seed*(j+1)+1) % q for j in range(d))


def before(q, d, n, h, seed, variant):
    # Every choice uses only earlier outcomes and authenticated fixed inputs.
    b = sum((j+1)*y for j, y in enumerate(h))
    if (variant+n) % 3 == 0:
        c = tuple(int(j == (b+n+variant) % d) for j in range(d))
    else:
        c = tuple(((variant+1)*(j+1)+n+b) % q for j in range(d))
    offset = (seed*(n+1)+b+n) % q
    return c, offset


def after(q, d, n, h, y, seed, variant):
    a = [list(row) for row in eye(d)]
    j = (y+n+variant) % d
    l = (j+1) % d
    mode = (variant+n) % 4
    if mode == 0:
        a[j] = [0]*d
    elif mode == 1:
        a[j][l] = (y+1) % q
    elif mode == 2:
        a[j], a[l] = a[l], a[j]
    else:
        a = [[((i+1)*(k+1)+y+n+variant) % q for k in range(d)]
             for i in range(d)]
    offset = tuple((seed*(n+2)+(j+1)*y+sum(h)) % q for j in range(d))
    return [tuple(row) for row in a], offset


def raw_history(q, d, horizon, seed, variant, x):
    r = add(x, initial_offset(q, d, seed), q)
    h = ()
    result = [(h, r)]
    for n in range(horizon):
        c, c0 = before(q, d, n, h, seed, variant)
        y = (dot(c, r, q)+c0) % q
        a, a0 = after(q, d, n, h, y, seed, variant)
        r = add(mv(a, r, q), a0, q)
        h = h+(y,)
        result.append((h, r))
    return result


def reconstruct(q, d, h, seed, variant):
    # Linear reconstruction from the chosen branch, independent of raw x runs.
    phi, a0 = eye(d), initial_offset(q, d, seed)
    equations, rhs = [], []
    for n, y in enumerate(h):
        c, c0 = before(q, d, n, h[:n], seed, variant)
        equations.extend(mm([c], phi, q))
        rhs.append((y-dot(c, a0, q)-c0) % q)
        a, aa = after(q, d, n, h[:n], y, seed, variant)
        phi, a0 = mm(a, phi, q), add(mv(a, a0, q), aa, q)
    n_basis = kernel(equations, q, d)
    u_basis = [mv(phi, v, q) for v in n_basis]
    i = rank(equations, q, d)
    k = d-rank(equations+phi, q, d)
    u = rank(u_basis, q, d)
    assert d == i+k+u
    return equations, tuple(rhs), phi, a0, n_basis, u_basis, (i, k, u)


def all_local_checks(counts):
    for q in (2, 3):
        zero = (0, 0)
        space = frozenset(points(q, 2))
        subspaces = {frozenset([zero]), space}
        for v in space-{zero}:
            subspaces.add(frozenset(tuple(c*a % q for a in v) for c in range(q)))
        for u_set in sorted(subspaces, key=lambda s: (len(s), sorted(s))):
            ub = list(u_set)
            ud = power_dimension(len(u_set), q)
            assert rank(ub, q, 2) == ud
            for c in points(q, 2):
                read_kernel = {v for v in u_set if dot(c, v, q) == 0}
                gamma = power_dimension(len({dot(c, v, q) for v in u_set}), q)
                assert gamma == rank([(dot(c, v, q),) for v in ub], q, 1)
                for entries in points(q, 4):
                    a = [entries[:2], entries[2:]]
                    image = {mv(a, v, q) for v in read_kernel}
                    erased = {v for v in read_kernel if mv(a, v, q) == zero}
                    epsilon = power_dimension(len(erased), q)
                    u_next = power_dimension(len(image), q)
                    assert ud == gamma+epsilon+u_next
                    assert u_next == rank(list(image), q, 2)
                    counts['exhaustive_local_balances'] += 1


def adaptive_checks(counts):
    regimes = [(2, 3, 4, range(12)), (3, 3, 4, range(12)), (5, 3, 4, range(8))]
    ledger_examples = []
    for q, d, horizon, variants in regimes:
        inputs = points(q, d)
        for variant in variants:
            seed = variant+2
            grouped = [defaultdict(list) for _ in range(horizon+1)]
            for x in inputs:
                for n, (h, r) in enumerate(raw_history(q, d, horizon, seed, variant, x)):
                    grouped[n][h].append((x, r))
                counts['adaptive_raw_trajectories'] += 1
            for n, groups in enumerate(grouped):
                for h, pairs in sorted(groups.items()):
                    equations, rhs, phi, a0, nb, ub, ledger = reconstruct(q, d, h, seed, variant)
                    i, k, u = ledger
                    enumerated_fiber = {x for x in inputs if mv(equations, x, q) == rhs}
                    assert enumerated_fiber == {x for x, _ in pairs}
                    assert len(pairs) == q**(d-i)
                    assert all(add(mv(phi, x, q), a0, q) == r for x, r in pairs)
                    actual_current = Counter(r for _, r in pairs)
                    assert len(actual_current) == q**u
                    assert set(actual_current.values()) == {q**k}
                    # Remove dependent image rows before enumerating their span.
                    reduced, _ = rref(ub, q, d)
                    basis = [tuple(row) for row in reduced if any(row)]
                    u_set = span(basis, q, d)
                    anchor = pairs[0][1]
                    assert {add(anchor, v, q) for v in u_set} == set(actual_current)
                    for target in eye(d)+[tuple(1 for _ in range(d))]:
                        target_rank = rank([(dot(target, v, q),) for v in ub], q, 1)
                        target_values = {dot(target, r, q) for _, r in pairs}
                        assert len(target_values) == q**target_rank
                        counts['target_memory_counts'] += 1
                    # Invertible transported R frame and output scale.
                    s = [list(row) for row in eye(d)]
                    s[0][1] = 1
                    s = [tuple(row) for row in s]
                    sinv = inverse(s, q)
                    assert mm(s, sinv, q) == eye(d)
                    scale = q-1
                    hg = [tuple(scale*z % q for z in row) for row in equations]
                    phig = mm(s, phi, q)
                    ug = [mv(phig, v, q) for v in kernel(hg, q, d)]
                    assert (rank(hg, q, d), d-rank(hg+phig, q, d), rank(ug, q, d)) == ledger
                    assert all(add(mv(phig, x, q), mv(s, a0, q), q) == mv(s, r, q)
                               for x, r in pairs)
                    counts['gauge_transport_fibers'] += 1
                    counts['adaptive_affine_fibers'] += 1
                    if n == horizon and i and k and u and len(ledger_examples) < 6:
                        ledger_examples.append({'q': q, 'variant': variant, 'history': h,
                                                'acquired_merger_current': ledger})
                    if n < horizon:
                        c, c0 = before(q, d, n, h, seed, variant)
                        gamma = rank([(dot(c, v, q),) for v in ub], q, 1)
                        kernel_read = {v for v in u_set if dot(c, v, q) == 0}
                        outcomes = {dot(c, r, q)+c0 for _, r in pairs}
                        outcomes = {y % q for y in outcomes}
                        assert len(outcomes) == q**gamma
                        for y in outcomes:
                            a, aa = after(q, d, n, h, y, seed, variant)
                            epsilon = power_dimension(len({v for v in kernel_read
                                                           if not any(mv(a, v, q))}), q)
                            next_ledger = reconstruct(q, d, h+(y,), seed, variant)[-1]
                            assert next_ledger == (i+gamma, k+epsilon, u-gamma-epsilon)
                            counts['adaptive_step_balances'] += 1
    assert ledger_examples, 'Calibration must include all three nonzero terms.'
    return ledger_examples


def reversible_checks(counts):
    for q in (2, 3):
        initials = points(q, 2)
        for entries in points(q, 9):
            m = [entries[:3], entries[3:6], entries[6:]]
            if rank(m, q, 3) != 3:
                continue
            grouped = defaultdict(set)
            joint = set()
            for x in initials:
                out = mv(m, (0,)+x, q)
                grouped[out[0]].add(out[1:])
                joint.add(out)
            g = [m[0][1:]]
            r = rank(g, q, 2)
            assert len(joint) == q**2
            assert len(grouped) == q**r
            assert {len(v) for v in grouped.values()} == {q**(2-r)}
            assert 2-r >= 1
            counts['complete_reversible_capacity_maps'] += 1


def hostile_checks(counts):
    q, d = 3, 2
    initials = points(q, d)
    reset_pairs = {((), (0, 0)) for _ in initials}
    assert len(reset_pairs) == 1 < len(initials)
    reset_phi = [(0, 0), (0, 0)]
    reset_ledger = (rank([], q, d), d-rank(reset_phi, q, d),
                    rank([mv(reset_phi, v, q) for v in eye(d)], q, d))
    assert reset_ledger == (0, 2, 0)
    swapped = {(x, (0, 0)) for x in initials}
    assert len(swapped) == q**d
    counts['reset_and_accounted_swap_controls'] += 2
    remembered = defaultdict(set)
    forgotten = defaultdict(set)
    for x, z in initials:
        remembered[(x, z)].add((x, z))
        forgotten[z].add((x, z))
    assert {len(v) for v in remembered.values()} == {1}
    assert {len(v) for v in forgotten.values()} == {q}
    counts['forgotten_transcript_mutations_rejected'] += 1
    tables = []
    for z in range(5):
        cells = {}
        for beta, coupling in product((0, 1), repeat=2):
            state_after = mv([(1, coupling), (0, 1)], (0, z), 5)
            cells[beta, coupling] = dot((beta, 0), state_after, 5)
        contrast = (cells[1, 1]-cells[1, 0]-cells[0, 1]+cells[0, 0]) % 5
        assert contrast == z
        if z:
            assert cells[1, 1] != 0  # Both omitted-memory and omitted-coupling mutants.
            counts['hidden_initial_mutations_rejected'] += 1
            counts['missing_coupling_mutations_rejected'] += 1
        tables.append({'hidden_initial': z, 'cells_00_10_01_11':
                       [cells[0, 0], cells[1, 0], cells[0, 1], cells[1, 1]],
                       'signed_contrast_mod5': contrast})
        counts['complete_factorial_tables'] += 1
    # A single scalar port reveals every coordinate of a cyclic shift over time.
    for d in range(1, 7):
        a = [tuple(int(j == (i+1) % d) for j in range(d)) for i in range(d)]
        phi = eye(d)
        h = []
        for _ in range(d):
            h.append(tuple(phi[0]))
            phi = mm(a, phi, 2)
        assert rank(h, 2, d) == d
        counts['one_port_time_vs_record_controls'] += 1
    return tables


def reaction_register_checks(counts):
    q, d = 2, 2
    initials = points(q, d)
    examples = []
    for entries in points(q, 16):
        m = [entries[4*j:4*j+4] for j in range(4)]
        if rank(m, q, 4) != 4:
            continue
        g = [m[0][2:]]
        phi = [m[2][2:], m[3][2:]]
        lam = [m[1][2:]]
        i = rank(g, q, d)
        k = d-rank(g+phi, q, d)
        u = rank([mv(phi, v, q) for v in kernel(g, q, d)], q, 2)
        assert d == i+k+u
        assert rank(g+phi+lam, q, d) == d
        by_observer = defaultdict(set)
        reaction_given_pair = defaultdict(set)
        for x in initials:
            o, z, r1, r2 = mv(m, (0, 0)+x, q)
            by_observer[o].add((r1, r2))
            reaction_given_pair[(o, r1, r2)].add(z)
        assert {len(rs) for rs in by_observer.values()} == {q**u}
        assert {len(zs) for zs in reaction_given_pair.values()} == {q**k}
        assert len(by_observer) == q**i
        if i == k == 1 and u == 0 and not examples:
            examples.append({'complete_matrix_mod2': m, 'record_reaction_current_ranks': [i, k, u],
                             'falsely_omitting_reaction_demands_hidden_rank': d-i})
        counts['complete_source_reaction_maps'] += 1
    assert examples
    # O and the protected source readout stay fixed. The reaction coordinate
    # alone stores an initial R bit, then returns it through an explicit port.
    for q0 in (2, 3, 5):
        swap = [(1, 0, 0), (0, 0, 1), (0, 1, 0)]
        joint = set()
        for x in range(q0):
            first = mv(swap, (0, 0, x), q0)
            assert first == (0, x, 0)
            second = mv(swap, first, q0)
            assert second == (0, 0, x)
            joint.add(first)
            if x:
                assert second[2] != 0  # Dropping the Z return port predicts zero.
                counts['omitted_reaction_return_mutations_rejected'] += 1
        assert len(joint) == q0 and {o for o, _, _ in joint} == {0}
        counts['fixed_observer_source_reaction_swap_controls'] += 1
    # Every possible four-by-three O/R linear map, including rank zero.
    # A row complement supplies exactly the missing k source-reaction labels.
    d = 3
    for entries in points(2, 12):
        base = [entries[3*j:3*j+3] for j in range(4)]
        r = rank(base, 2, d)
        complement = []
        for e in eye(d):
            if rank(base+complement+[e], 2, d) > rank(base+complement, 2, d):
                complement.append(e)
        assert len(complement) == d-r
        assert rank(base+complement, 2, d) == d
        assert len({mv(base+complement, x, 2) for x in points(2, d)}) == 2**d
        # Removing any one of the necessary extra rows destroys injectivity.
        for j in range(len(complement)):
            shortened = complement[:j]+complement[j+1:]
            assert rank(base+shortened, 2, d) == d-1
            counts['undersized_reaction_completion_mutations_rejected'] += 1
        counts['minimal_reaction_completions'] += 1
    return examples


def source_checks(counts):
    q = 101
    ts = [F(0)]
    for n in range(1, 5):
        g = 15*(F(4, 8*n-7)-F(2, 8*n-4)-F(1, 8*n-3)-F(1, 8*n-2))
        g2 = F(60, 8*n-7)-F(15, 8*n-3)-F(15*(3*n-1), (2*n-1)*(4*n-1))
        assert g == g2
        ts.append(16*ts[-1]+g)
        counts['original_source_lane_equalities'] += 1
    assert all(t.denominator % q for t in ts)
    reduced = [t.numerator*pow(t.denominator, -1, q) % q for t in ts]
    wrong_seed = [(reduced[n]+pow(16, n, q)) % q for n in range(5)]
    assert reduced[0] == 0 and wrong_seed[0] == 1
    a = [(1, 1), (0, 1)]
    h = [(1, 0), (0, 1)]
    assert rank(h, q, 2) == 2
    for x in points(q, 2):
        first = (x[0]+reduced[1]) % q
        r1 = add(mv(a, x, q), (reduced[2], reduced[3]), q)
        second = (r1[1]+reduced[4]) % q
        assert (first, second) == ((x[0]+reduced[1]) % q,
                                  (x[1]+reduced[3]+reduced[4]) % q)
        mutant_first = (x[0]+wrong_seed[1]) % q
        assert first != mutant_first
        counts['source_selected_affine_runs'] += 1
        counts['same_forcing_wrong_seed_outputs_rejected'] += 1
    return {'prime': q, 'original_seed': 0,
            'rational_T': [str(t) for t in ts], 'T_mod_prime': reduced,
            'same_forcing_seed_one_mod_prime': wrong_seed,
            'source_and_mutant_observation_rank': 2}


def main():
    counts = Counter()
    all_local_checks(counts)
    examples = adaptive_checks(counts)
    reversible_checks(counts)
    factorial = hostile_checks(counts)
    reaction = reaction_register_checks(counts)
    source = source_checks(counts)
    path = Path(__file__).resolve()
    receipt = {
        'status': 'PASS',
        'source_sha256': sha256(path.read_bytes()).hexdigest(),
        'arithmetic': 'Exact integers modulo declared primes and Fraction; no float tests',
        'parent_commit': '048920ba0355d5bbef4f283d35471b1eaef06540',
        'counts': dict(sorted(counts.items())),
        'all_three_terms_nonzero_examples': examples,
        'complete_factorial_receipts': factorial,
        'necessary_source_reaction_receipts': reaction,
        'original_talisman_calibration': source,
        'scope': 'Finite-model calibration; universal statements use the manuscript proofs. '
                 'No physical entropy/area or pi-normality conclusion.'
    }
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
