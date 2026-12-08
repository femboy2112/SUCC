"""Integer controls for resonance screening and time transport of fixed deep BBP carriers."""
from collections import Counter
from itertools import product
from json import dumps
from math import gcd, isqrt

from causal_prime_memory_probe import LAG, LOCAL, RADIX, STRIDE, power_depth, states


def unit_order(base, modulus):
    residue, order = base % modulus, 1
    while residue != 1:
        residue = residue * base % modulus
        order += 1
    return order


def flagged_frequencies(r, Q, J):
    shift = pow(RADIX, r, Q)
    return {(h, k) for h in range(-J, J + 1) for k in range(-J, J + 1)
            if (h or k) and (h + k * shift) % Q == 0}


def cyclic_calibration(p):
    # Full principal-unit orbit at conductor p^3 with fixed low residue mod p.
    modulus, Q, J = p**3, p**2, 2
    orbit, x = [], 1
    for _ in range(Q):
        orbit.append(x)
        x = x * (1 + p) % modulus
    assert x == 1 and len(set(orbit)) == Q
    period = unit_order(RADIX, Q)
    assert period % p == 0
    lags = sorted({0, 1, 2, period - 1, period, period + 1})
    counts = {}
    for r in lags:
        shift = pow(RADIX, r, modulus)
        observed = set()
        for h in range(-J, J + 1):
            for k in range(-J, J + 1):
                if not (h or k):
                    continue
                phases = Counter((h*x + k*(x*shift % modulus)) % modulus for x in orbit)
                ordered = sorted(phases)
                if len(ordered) == 1:
                    observed.add((h, k))
                else:
                    # Uniform full translates of a nontrivial cyclic group have zero mean.
                    assert len(set(phases.values())) == 1
                    assert ordered == list(range(ordered[0], modulus, modulus // len(phases)))
        assert observed == flagged_frequencies(r, Q, J)
        counts[r] = len(observed)
    assert (-1, 1) in flagged_frequencies(period, Q, J)
    assert (-1, 1) not in flagged_frequencies(period + 1, Q, J)
    return dict(prime=p, modulus=modulus, grid_period=Q, lag_period=period,
                nonzero_constant_characters_by_lag=counts)


def triple_calibration(p, Q, J=2, R=17):
    """Detect a joint resonance by comparing its value on neighboring coset points."""
    modulus = Q * p
    powers = [pow(RADIX, r, modulus) for r in range(R + 1)]
    flags = set()
    coupled = set()
    maximum = 0
    for h0, h1, h2 in product(range(-J, J + 1), repeat=3):
        if h0 == h1 == h2 == 0:
            continue
        for r in range(1, R + 1):
            solutions = 0
            for s in range(1, R + 1):
                fixed = h0 + h1 * powers[r] + h2 * powers[s]
                # Two actual adjacent points generate the full additive coset.
                def phase(x):
                    return (h0*x + h1*(x*powers[r] % modulus)
                            + h2*(x*powers[s] % modulus)) % modulus
                same = phase(1) == phase(1 + p)
                assert same == (fixed % Q == 0)
                if same:
                    solutions += 1
                    if r < s:
                        flags.add((r, s))
                        if h0 and h1 and h2:
                            coupled.add((r, s))
            if h2:
                maximum = max(maximum, solutions)
                assert unit_order(RADIX, Q // gcd(h2, Q)) > R
                assert solutions <= 1
    return dict(prime=p, resonance_modulus=Q, height=J, lags=R,
                ordered_lag_pairs=R * (R - 1) // 2,
                excluded_pairs=len(flags), three_nonzero_mode_pairs=len(coupled),
                maximum_solutions_at_fixed_other_lag=maximum)


def actual_shell(B):
    high = 2 * B + LAG - 1
    limit = isqrt(B)
    result = []
    for p, ell in LOCAL:
        k = power_depth(8 * B, p)
        Q = p**(k - ell)
        threshold = p * Q
        modulus, deep, _ = states(p, threshold, high)
        cut_count = [0] * (high + 1)
        for n in range(1, high + 1):
            injection = (8*n)//threshold != (8*(n-1))//threshold
            depth_change = power_depth(8*n, p) != power_depth(8*(n-1), p)
            cut_count[n] = cut_count[n - 1] + (injection or depth_change)
        returns = [(deep[n + LAG] - deep[n]) % modulus for n in range(2 * B)]
        J = 1
        while (J + 1)**6 <= B:
            J += 1
        flagged, max_pair_multiplicity = [], Counter()
        for r in range(1, limit + 1):
            modes = flagged_frequencies(r, Q, J)
            if modes:
                flagged.append(r)
                max_pair_multiplicity.update(modes)
        period_floor = min(
            unit_order(RADIX, Q // gcd(Q, abs(k_mode)))
            for k_mode in range(1, J + 1))
        if period_floor > limit:
            assert max(max_pair_multiplicity.values(), default=0) <= 1
        selected = next((r for r in range(limit//2 + 1, limit+1) if r not in flagged), None)
        checked = broken = skipped = 0
        if selected is not None:
            rot = pow(RADIX, selected, modulus)
            for n in range(B + (-B) % STRIDE, 2 * B, STRIDE):
                j = n - STRIDE * selected
                if j < B:
                    continue
                if cut_count[j] == cut_count[n + LAG]:
                    assert returns[n] == returns[j] * rot % modulus
                    checked += 1
                else:
                    skipped += 1
                    broken += returns[n] != returns[j] * rot % modulus
        result.append(dict(prime=p, resonance_modulus=Q, test_height=J, lag_count=limit,
                           rejected_lags=len(flagged), minimum_unit_period=period_floor,
                           maximum_lags_per_mode=max(max_pair_multiplicity.values(), default=0),
                           example_allowed_lag=selected, valid_actual_lag_windows=checked,
                           cut_windows=skipped, wrong_free_predictions_on_cut_windows=broken))
    return dict(shell=B, carriers=result)


if __name__ == "__main__":
    print(dumps(dict(principal_unit_controls=[cyclic_calibration(p) for p, _ in LOCAL],
                     triple_controls=[triple_calibration(p, Q) for p, Q in ((5,625),(37,1369),(73,5329))],
                     fixed_finite_depths=dict(LOCAL),
                     literal_windows=[actual_shell(B) for B in (4093, 16381)]), indent=2))
