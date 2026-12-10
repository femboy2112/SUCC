"""Exact finite checks for the incomplete ternary-clock proof."""
from collections import Counter
from fractions import Fraction
from math import ceil, comb, factorial, isqrt, lcm


def source_prefix(end):
    values = [Fraction(0)]
    for n in range(1, end + 1):
        forcing = (
            Fraction(4, 8 * n - 7)
            - Fraction(2, 8 * n - 4)
            - Fraction(1, 8 * n - 3)
            - Fraction(1, 8 * n - 2)
        )
        values.append(16 * values[-1] + 15 * forcing)
    return values


def primes_through(limit):
    sieve = bytearray(b"\1") * (limit + 1)
    sieve[:2] = b"\0\0"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p :: p] = bytes((limit - p * p) // p + 1)
    return [p for p, present in enumerate(sieve) if present]


def valuation(n, p):
    assert n
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    return result


def residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def local_charge(value, p):
    modulus = p ** valuation(value.denominator, p)
    if modulus == 1:
        return 1, 0
    complementary_denominator = value.denominator // modulus
    return modulus, value.numerator * pow(complementary_denominator, -1, modulus) % modulus


def check_binomial_phase(a, c, step, start, degree):
    modulus = 3**a
    level = (a + degree) // (degree + 1)
    split_power = level - 1 - valuation(step, 3)
    if split_power < 0 or level >= a:
        return 0
    split = 3**split_power
    increment = pow(16, -step * split, modulus) - 1
    assert valuation(increment, 3) == level
    checks = 0
    for r in sorted({0, split // 2, split - 1}):
        coefficient = c * pow(16, -start - step * r, modulus) % modulus
        leading = Fraction(coefficient * increment**degree, factorial(degree) * modulus)
        leading_3 = max(0, a - degree * level + valuation(factorial(degree), 3))
        assert valuation(leading.denominator, 3) == leading_3
        assert factorial(degree) % (leading.denominator // 3**leading_3) == 0
        for y in (0, 1, degree - 1, degree, degree + 1, 33):
            polynomial = sum(comb(y, j) * increment**j for j in range(degree + 1))
            actual = c * pow(16, -start - step * (r + split * y), modulus)
            assert (actual - coefficient * polynomial) % modulus == 0
            checks += 1
    return checks


def check_complete_autocorrelations(modulus, c):
    period = modulus // 3
    resonance = period // 3
    checks = 0
    for step in (1, 4, 32):
        sequence = [c * pow(16, -step * t, modulus) % modulus for t in range(period)]
        for delay in sorted({0, 1, 2, period - 1, resonance, 2 * resonance}):
            counts = Counter(
                (sequence[(t + delay) % period] - sequence[t]) % modulus
                for t in range(period)
            )
            if delay % resonance == 0:
                constant = c * (pow(16, -step * delay, modulus) - 1) % modulus
                assert counts == {constant: period}
            else:
                assert all(
                    count == counts[(z + period) % modulus] == counts[(z + 2 * period) % modulus]
                    for z, count in counts.items()
                )
            checks += 1
    return checks


def check_large_stride_alias():
    checks = 0
    for v in range(2, 8):
        modulus = 3 ** (4 * v)
        stride_unit = 3 ** (3 * v)
        stride = stride_unit // 3
        u = (pow(16, -stride, modulus) - 1) // stride_unit
        for c in (7, 38):
            sigma = c * u % 3
            start = next(t for t in range(3 ** (v - 1)) if c * u * pow(16, -t, 3**v) % 3**v == sigma)
            initial = c * pow(16, -start, modulus) % modulus
            for x in range(isqrt(3**v)):
                actual = c * pow(16, -start - stride * x, modulus)
                assert (actual - initial - sigma * stride_unit * x) % modulus == 0
                checks += 1
    return checks


def multiplicative_order(p):
    value = 16 % p
    order = 1
    while value != 1:
        value = value * 16 % p
        order += 1
    return order


def terminal_depth_passport(terminal):
    power = 1
    exponent = 0
    while 3 * power <= 8 * terminal:
        power *= 3
        exponent += 1
    if exponent % 2 == 0 or 8 * terminal >= 2 * power:
        return exponent - 1, 2
    band = 8 * terminal // (power // 3)
    return {3: (exponent - 2, 2), 4: (exponent - 2, 1), 5: (exponent - 3, 1)}[band]


def check_shell(B):
    terminal = 2 * B + 1
    values = source_prefix(terminal)
    primes = primes_through(8 * terminal)
    terminal_charges = [local_charge(values[terminal], p) for p in primes if p != 2]
    ternary_modulus, c = local_charge(values[terminal], 3)
    assert c % 3 and ternary_modulus >= 9
    assert (valuation(ternary_modulus, 3), c % 3) == terminal_depth_passport(terminal)
    S = 16**B
    binary_residue = residue(values[terminal], S)
    complement = (
        binary_residue
        - sum(
            charge * pow(modulus, -1, S)
            for modulus, charge in terminal_charges
            if modulus > 1 and modulus % 3
        )
    ) % S
    carry_correction = sum(Fraction(charge, modulus) for modulus, charge in terminal_charges)
    carry_correction = carry_correction.numerator // carry_correction.denominator
    carry = (values[terminal].numerator // values[terminal].denominator) % S
    counts = Counter()
    for t in range(1, B + 1):
        suffix_modulus = 16**t
        chirp = c * pow(16, -t, ternary_modulus) % ternary_modulus
        discrepancy = (
            Fraction(carry - complement - carry_correction, suffix_modulus)
            - Fraction(chirp, ternary_modulus)
            + Fraction(c, ternary_modulus * suffix_modulus)
        )
        assert discrepancy.denominator == 1
        counts["selected_crt_suffixes"] += 1

    e = valuation(ternary_modulus, 3)
    for h in (1, -2, 3, -9):
        reduced_exponent = e - valuation(h, 3)
        if reduced_exponent < 2:
            continue
        reduced_charge = c * (h // 3 ** valuation(h, 3))
        counts["exact_complete_autocorrelations"] += check_complete_autocorrelations(
            3**reduced_exponent, reduced_charge
        )
        for stride in (1, 2, 48, 81):
            for degree in (2, 3, 5):
                counts["selected_binomial_checks"] += check_binomial_phase(
                    reduced_exponent, reduced_charge, stride, 7, degree
                )

    frozen = [p for p in primes if 4 * B < p <= 8 * B - 7 and p % 4 == 1]
    frozen_values = {}
    for p in frozen:
        injection = (p + 7) // 8 if p % 8 == 1 else (p + 3) // 8
        charge = 60 if p % 8 == 1 else -15
        terminal_modulus, terminal_charge = local_charge(values[terminal], p)
        assert terminal_modulus in (1, p)
        scale = terminal_charge * pow(charge * pow(16, terminal - injection, p), -1, p) % p
        observations = []
        for n in range(B + 1, terminal):
            modulus, actual = local_charge(values[n], p)
            assert modulus == p and actual == charge * pow(16, n - injection, p) % p
            terminal_port = terminal_charge * pow(16, n - terminal, p) % p
            assert terminal_port == scale * actual % p
            observations.append(actual)
            counts["selected_frozen_charges"] += 1
            counts["selected_terminal_frozen_clock_transports"] += 1
        frozen_values[p] = observations

    ordered_primes = sorted(frozen, key=multiplicative_order)
    for packet in ([], ordered_primes[:1], ordered_primes[:3]):
        for M in (1, 8, 16, 32):
            joint_period = lcm(M, *(multiplicative_order(p) for p in packet))
            labels_to_clock = {}
            clock_to_labels = {}
            for i, n in enumerate(range(B + 1, terminal)):
                macro = (3 * i) // B
                binary_label = residue(values[n], M)
                label = (macro, binary_label, *(frozen_values[p][i] for p in packet))
                clock = (macro, n % joint_period)
                assert labels_to_clock.setdefault(label, clock) == clock
                assert clock_to_labels.setdefault(clock, label) == label
                counts["exact_joint_clock_labels"] += 1

    seed_scale = 1
    while seed_scale <= 16**terminal * B**2:
        seed_scale *= 5
    periodic_word = int(("a9" * ((B + 1) // 2))[:B], 16)
    for word in (0, 1, periodic_word, S - 1):
        seed = Fraction(ceil((word - values[terminal]) * seed_scale / 16**terminal), seed_scale)
        rival = values[terminal] + 16**terminal * seed
        assert word <= rival < word + Fraction(1, B**2)
        assert residue(rival, S) == binary_residue
        for p in primes:
            if p not in (2, 5):
                assert local_charge(rival, p) == local_charge(values[terminal], p)
                counts["rival_preserved_odd_ports"] += 1
        counts["rival_prescribed_words"] += 1
        if word == 0:
            for n in range(B + 1, terminal):
                near_lock = values[n] + 16**n * seed
                assert abs(near_lock) <= Fraction(2, B**2)
                assert residue(near_lock, 32) == residue(values[n], 32)
                counts["rival_near_lock_clocks"] += 1
    print(f"B={B:3d} ternary_modulus={ternary_modulus:4d} c mod 3={c % 3} frozen={len(frozen)}")
    return counts


def main():
    counts = Counter()
    for B in (63, 128, 149, 199, 257, 281, 511, 769):
        counts.update(check_shell(B))
        counts["terminal_depth_and_sign"] += 1
    counts["high_valuation_alias_checks"] = check_large_stride_alias()
    for exponent in (37, 48, 63):
        for unit in (7, 29):
            for stride in (1, 8, 48, 3**4 * 2**7):
                for degree in (3, 8, 11):
                    counts["synthetic_binomial_checks"] += check_binomial_phase(
                        exponent, unit, stride, 239, degree
                    )
    for name, count in sorted(counts.items()):
        print(f"{name}={count}")


if __name__ == "__main__":
    main()
