"""Exact held-out checks for the Crucible dossier."""
from fractions import Fraction
from math import gcd, isqrt, lcm
from random import Random

B_RADIX = 16
C = Fraction(85, 512)
H = 2**64 * 3**12 * 5**5 * 7**3


def forcing(n):
    return 15 * (
        Fraction(4, 8 * n - 7)
        - Fraction(2, 8 * n - 4)
        - Fraction(1, 8 * n - 3)
        - Fraction(1, 8 * n - 2)
    )


def primes_through(limit):
    primes = []
    for n in range(2, limit + 1):
        if all(n % p for p in primes if p <= isqrt(n)):
            primes.append(n)
    return primes


def prime_powers(d, primes):
    for p in primes:
        if d % p:
            continue
        power = p
        while d % (power * p) == 0:
            power *= p
        yield p, power


def numerators(values, denominator, seed=Fraction(0)):
    result = [int(denominator * seed)]
    assert denominator * seed == result[0]
    for value in values:
        integer = int(denominator * value)
        assert denominator * value == integer
        result.append(B_RADIX * result[-1] + integer)
    return result


def seed_near(phase, start, endpoint, q, q_power):
    target = q_power * (phase / B_RADIX**start - endpoint) / H
    m = round(target)
    if m % q == 0:
        m = min((m - 1, m + 1), key=lambda candidate: abs(target - candidate))
    assert abs(target - m) <= 1
    seed = Fraction(H * m, q_power)
    assert seed.denominator == q_power
    return seed


def block_statistics(states, d_common, s, length, packet):
    lambda_ = 255 * d_common
    purity = C**2
    log_lower = Fraction(0)
    log_upper = Fraction(0)
    good_factor_checks = 0
    for d in range(1, length):
        u = []
        w = 0
        for i in range(length - d):
            a = (states[s + i + d] - states[s + i]) % d_common
            j = B_RADIX * a // d_common
            k = 2 * j + 1 - B_RADIX
            u_i = lambda_ + 6 * (B_RADIX * k * a - j * (j + 1) * d_common)
            x = Fraction(a, d_common)
            bx = (B_RADIX * x) % 1
            k_direct = x * x - x + Fraction(1, 6)
            k_direct -= (bx * bx - bx + Fraction(1, 6)) / B_RADIX**2
            assert C * u_i == lambda_ * k_direct
            assert abs(u_i) <= lambda_
            u.append(u_i)
            w += k * B_RADIX**i
        assert 0 < abs(w) < B_RADIX ** (length - d)
        sum_u = sum(u)
        c = C * Fraction(sum_u, length * lambda_)
        purity += 2 * c**2
        normalized = Fraction(sum_u, lambda_)
        log_lower += normalized**2 / (4 * length)
        log_upper += normalized**2 / (2 * length)
        base_factor = 2 * length * lambda_**2
        for p in packet:
            if (B_RADIX**d - 1) * w % p == 0:
                continue
            assert base_factor % p**2 == 0 and base_factor % p**3 != 0
            assert sum_u % p
            for entry in u:
                assert (base_factor + sum_u * entry) % p
                good_factor_checks += 1
    return purity, log_lower, log_upper, good_factor_checks


def endpoint_coverage(shell):
    for start in (shell, shell + 3):
        n_odd = [n for n in range(start, start + shell) if n % 2]
        covered = [n - r for n in n_odd for r in (2, 1)]
        ordinary = list(range(start - 2, start + shell - 2))
        assert covered == list(range(covered[0], covered[-1] + 1))
        difference = set(ordinary).symmetric_difference(covered)
        assert len(difference) <= 2
        if start == shell + 3:
            expected = ordinary[1:] if shell % 2 else ordinary
            assert covered == expected


def run(shell, rng):
    original = [forcing(n) for n in range(1, 2 * shell)]
    denominator = lcm(*(value.denominator for value in original))
    primes = primes_through(32 * shell + 32)
    q = next(p for p in primes if p > 16 * shell)
    q_power = q
    while q_power < H * shell**3 * B_RADIX ** (2 * shell):
        q_power *= q
    augmented = denominator * q_power
    primary = list(prime_powers(denominator, primes))
    assert primary and gcd(denominator * H, q) == 1
    assert lcm(*(power for _, power in primary)) == denominator
    source = numerators(original, denominator)
    packet = [p for p in primes if 4 * shell < p <= 8 * shell - 7 and p % 4 == 1]
    endpoint_terms = 2 * shell + 20
    endpoint = sum(forcing(n) / B_RADIX**n for n in range(1, endpoint_terms + 1))
    # 0 < g(n) <= 60, so the omitted endpoint tail is at most 4 * 16**(-N).
    assert Fraction(4, B_RADIX ** (endpoint_terms - 2 * shell)) <= Fraction(1, shell**3)

    left_length = shell // 2
    blocks = ((shell, left_length), (shell + left_length, shell - left_length))
    first_seed = seed_near(Fraction(0), shell, endpoint, q, q_power)
    high = numerators(original, augmented, first_seed)
    assert all(abs(high[n]) * shell**2 < 2 * augmented for n in range(shell, 2 * shell))
    high_stats = [block_statistics(high, augmented, *block, packet) for block in blocks]
    assert all(row[1] > Fraction(length**2, 100) for (_, length), row in zip(blocks, high_stats))

    sampler_modulus = B_RADIX ** (shell + 3)
    for attempt in range(1, 129):
        phase = Fraction(rng.randrange(sampler_modulus), sampler_modulus)
        second_seed = seed_near(phase, shell, endpoint, q, q_power)
        low = numerators(original, augmented, second_seed)
        low_stats = [block_statistics(low, augmented, *block, []) for block in blocks]
        if sum(row[0] for row in low_stats) <= 5 * C**2:
            break
    else:
        raise AssertionError("No low-purity control in finite probe bank")

    primary_checks = 0
    for n in range(shell, 2 * shell):
        for states, seed in ((high, first_seed), (low, second_seed)):
            delta_scaled = states[n] - q_power * source[n]
            assert delta_scaled == augmented * B_RADIX**n * seed
            assert (delta_scaled // denominator) % H == 0
            for _, power in primary:
                old_prime = source[n] * pow(denominator // power, -1, power) % power
                new_prime = states[n] * pow(augmented // power, -1, power) % power
                assert old_prime == new_prime
                primary_checks += 1

    # Change a single frozen primary numerator in the first clock. The raw point
    # translates by exactly its CRT component while the other components agree.
    changed_checks = 0
    for p in packet:
        altered = source[shell] + denominator // p
        assert (altered - source[shell]) % denominator == denominator // p
        for _, power in primary:
            old = source[shell] * pow(denominator // power, -1, power) % power
            new = altered * pow(denominator // power, -1, power) % power
            assert (new - old) % power == (1 if power == p else 0)
            changed_checks += 1

    authentic_stats = [block_statistics(source, denominator, *block, packet) for block in blocks]
    endpoint_coverage(shell)
    print(
        f"B={shell} q={q} q_denominator_bits={q_power.bit_length()} "
        f"old_primary={primary_checks} altered_primary={changed_checks} "
        f"authentic_factor_checks={sum(row[3] for row in authentic_stats)} "
        f"near_lock_factor_checks={sum(row[3] for row in high_stats)} "
        f"low_control_attempt={attempt} endpoint_coverage=passed"
    )


def completed_period_control():
    phase = Fraction(1, 17)
    orbit = [B_RADIX**i * phase % 1 for i in range(5)]
    assert orbit == [Fraction(1, 17), Fraction(16, 17)] * 2 + [Fraction(1, 17)]
    assert sum(orbit[:4]) / 4 == Fraction(1, 2)
    assert sum(orbit[:3]) / 3 == Fraction(6, 17)
    print("period=2 complete_vs_incomplete=passed")


if __name__ == "__main__":
    engine = Random(20261209)
    for size in (17, 37, 64, 99):
        run(size, engine)
    completed_period_control()
