"""Four-tap/complementary chart arithmetic and isospectral denominator control."""
import json
from fractions import Fraction


P = (4, 0, 0, -2, -1, -1, 0, 0)
Q = (0, 4, 2, 2, 0, 0, Fraction(-1, 2), 0)


def residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def state(n, taps):
    current = Fraction(0)
    for i in range(n):
        force = sum((Fraction(t, 8 * i + j) for j, t in enumerate(taps, 1) if t),
                    Fraction())
        current = 16 * current + force
    return current


def normalized_residue(n, k, L, taps):
    """Directly strip the denominator valuation, retaining the physical address."""
    p = 73
    mod = p ** L
    coefficients = [residue(c, mod) for c in taps]
    result = 0
    for deficit in range(min(k + 1, L)):
        address_power = p ** (k - deficit)
        for multiplier in range(1, 8 * n // address_power + 1):
            if multiplier % p == 0:
                continue
            address = address_power * multiplier
            octave, j = divmod(address - 1, 8)
            weight = coefficients[j] * pow(16, -octave, mod)
            result += p ** deficit * weight * pow(multiplier, -1, mod)
    return result % mod


def run():
    D = 2
    p = 73
    k = D
    length = D + 1
    m = 8 * ((p ** D + 7) // 8)
    n0 = m // 8
    modulus = p ** length
    direct = [state(n0, taps) for taps in (P, Q)]
    baseline = [residue(p ** k * u / 16 ** (n0 - 1), modulus) for u in direct]
    assert baseline == [220902, 325142]
    target = p ** D
    local_lambda = (target - baseline[0]) * pow(baseline[1] - baseline[0], -1, modulus) % modulus
    q37 = 37 ** 61
    multiple = local_lambda * pow(q37, -1, modulus) % modulus
    assert (local_lambda, multiple) == (361059, 91378)
    records = []
    for scale in (1, 17):
        coefficient = Fraction(multiple * q37, 1 + scale * q37 * modulus)
        assert 0 < coefficient < 1 and coefficient != Fraction(1, 2)
        assert residue(coefficient, q37) == 0
        assert residue(coefficient, modulus) == local_lambda
        mixed = tuple((1 - coefficient) * a + coefficient * b for a, b in zip(P, Q))
        mixed_state = state(n0, mixed)
        assert mixed_state == (1 - coefficient) * direct[0] + coefficient * direct[1]
        assert residue(p ** D * mixed_state / 16 ** (n0 - 1), modulus) == target
        for k in (2, 3, 4, 7):
            lower = m * p ** (k - D)
            n = (lower + 7) // 8
            assert p ** k <= 8 * n < p ** (k + 1)
            assert m <= (8 * n) // p ** (k - D) < m + 1
            assert [normalized_residue(n, k, length, taps) for taps in (P, Q)] == baseline
            assert normalized_residue(n, k, length, mixed) == target
            records.append(dict(denominator_scale=scale, k=k, n=n, normalized_residue=target))
    return dict(target_loss=D, modulus=modulus, source_and_complement=baseline,
                lambda_local=local_lambda, crt_coefficient=multiple,
                chart_denominator='1 + scale * 37^61 * 73^3', checked_clocks=records)


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
