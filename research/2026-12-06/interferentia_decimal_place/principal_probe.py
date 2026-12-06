"""Exact finite checks of decimal principal fractions and compatible real lifts."""
import json
from fractions import Fraction as F
from math import ceil, floor, gcd


def residue(x, modulus):
    x = F(x)
    if modulus == 1:
        return 0
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def circle(x):
    return x - floor(x)


def split(x):
    """Extract the negative decimal positions by CRT's five-primary formula."""
    d = x.denominator
    pk = 1
    while d % 5 == 0:
        d //= 5
        pk *= 5
    assert d % 2
    theta = F(residue(F(x.numerator, d), pk), pk)
    remaining = x - theta
    assert remaining.denominator == d
    return theta, remaining, d


def indices(theta, d, register, winding, modulus):
    left = ceil(-d * theta)
    first = left + (d * (register - winding) - left) % modulus
    return range(first, left + d, modulus)


def nearest(theta, d, register, winding, modulus, target):
    """Walk out from the requested real phase in the measured congruence class."""
    allowed = indices(theta, d, register, winding, modulus)
    first, stop = allowed.start, allowed.stop
    mid = floor((d * (target - theta) - first) / modulus)
    low = min(mid, (stop - first - 1) // modulus)
    high = max(0, mid + 1)
    while low >= 0 or first + high * modulus < stop:
        lower = first + low * modulus
        upper = first + high * modulus
        if low >= 0 and (upper >= stop or
                         abs(theta + F(lower, d) - target) <=
                         abs(theta + F(upper, d) - target)):
            candidate = lower
            low -= 1
        else:
            candidate = upper
            high += 1
        if gcd(candidate, d) == 1:
            return theta + F(candidate, d)
    raise ValueError("no compatible cofactor numerator")


def prime_count(d):
    primes = 0
    for p in range(2, d + 1):
        if d % p == 0:
            primes += 1
            while d % p == 0:
                d //= p
    return primes


def finite_fibers():
    count = windows = 0
    for d in (1, 3, 7, 9, 21, 77, 119):
        theta = F(2, 5)
        units = [t for t in range(d) if gcd(t, d) == 1]
        for modulus in (1, 2, 5, 8, 10, 25):
            for register in range(modulus):
                winding = 17
                expected = set()
                # Build from all primitive cofactor phases and their actual real carry.
                for t in units:
                    unwrapped = theta + F(t, d)
                    fraction = circle(unwrapped)
                    shift = (register - residue(F(t, d), modulus)) % modulus
                    candidate = unwrapped + shift
                    assert residue(candidate - theta, modulus) == register
                    assert candidate.denominator == 5 * d
                    if residue(winding + fraction - theta, modulus) == register:
                        expected.add(fraction)
                actual = {theta + F(j, d)
                          for j in indices(theta, d, register, winding, modulus)
                          if gcd(j, d) == 1}
                assert actual == expected
                for left, right in ((F(0), F(1)), (F(0), F(2, 7)),
                                    (F(2, 7), F(5, 7)), (F(5, 7), F(1))):
                    observed = sum(left <= x < right for x in actual)
                    main = (right - left) * len(units) / modulus
                    assert abs(observed - main) <= 2**prime_count(d)
                    windows += 1
                if actual:
                    for target in (F(0), F(1, 3), F(999, 1000)):
                        hit = nearest(theta, d, register, winding, modulus, target)
                        assert abs(hit-target) == min(abs(x-target) for x in actual)
                count += 1
    return count, windows


def original_source():
    state = F(0)
    alternate_previous = [F(0), F(0)]
    decoded = targeted = 0
    first = {}
    deltas = [[], []]
    force_errors = [[], []]
    max_error = F(0)
    for n in range(1, 97):
        terms = ((4, 8*n-7), (-2, 8*n-4), (-1, 8*n-3), (-1, 8*n-2))
        force = sum(F(a, b) for a, b in terms)
        state = 16 * state + force
        theta, rest, d = split(state)
        k, pk = 0, 1
        while 5 * pk <= 8 * n:
            pk *= 5
            k += 1
        assert theta.denominator == pk
        m = 8*n // pk
        large_residue = residue(pk * state, 5)
        assert large_residue == (1 if m == 4 else 4)
        # Independent direct decimal extraction, including the dyadic branch.
        word = residue(10**k * state, 10**k)
        assert theta == F(word, 10**k)
        assert circle(state) == circle(theta + circle(rest))

        winding = floor(state)
        for modulus in (2**d.bit_length(), 10**len(str(d))):
            register = residue(rest, modulus)
            xs = indices(theta, d, register, winding, modulus)
            assert xs.start < xs.stop <= xs.start + modulus
            assert state == winding + theta + F(xs.start, d)
            decoded += 1

        if n == 1:
            first = {"state": str(state), "decimal_principal": str(theta),
                     "complementary_phase": str(circle(rest)),
                     "real_fraction": str(circle(state))}
            assert first == {"state": "47/15", "decimal_principal": "4/5",
                             "complementary_phase": "1/3", "real_fraction": "2/15"}
        modulus = 10**n
        register = residue(rest, modulus)
        for i, target in enumerate((F(0), circle(F(5*n, 37)))):
            phase = nearest(theta, d, register, winding, modulus, target)
            alternate = winding + phase
            assert split(alternate)[0] == theta and alternate.denominator == state.denominator
            assert floor(alternate) == winding and residue(alternate-state, modulus) == 0
            changed_force = alternate - 16 * alternate_previous[i]
            assert residue(changed_force-force, 10**(n-1)) == 0
            deltas[i].append(alternate - state)
            force_errors[i].append(changed_force - force)
            alternate_previous[i] = alternate
            if n >= 12:
                max_error = max(max_error, abs(phase-target))
                assert abs(phase-target) < F(1, 2**n)
                targeted += 1
    # Finite future identity with its terminal term, before taking any limit.
    future_checks = 0
    for offset in (0, 2, 11, 35, 70):
        for i in (0, 1):
            for depth in (1, 3, 9, 16):
                rhs = deltas[i][offset + depth] / 16**depth
                rhs -= sum(force_errors[i][offset + j] / 16**j
                           for j in range(1, depth + 1))
                assert rhs == deltas[i][offset]
                future_checks += 1
    return first, decoded, targeted, max_error, future_checks


if __name__ == "__main__":
    fibers, windows = finite_fibers()
    first, decoded, targeted, max_error, future = original_source()
    print(json.dumps({"first_state": first, "fixed_winding_fibers": fibers,
                      "mobius_interval_checks": windows, "literal_clocks": 96,
                      "exact_winding_decodes": decoded,
                      "targeted_late_real_phases": targeted, "future_forcing_checks": future,
                      "target_error_bound_checked": "2^(-n) at every n=12..96",
                      "worst_observed_target_error": str(max_error)}, indent=2))
