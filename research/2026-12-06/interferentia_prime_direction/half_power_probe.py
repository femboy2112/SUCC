"""Recover physical prime-state residues with an oriented even-power moment."""
import json
from fractions import Fraction
from math import gcd

TAPS = (4, 0, 0, -2, -1, -1, 0, 0)


def orientation(p, precision, unit):
    order = (p - 1) * p ** (precision - 1)
    odd = order
    while odd % 2 == 0:
        odd //= 2
    return pow(unit, -odd, p ** precision), odd


def residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def rebuild(n, p, depth):
    top = 1
    while p * top <= 8 * n:
        top *= p
    total = 0
    for h in range(depth):
        layer = p ** h
        if layer > top:
            break
        scale = top // layer
        modulus = p ** (depth - h)
        for u in range(1, 8 * n // scale + 1):
            if u % p == 0:
                continue
            index, lane = divmod(scale * u - 1, 8)
            theta, odd = orientation(p, depth - h, u)
            tap = TAPS[lane] * pow(16, -index, modulus)
            total += layer * (tap * theta * pow(u, odd - 1, modulus) % modulus)
    return top, total % p ** depth


def check():
    checks = 0
    fibers = {}
    first_twist_failure = {}
    for p, size in ((37, 4), (73, 8)):
        for m in (1, 2):
            modulus = p ** m
            images, squares = set(), {}
            for u in range(1, modulus):
                if gcd(u, p) > 1:
                    continue
                theta, odd = orientation(p, m, u)
                images.add(theta)
                square = u * u % modulus
                squares.setdefault(square, []).append(theta)
                assert theta * pow(square, (odd - 1) // 2, modulus) % modulus == pow(u, -1, modulus)
                assert orientation(p, m + 1, u)[0] % modulus == theta
                checks += 1
            assert len(images) == size
            assert all(len(pair) == 2 and pair[0] == -pair[1] % modulus for pair in squares.values())
            fibers[f"{p}^{m}"] = len(squares)
        assert orientation(p, 1, p - 1)[0] == p - 1
        assert pow(orientation(p, 1, p - 1)[0], 2, p) == 1
        plain = true = 0
        for u in range(1, p):
            index, tap = divmod(u - 1, 8)
            weight = TAPS[tap] * pow(16, -index, p)
            true = (true + weight * pow(u, -1, p)) % p
            plain = (plain + weight * pow(u, 8, p)) % p
            if plain != true:
                first_twist_failure[p] = (u, true, plain)
                break
    assert first_twist_failure == {37: (4, 22, 23), 73: (5, 69, 38)}
    assert [orientation(37, 1, u)[0] for u in (2, 3, 5)] == [6, 36, 31]
    assert [orientation(73, 1, u)[0] for u in (2, 3, 5)] == [1, 27, 22]
    assert len({pow(2, j, 37) for j in range(36)}) == 36
    assert len({pow(2, j, 73)*pow(3, k, 73) % 73 for j in range(9) for k in range(12)}) == 36
    assert len({pow(5, j, 73) for j in range(72)}) == 72
    direct, clocks = Fraction(), {1, 4, 5, 10, 19, 36, 37, 115, 116, 119, 273, 274, 409}
    state_checks = 0
    for n in range(1, max(clocks) + 1):
        direct *= 16
        direct += sum(Fraction(c, 8 * (n - 1) + j) for j, c in enumerate(TAPS, 1) if c)
        if n in clocks:
            for p in (37, 73):
                for depth in (1, 2, 3, 4):
                    top, measured = rebuild(n, p, depth)
                    assert measured == residue(top * direct / 16 ** (n - 1), p ** depth)
                    state_checks += 1
    return dict(unit_inverse_and_lift_checks=checks, square_fibers=fibers,
                state_residues=state_checks, dropped_character_first_failure=first_twist_failure)


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
