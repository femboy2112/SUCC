"""Control for primitive phase and p-adic precision in the generalized decoder."""
from fractions import Fraction


def decode(text, h=3):
    bits = list(map(int, text))
    b, a = 0, 1
    for j, bit in enumerate(bits):
        a *= h**bit
        b = h**bit * b + (bit << j)
    n = len(bits)
    phase = Fraction(int(text, 2), 2**n - 1)
    det = 2**n - a
    x = y = Fraction(b, det)
    for bit in bits:
        if y.numerator % 2 != bit or x.denominator != y.denominator:
            raise ValueError(text)
        y = ((h**bit)*y+bit)/2
    if y != x:
        raise ValueError("closure")
    return (phase.denominator, det, b, x)


def solutions(text, m):
    closed = 0
    for seed in range(m):
        a = seed
        for digit in text:
            a = (a * 3**int(digit) + int(digit))*pow(2,-1,m) % m
        closed += int(a == seed)
    return closed


expected = {
    '00010011101': (2047,1805,5320,Fraction(56,19)),
    '00011110111': (2047,-139,18904,Fraction(-136)),
    '00001111111': (2047,-139,32944,Fraction(-32944,139)),
    '0000011': (127,119,160,Fraction(160,119)),
    '0000101': (127,119,112,Fraction(16,17)),
}
for word, known in expected.items():
    actual = decode(word)
    if actual != known:
        raise ValueError(word, actual)
    print(word, *actual)
for m, count in ((5,5), (19,19), (95,95), (361,0), (1805,0)):
    actual = solutions('00010011101',m)
    if actual != count:
        raise ValueError(m, actual)
    print(m, actual)
