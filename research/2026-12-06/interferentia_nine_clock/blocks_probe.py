"""Exact controls for the primitive real and angular factors at the ternary clock."""
import json
from math import gcd, isqrt, prod


def digits(n, base):
    result = []
    while n:
        n, remainder = divmod(n, base)
        result.append(remainder)
    return list(reversed(result))


def denominator(e, sign):
    q = 3 ** e
    return 2 ** q + 1 - sign * (-1) ** e * 2 ** ((q + 1) // 2)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def verify_order_of_two(prime_divisor, order):
    assert prime(prime_divisor)
    assert pow(2, order, prime_divisor) == 1
    for divisor in (2, 3):
        if order % divisor == 0:
            assert pow(2, order // divisor, prime_divisor) != 1


# Explicit complete factorizations for ascending A-, M, A+ at four levels.
FACTORS = [
    [[], [7], [13]],
    [[37], [73], [109]],
    [[246241], [262657], [279073]],
    [[3618757, 4977454861], [2593, 71119, 97685839], [106979941, 168410989]],
]


def main():
    reversals = []
    doubling = []
    prime_checks = 0
    for e in range(1, 12):
        q = 3 ** e
        r = q // 3
        x = 2 ** r
        b = 2 ** ((r + 1) // 2)
        m = x * x + x + 1
        lower, upper = m - b * (x + 1), m + b * (x + 1)
        selected, other = (upper, lower) if e % 2 else (lower, upper)

        assert (2 ** q - 1) == (x - 1) * m
        assert denominator(e, 1) == denominator(e - 1, 1) * selected
        assert denominator(e, -1) == denominator(e - 1, -1) * other
        assert lower * upper == x ** 4 - x * x + 1
        assert lower + upper == 2 * m
        assert gcd(lower, m) == gcd(m, upper) == gcd(lower, upper) == 1
        assert {selected % 10, m % 10} == {3, 7}
        if r >= 9:
            assert 15 * max(selected, m) <= 16 * min(selected, m)
        if e <= len(FACTORS):
            for block, order, factors in zip((lower, m, upper), (4 * q, q, 4 * q), FACTORS[e - 1]):
                assert prod(factors) == block
                for p in factors:
                    verify_order_of_two(p, order)
                    prime_checks += 1
        # Small explicit numeral checks complement the all-level ratio proof.
        if e <= 7 and digits(selected, 10)[::-1] == digits(m, 10):
            reversals.append(q)
        if 2 * lower - 1 == m:
            doubling.append(q)

    assert reversals == doubling == [9]
    possible = [b for b in range(2, 74) if 36 % (b - 1) == 0]
    assert possible == [2, 3, 4, 5, 7, 10, 13, 19, 37]
    matched = [b for b in range(2, 201) if digits(37, b)[::-1] == digits(73, b)]
    assert matched == [10]
    assert digits(511, 10)[::-1] != digits(481, 10)  # The cumulative pair differs.
    print(json.dumps({
        "exact_level_checks": 11,
        "whole_block_decimal_reversals_through_level_7": reversals,
        "lower_doubling_matches": doubling,
        "prime_order_checks": prime_checks,
        "matching_bases_through_200": matched,
        "directly_verified_composite_level": 81,
    }, indent=2))


if __name__ == "__main__":
    main()
