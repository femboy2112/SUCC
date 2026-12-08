"""Pure-Python exact checks of the signed ternary-tower radix law."""
import json
from math import gcd


def repeating_word(numerator, denominator):
    initial = numerator % denominator
    assert initial and gcd(initial, denominator) == 1
    remainder = initial
    digits = []
    while True:
        digit, remainder = divmod(16 * remainder, denominator)
        digits.append("0123456789abcdef"[digit])
        if remainder == initial:
            return "".join(digits)


def complement(word):
    return "".join(format(15 - int(d, 16), "x") for d in word)


def rotation(word, places):
    return word[places:] + word[:places]


def denominator(level):
    q = 3**level
    return 2**q + 1 - (-1)**level * 2**((q + 1) // 2)


def verify_tower(levels):
    widths = []
    for level in range(levels):
        m = 3**level
        q = 3 * m
        e = (-1)**level
        x = 2**m
        d = 2**((m - 1) // 2)
        h = 2 * d * (x + 1)
        a, rem_a = divmod(denominator(level + 1), denominator(level))
        b, rem_b = divmod(2**q - 1, x - 1)
        companion = 2 * b - a
        assert rem_a == rem_b == 0
        assert a == 1 + (d + e) * h and b == 1 + d * h
        assert (d + e) * b - d * a == e
        assert a * companion == x**4 - x**2 + 1
        j = (-((m - 1) // 2) * pow(4, -1, q)) % q
        original = repeating_word(1, b)
        assert len(original) == q
        shifted = rotation(original, j)
        a_word = repeating_word(a, b)
        companion_word = repeating_word(companion, b)
        expected = shifted if level % 2 else complement(shifted)
        assert a_word == expected
        assert companion_word == complement(expected)
        for modulus in (a, companion):
            if modulus > 1:
                assert pow(16, q, modulus) == 1
                assert pow(16, m, modulus) != 1
        widths.append(q)
    return widths


def verify_nine_clock():
    native_words = {19: "0d79435e5", 37: "06eb3e453",
                    73: "0381c0e07", 109: "02593f69b"}
    assert 16**6 + 16**3 + 1 == 3 * 19 * 37 * 73 * 109
    numerator_count = 0
    for prime, target in native_words.items():
        assert repeating_word(1, prime) == target
        assert sum(int(target[i:i+3], 16) for i in (0, 3, 6)) == 4095
        for numerator in range(1, prime):
            word = repeating_word(numerator, prime)
            total = sum(int(word[i:i+3], 16) for i in (0, 3, 6))
            assert total in (4095, 8190)
            numerator_count += 1
    assert repeating_word(37, 73) == "81c0e0703"
    assert repeating_word(73, 37) == "f914c1bac"
    assert pow(262657, 27, 279073) == 228072
    # The literal digit reversal, a symmetric rotation, and loss of the sign
    # alternate all give independently falsifiable outputs.
    reversed_37 = native_words[37][::-1]
    assert all(native_words[73] not in (rotation(reversed_37, j),
                                        complement(rotation(reversed_37, j)))
               for j in range(9))
    assert all(repeating_word(73, 37) != rotation(native_words[37], j)
               for j in range(9))
    assert pow(262657, 27, 279073) not in (1, 279072)
    assert repeating_word(279073, 262657) != rotation(repeating_word(1, 262657), 26)
    return numerator_count


if __name__ == "__main__":
    widths = verify_tower(7)
    print(json.dumps({"ternary_widths": widths, "signed_words_checked": 2 * len(widths),
                      "nine_clock_numerators": verify_nine_clock(),
                      "hostile_controls": ["reversal even up to shift/complement",
                                           "symmetric rotation", "reciprocal signed extension",
                                           "erased level sign"]}, sort_keys=True))
