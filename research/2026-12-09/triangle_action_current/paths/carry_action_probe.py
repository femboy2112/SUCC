#!/usr/bin/env python3
"""Exact finite carry-action checks; finite evidence, not pi normality.

Phase turns are Fractions. A key (charge, turn) is a formal character;
equal coefficient dictionaries certify equal evaluated sums. For mutation
claims, prime-cyclotomic reduction is additionally used, so nonzero formal
polynomials are not mistaken for nonzero complex evaluations.
"""

from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import factorial, cos, pi
from pathlib import Path
import json


def source(n):
    return 15 * (F(4, 8*n-7) - F(2, 8*n-4)
                 - F(1, 8*n-3) - F(1, 8*n-2))


def source_independent(n):
    # Different algebraic grouping: all reduced denominators are odd.
    return (F(60, 8*n-7) - F(15, 8*n-3)
            - F(15*(3*n-1), (2*n-1)*(4*n-1)))


def trajectory(base, increments, anchor=F(0)):
    out = [F(anchor)]
    for g in increments:
        out.append(base*out[-1] + g)
    return out


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for a in range(total+1):
        for tail in compositions(total-a, length-1):
            yield (a,) + tail


def occupation_records(base, states, total, harmonic=1):
    records = []
    for a in compositions(total, len(states)):
        weight = factorial(total)
        for ai in a:
            weight //= factorial(ai)
        charge = sum(ai*base**n for n, ai in enumerate(a))
        phase = harmonic*sum((ai*x for ai, x in zip(a, states)), F(0))
        records.append((a, weight, charge, phase))
    return records


def direct_spectrum(base, states, p, q, harmonic=1, neutral=False):
    left = occupation_records(base, states, p, harmonic)
    right = occupation_records(base, states, q, harmonic)
    grouped = defaultdict(list)
    if neutral:
        for rec in right:
            grouped[rec[2]].append(rec)
    out = defaultdict(F)
    for _, wa, ca, pa in left:
        candidates = grouped[ca] if neutral else right
        for _, wb, cb, pb in candidates:
            out[(ca-cb, (pa-pb) % 1)] += wa*wb
    return dict(out)


def transfer_spectrum(base, increments, p, q, anchor=F(0), harmonic=1,
                      neutral=False, mutation=None):
    states = trajectory(base, increments, anchor)
    # (positive budget, negative budget, carry, emitted flux, phase turn)
    dp = {(0, 0, 0, 0, F(0)): F(1)}
    # Signed ceil: put the positive division inside the negation.
    lower = -((q + base-2)//(base-1))
    upper = (p + base-2)//(base-1)
    for n, x in enumerate(states):
        nxt = defaultdict(F)
        gnext = increments[n] if n < len(increments) else F(0)
        for (ap, aq, old, flux, phase), coefficient in dp.items():
            for a in range(p-ap+1):
                for z in range(q-aq+1):
                    carry, digit = divmod(old+a-z, base)
                    assert lower <= carry <= upper
                    if neutral and digit:
                        continue
                    source_sign = 1 if mutation == 'reverse_source' else -1
                    turn = phase + harmonic*(digit*x + source_sign*carry*gnext)
                    key = (ap+a, aq+z, carry,
                           flux + digit*base**n, turn % 1)
                    nxt[key] += coefficient/F(factorial(a)*factorial(z))
        dp = nxt
    out = defaultdict(F)
    for (ap, aq, carry, flux, phase), coefficient in dp.items():
        if ap != p or aq != q or (neutral and carry != 0):
            continue
        if mutation != 'omit_terminal':
            phase += harmonic*base*carry*states[-1]
        charge = flux + carry*base**len(states)
        out[(charge, phase % 1)] += factorial(p)*factorial(q)*coefficient
    assert all(x.denominator == 1 for x in out.values())
    return dict(out)


def selected(spectrum, seed, harmonic=1):
    out = defaultdict(F)
    for (charge, phase), weight in spectrum.items():
        out[(phase + harmonic*charge*seed) % 1] += weight
    return dict(out)


def prime_reduce(phase_polynomial, prime):
    # Phi_p(z)=1+z+...+z^(p-1), for prime p in the test fixtures.
    a = [F(0)]*prime
    for turn, value in phase_polynomial.items():
        assert (turn*prime).denominator == 1
        a[int(turn*prime) % prime] += value
    return tuple(x-a[-1] for x in a[:-1])


def difference(a, b):
    out = defaultdict(F, a)
    for key, value in b.items():
        out[key] -= value
    return {k: v for k, v in out.items() if v}


def neutral_budget_checks(base, increments, k, harmonic=1):
    states = trajectory(base, increments)
    records = occupation_records(base, states, k, harmonic)
    grouped = defaultdict(list)
    for rec in records:
        grouped[rec[2]].append(rec)
    checks = 0
    nontrivial = 0
    maximum_l1 = 0
    for rs in grouped.values():
        for a, _, _, phase_a in rs:
            for z, _, _, phase_z in rs:
                c = [aa-zz for aa, zz in zip(a, z)]
                old, carries = 0, []
                for cn in c:
                    carry, digit = divmod(old+cn, base)
                    assert digit == 0
                    carries.append(carry)
                    old = carry
                assert carries[-1] == 0
                assert sum(carries) == 0
                mass = sum(abs(u) for u in carries)
                c_mass = sum(abs(x) for x in c)
                assert (base-1)*mass <= c_mass <= 2*k
                sharp_mass = max(0, (k-2)//(base-1))
                assert mass//2 <= sharp_mass
                if mass:
                    assert c_mass-(base-1)*mass >= 4
                action = -harmonic*sum((u*g for u, g in zip(carries, increments)), F(0))
                assert action == phase_a-phase_z
                osc = max(increments)-min(increments) if increments else F(0)
                assert abs(action) <= F(abs(harmonic)*k, base-1)*osc
                assert abs(action) <= abs(harmonic)*sharp_mass*osc
                checks += 1
                nontrivial += any(c)
                maximum_l1 = max(maximum_l1, mass)
    return checks, nontrivial, maximum_l1


def sharp_attaining_checks():
    """Construct exact extremizers; no broad higher-order enumeration."""
    checks, mutations, fixtures = 0, 0, []
    for base, m in product((2, 3, 5, 16), (1, 2, 3)):
        carries = [1]*m + [-1]*m + [0]
        previous = [0] + carries[:-1]
        c = [base*u-v for u, v in zip(carries, previous)]
        pos = [max(cn, 0) for cn in c]
        neg = [max(-cn, 0) for cn in c]
        k_min = (base-1)*m+2
        assert sum(pos) == sum(neg) == k_min
        assert sum(cn*base**n for n, cn in enumerate(c)) == 0
        assert sum(abs(cn) for cn in c)-(base-1)*sum(abs(u) for u in carries) == 4
        increments = [F(7, 11)]*m + [F(2, 11)]*m
        states = trajectory(base, increments)
        action = sum((cn*x for cn, x in zip(c, states)), F(0))
        osc = F(5, 11)
        assert abs(action) == m*osc
        # A hypothetical one-unit improvement is refuted by this exact source.
        assert abs(action) > (m-1)*osc
        mutations += 1
        for padding in sorted({0, min(1, base-2), base-2}):
            a, z = list(pos), list(neg)
            a[0] += padding
            z[0] += padding
            k = k_min+padding
            assert sum(a) == sum(z) == k
            assert [aa-zz for aa, zz in zip(a, z)] == c
            assert max(0, (k-2)//(base-1)) == m
            assert abs(action) == max(0, (k-2)//(base-1))*osc
            checks += 1
        fixtures.append({'base': base, 'positive_carry_mass': m,
                         'minimum_balanced_order_k': k_min,
                         'exact_action_absolute': str(abs(action)),
                         'reverse_triangle_slack': 4})
    return checks, mutations, fixtures


def run():
    counts = defaultdict(int)
    cases = []
    for base, length, p, q in product((2, 3, 5, 16), (2, 3, 4), range(3), range(3)):
        increments = [F((n+2)**2, 7) for n in range(length-1)]
        anchor = F(2, 7)
        states = trajectory(base, increments, anchor)
        direct = direct_spectrum(base, states, p, q)
        compiled = transfer_spectrum(base, increments, p, q, anchor)
        assert direct == compiled
        counts['exact_all_flux_dictionary_equalities'] += 1
        for seed in (F(0), F(1, 7), F(-2, 7)):
            assert selected(direct, seed) == selected(compiled, seed)
            counts['selected_seed_equalities'] += 1
        neutral = transfer_spectrum(base, increments, p, q, anchor, neutral=True)
        assert neutral == direct_spectrum(base, states, p, q, neutral=True)
        assert neutral == {key: value for key, value in compiled.items() if key[0] == 0}
        counts['neutral_boundary_equalities'] += 1
    # Actual zero seed, exact original lanes and shifted source holdouts.
    genuine = trajectory(16, [source(n) for n in range(1, 35)])
    for n in range(1, 35):
        assert source(n) == source_independent(n)
        counts['four_lane_source_equalities'] += 1
    for start in (3, 11, 29):
        increments = [source(start+j) for j in range(1, 4)]
        states = genuine[start:start+4]
        assert states == trajectory(16, increments, genuine[start])
        for p, q in ((1, 1), (2, 1), (2, 2), (3, 2)):
            for h in (-3, 1, 2):
                compiled = transfer_spectrum(16, increments, p, q, genuine[start], h)
                assert compiled == direct_spectrum(16, states, p, q, h)
                counts['actual_bbp_all_flux_equalities'] += 1
    # Old first balanced source resonance is a calibration, never a novelty claim.
    for base in (2, 3, 5, 16):
        k, increments = base+1, [F(2, 7), F(5, 7), F(1, 7)]
        states = trajectory(base, increments)
        neutral = transfer_spectrum(base, increments, k, k, neutral=True)
        direct = direct_spectrum(base, states, k, k, neutral=True)
        assert neutral == direct
        old = defaultdict(F)
        old[(0, F(0))] = sum(w*w for _, w, _, _ in occupation_records(base, states, k))
        for i in range(len(increments)):
            for j in range(i+1, len(increments)):
                weight = k if j == i+1 else k*k
                turn = (increments[j]-increments[i]) % 1
                old[(0, turn)] += weight
                old[(0, (-turn) % 1)] += weight
        assert neutral == dict(old)
        checks, nontrivial, max_l1 = neutral_budget_checks(base, increments, k)
        counts['neutral_path_budget_checks'] += checks
        counts['nontrivial_neutral_path_budget_checks'] += nontrivial
        counts['inherited_first_resonance_recoveries'] += 1
        cases.append({'base': base, 'order_k': k, 'maximum_carry_l1': max_l1})
    # Beyond the first resonance: growing carry states, not a hard-coded k=17.
    for base, k in ((2, 8), (3, 10), (5, 13), (16, 32)):
        increments = [F(1, 11), F(4, 11), F(7, 11)]
        states = trajectory(base, increments)
        neutral = transfer_spectrum(base, increments, k, k, neutral=True)
        assert neutral == direct_spectrum(base, states, k, k, neutral=True)
        checks, nontrivial, max_l1 = neutral_budget_checks(base, increments, k)
        counts['neutral_path_budget_checks'] += checks
        counts['nontrivial_neutral_path_budget_checks'] += nontrivial
        counts['beyond_first_resonance_equalities'] += 1
        cases.append({'base': base, 'order_k': k, 'maximum_carry_l1': max_l1})
    # Dropping nonzero flux is falsified at the literal chosen zero seed.
    full = transfer_spectrum(16, [F(0)]*3, 1, 1)
    neutral = transfer_spectrum(16, [F(0)]*3, 1, 1, neutral=True)
    assert selected(full, F(0)) == {F(0): F(16)}
    assert selected(neutral, F(0)) == {F(0): F(4)}
    counts['boundary_projection_mutation_detected'] = 1
    # Deleting the final carry boundary or reversing its source sign must fail
    # as evaluated algebraic numbers, not just as formal phase polynomials.
    increments = [F(1, 7), F(3, 7), F(2, 7)]
    correct = transfer_spectrum(3, increments, 2, 1)
    for mutation in ('omit_terminal', 'reverse_source'):
        mutant = transfer_spectrum(3, increments, 2, 1, mutation=mutation)
        defect = difference(selected(correct, F(0)), selected(mutant, F(0)))
        reduced = prime_reduce(defect, 7)
        assert any(reduced)
        counts[mutation+'_mutation_detected_cyclotomically'] = 1
    # Source-dependent and constant-source controls for the all-order bound.
    diagnostics = []
    for base, k in ((2, 5), (3, 7), (16, 17), (16, 32)):
        for scale in (1, 13):
            increments = [F(1, 101*scale), F(4, 101*scale), F(2, 101*scale)]
            neutral = transfer_spectrum(base, increments, k, k, neutral=True)
            mass = sum(neutral.values(), F(0))
            deficit = sum(float(weight)*(1-cos(2*pi*float(turn)))
                          for (_, turn), weight in neutral.items())/float(mass)
            osc = max(increments)-min(increments)
            bound = 2*pi*pi*k*k*float(osc)**2/(base-1)**2
            sharp_mass = max(0, (k-2)//(base-1))
            sharp_bound = 2*pi*pi*sharp_mass**2*float(osc)**2
            assert sharp_bound <= bound+1e-12
            assert -1e-12 <= deficit <= sharp_bound+1e-12
            diagnostics.append({'base': base, 'k': k, 'scale': scale,
                                'relative_defect_float': deficit,
                                'proved_upper_bound_evaluated_float': min(1.0, bound),
                                'sharp_carry_upper_bound_evaluated_float': min(1.0, sharp_bound)})
        constant = transfer_spectrum(base, [F(2, 11)]*3, k, k, neutral=True)
        assert set(constant) == {(0, F(0))}
        counts['constant_source_exact_nulls'] += 1
    for base, k in ((2, 5), (3, 7), (16, 32)):
        for start in (3, 11, 29):
            increments = [source(start+j) for j in range(1, 4)]
            checks, nontrivial, _ = neutral_budget_checks(base, increments, k, 2)
            counts['actual_source_carry_budget_checks'] += checks
            counts['actual_source_nontrivial_budget_checks'] += nontrivial
    sharp_checks, sharp_mutations, sharp_fixtures = sharp_attaining_checks()
    counts['sharp_integer_budget_attaining_controls'] = sharp_checks
    counts['overstrengthened_budget_mutations_refuted_exactly'] = sharp_mutations
    script = Path(__file__)
    receipt = {
        'status': 'PASS', 'source_sha256': sha256(script.read_bytes()).hexdigest(),
        'method': 'exact Fraction phase dictionaries; independent occupation enumeration; prime cyclotomic mutation controls',
        'counts': dict(counts), 'carry_budget_cases': cases,
        'sharp_integer_budget_attaining_fixtures': sharp_fixtures,
        'floating_diagnostics_not_certificates': diagnostics,
        'boundary_control': {'selected_zero_seed_second_moment': 16,
                             'neutral_seed_ensemble_second_moment': 4},
        'limits': ['finite validation only', 'no selected asymptotic cancellation',
                   'no physical quantization', 'full repo gates handled separately'],
    }
    (script.parent/'carry_action_receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    run()
