"""Exact finite causal-window checks on fixed BBP deep returns and a moving primary."""
from argparse import ArgumentParser
from bisect import bisect_right
from fractions import Fraction
from json import dumps
from math import gcd, isqrt

TAPS = ((1, 4), (4, -2), (5, -1), (6, -1))
LOCAL = ((5, 2), (37, 1), (73, 1))
LAG, STRIDE, RADIX = 16, 4, 16**4


def power_depth(x, p):
    k, modulus = 0, 1
    while modulus * p <= x:
        k, modulus = k + 1, modulus * p
    return k


def select_prime(B):
    for p in range(5 * B, 6 * B + 1):
        if p % 16 != 9 or gcd(p - 1, 3 * 5 * 37 * 73) != 1:
            continue
        if any(p % divisor == 0 for divisor in range(3, isqrt(p) + 1, 2)):
            continue
        z, order = 16 % p, 1
        while z != 1:
            z, order = 16 * z % p, order + 1
        if order**3 > p:
            return p, order
    raise ValueError(f"No admissible prime in shell {B}")


def states(p, threshold, high):
    """Apply rho_p to four-tap forcing, then run the exact recurrence."""
    modulus = p**power_depth(8 * high, p)
    deep, full = [0], [0]
    for n in range(1, high + 1):
        retained = total = 0
        for lane, weight in TAPS:
            address = 8 * (n - 1) + lane
            unit, part = address, 1
            while unit % p == 0:
                unit //= p
                part *= p
            if part == 1:
                continue
            component = weight * pow(unit, -1, part) * (modulus // part)
            total += component
            if address % threshold == 0:
                retained += component
        deep.append((16 * deep[-1] + retained) % modulus)
        full.append((16 * full[-1] + total) % modulus)
    return modulus, deep, full


def independent_return(n, p, threshold, modulus):
    """Filter by multiples of T directly, sum rational source contributions, then project."""
    weights = dict(TAPS)
    total = Fraction(0)
    for address in range(threshold, 8 * (n + LAG) + 1, threshold):
        clock, residue = divmod(address - 1, 8)
        clock += 1
        weight = weights.get(residue + 1, 0)
        if not weight:
            continue
        # Integer multipliers may be reduced modulo modulus: p-primary phases
        # here have order dividing modulus. Keep the original rational denominator.
        factor = pow(16, n + LAG - clock, modulus)
        if clock <= n:
            factor -= pow(16, n - clock, modulus)
        total += Fraction(weight * factor, address)
    unit, part = total.denominator, 1
    while unit % p == 0:
        unit //= p
        part *= p
    return total.numerator * pow(unit, -1, part) * (modulus // part) % modulus


def fixed_checks(B, past=2, future=2):
    high = 2 * B + LAG - 1
    data, marks = {}, set()
    for p, ell in LOCAL:
        threshold = p**(power_depth(8 * B, p) - ell + 1)
        modulus, deep, full = states(p, threshold, high)
        returns = [(deep[n + LAG] - deep[n]) % modulus for n in range(2 * B)]
        lows = []
        for n in range(2 * B):
            k = power_depth(8 * (n + LAG), p)
            scale = modulus // p**k
            numerator = (full[n + LAG] - full[n]) % modulus
            assert numerator % scale == returns[n] % scale == 0
            if n >= B:
                assert numerator // scale % p**ell == returns[n] // scale % p**ell
            lows.append(numerator // scale % p**ell)
        for n in range(B + 1, high + 1):
            if (8 * n) // threshold != (8 * (n - 1)) // threshold or (
                    power_depth(8 * n, p) != power_depth(8 * (n - 1), p)):
                marks.add(n)
        for n in (B, B + 7, (3 * B) // 2, 2 * B - 1):
            assert returns[n] == independent_return(n, p, threshold, modulus)
        data[p] = (ell, modulus, deep, returns, lows)

    cuts, checked, excluded = sorted(marks), 0, 0
    wrong_suffix, failed_across_cut = {p: 0 for p, _ in LOCAL}, {p: 0 for p, _ in LOCAL}
    for n in range((-B) % STRIDE + B, 2 * B, STRIDE):
        j, last = n - STRIDE * past, n + STRIDE * (future - 1) + LAG
        if j < B or last >= 2 * B:
            continue
        good = bisect_right(cuts, j) == bisect_right(cuts, last)
        checked += good
        excluded += not good
        for p, (ell, modulus, deep, ret, low) in data.items():
            whole = RADIX**(past + future) * ret[j] // modulus
            expected_past, expected_future = divmod(whole, RADIX**future)
            actual_past = 0
            for s in range(j, n, STRIDE):
                actual_past = RADIX * actual_past + RADIX * ret[s] // modulus
            actual_future = RADIX**future * ret[n] // modulus
            if not good:
                failed_across_cut[p] += (expected_past, expected_future) != (actual_past, actual_future)
                continue
            assert (actual_past, actual_future) == (expected_past, expected_future)
            future_digits = 0
            for s in range(n, n + STRIDE * future, STRIDE):
                future_digits = RADIX * future_digits + RADIX * ret[s] // modulus
            assert future_digits == actual_future
            for s in range(j, n + 1):
                assert low[s] == low[j] * pow(16, s - j, p**ell) % p**ell
                assert ret[s] == (16**LAG - 1) * deep[s] % modulus
            wrong_suffix[p] += (RADIX**future * ret[n + 1] // modulus) != expected_future
    assert checked and all(wrong_suffix.values())
    return dict(shell=B, past_stride_digits=past, future_stride_digits=future,
                good_windows=checked, cut_windows=excluded,
                independent_address_oracles=4 * len(LOCAL),
                full_low_vs_deep_checks=B * len(LOCAL),
                wrong_age_rejections=wrong_suffix, uncut_identity_failures_if_cuts_ignored=failed_across_cut)


def moving_checks(B):
    p, order = select_prime(B)
    modulus, _, full = states(p, 1, 2 * B - 1)
    first, lag = (p + 7) // 8, (p - 1) // 8
    assert modulus == p and order % 2 == 1 and lag % order == 0
    digits, fine = 0, 1
    while fine < p:
        digits, fine = digits + 1, fine * 16
    matches, wrong, prebirth = 0, 0, 0
    for n in range(B, 2 * B):
        assert full[n] == 4 * pow(16, n - first, p) % p
        j = n - lag
        if j < first:
            assert full[j] == 0 and full[n] != 0
            prebirth += 1
            continue
        matches += 1
        assert full[j] == full[n]
        wrong += 16 * full[j - 1] // p != 16 * full[n] // p
        # A historical fine bin supplies the entire old rational grid numerator.
        historical = first + (j - first) // 2
        fine_bin = fine * full[historical] // p
        recovered = (fine_bin * p + fine - 1) // fine
        assert recovered == full[historical]
        assert recovered * pow(16, n - historical, p) % p == full[n]
    assert matches == 2 * B - max(B, (p + 3) // 4)
    assert matches and prebirth and wrong
    order_start = max(B, first + order)
    assert all(full[n - order] == full[n] for n in range(order_start, 2 * B))
    return dict(shell=B, prime=p, order=order, explicit_lag=lag, first_injection=first,
                exact_echo_clocks=matches, prebirth_clocks=prebirth,
                exact_order_echo_clocks=2 * B - order_start,
                shifted_lag_single_digit_rejections=wrong, decoding_hex_digits=digits)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--shells", nargs="+", type=int, default=[1009, 4093, 8191, 16381])
    shells = parser.parse_args().shells
    print(dumps({"fixed_deep_returns": [fixed_checks(B) for B in shells],
                 "moving_primary_state": [moving_checks(B) for B in shells]}, indent=2))
