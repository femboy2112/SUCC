"""An adaptive decoder for the literal BBP clock, using integer arithmetic."""
from fractions import Fraction
from functools import cache
from math import comb

TAPS = ((1, 4), (4, -2), (5, -1), (6, -1))


def force(n):
    return sum(Fraction(w, 8*(n-1)+j) for j, w in TAPS)


def states(n):
    if n < 0:
        raise ValueError("a physical cutoff must be nonnegative")
    value = Fraction()
    yield value
    for j in range(1, n+1):
        value = 16*value + force(j)
        yield value


def residue(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def octave_2(n, modulus):
    # Combining the two even addresses is essential before 2-adic reduction.
    num = 120*n*n - 89*n + 16
    den = (2*n-1)*(4*n-1)*(8*n-7)*(8*n-3)
    return num * pow(den, -1, modulus) % modulus


def dyadic(n, bits):
    if n < 0 or bits < 0:
        raise ValueError("clock and precision must be nonnegative")
    if bits == 0:
        return 0
    modulus = 2**bits
    return sum(16**h * octave_2(n-h, modulus)
               for h in range(min(n, (bits+3)//4))) % modulus


@cache
def quinary_table(digits):
    """Newton coefficients for (5 H(5n)-H(n))/25 modulo 5^digits."""
    degree = 2*digits + 4
    modulus = 5**digits
    # Small consecutive values with the unmodified taps and exact cancellation.
    H = [Fraction()]
    for n in range(1, 5*degree+1):
        H.append(H[-1] + force(n) / 16**(n-1))
    row = [residue((5*H[5*n] - H[n])/25, modulus) for n in range(degree+1)]
    coefficients = []
    while row:
        coefficients.append(row[0])
        row = [(b-a) % modulus for a, b in zip(row, row[1:])]
    return tuple(coefficients)


def quinary(n, digits):
    if n < 0 or digits < 0:
        raise ValueError("clock and precision must be nonnegative")
    if digits == 0:
        return 0
    coefficients = quinary_table(digits)
    return sum(c * comb(n, j) for j,c in enumerate(coefficients) if j <= n) % 5**digits


def clock_word(n, digits):
    if n < 0 or digits < 0:
        raise ValueError("clock and precision must be nonnegative")
    if digits == 0:
        return 0
    two, five = 2**digits, 5**digits
    a, b = dyadic(n, digits), quinary(n, digits)
    return a + two * ((b-a)*pow(two, -1, five) % five)


def shell(k):
    if k < 1:
        raise ValueError("a positive BBP clock has 5-adic denominator depth at least one")
    return (5**k+7)//8, (5**(k+1)+7)//8


def precision(k, base):
    if base < 2:
        raise ValueError("a radix must be at least two")
    lo, hi = shell(k)
    digits, size = 0, 1
    while size < hi-lo:
        digits += 1
        size *= base
    return digits


def locate(k, word, base=10):
    """Recover the positive clock from its 5-pole depth and one local word."""
    if base not in (2, 10):
        raise ValueError("available clocks are the raw binary and paired decimal clocks")
    length = precision(k, base)
    evaluate = dyadic if base == 2 else clock_word
    guess, size = 0, 1
    for j in range(length):
        # Unit slope +1 mod 2, -1 mod 10, identical sign in base 2.
        diff = (evaluate(guess, j+1) - word) % (base*size)
        if diff % size:
            raise ValueError("inconsistent lower digits")
        guess += (diff//size)*size
        size *= base
    lo, hi = shell(k)
    n = lo + (guess-lo) % size
    if n >= hi:
        raise ValueError("word is absent from this finite clock shell")
    return n
