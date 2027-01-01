"""Cross-check the signed Green cell-uniformization maximum."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random


def green(x):
    t = x % 1
    return t*t-t+F(1, 6)


def cyclic_energy(base, word):
    rotations = (word[j:] + word[:j] for j in range(len(word)))
    phases = [
        F(sum(d*base**(len(word)-1-j) for j, d in enumerate(clock)), base**len(word)-1)
        for clock in rotations
    ]
    energy = sum(green(x-y) for x in phases for y in phases)/len(word)**2
    aperture = sum(base*F(n, len(word))**2 for n in Counter(word).values())-1
    return phases, aperture, energy


def primitive_energy_from_signed_pair_integral(mass, positions):
    """Independent Green integral from E|X-Y| and the signed first moment."""
    n = len(mass)
    h = F(1, n)
    centers = [F(i, n) + h/2 for i in range(n)]
    first_moment = sum(p*(x-m) for p, x, m in zip(mass, positions, centers))
    absolute = F(0)
    for i, (p, x) in enumerate(zip(mass, positions)):
        for j, (q, y) in enumerate(zip(mass, positions)):
            lo, hi = j*h, (j+1)*h
            if lo <= x <= hi:
                cross = ((x-lo)**2+(hi-x)**2)/(2*h)
            else:
                cross = abs(x-centers[j])
            whole_cells = h/3 if i == j else abs(centers[i]-centers[j])
            absolute += p*q*(abs(x-y)-2*cross+whole_cells)
    return -2*first_moment**2-absolute


def controls():
    if not __debug__:
        raise RuntimeError("Run the exact finite controls with assertions enabled")
    rng = Random(210)
    checked = 0
    for n in (2, 3, 4, 16):
        h = F(1, n)
        for _ in range(8):
            # Small active bank keeps endpoint minimization exhaustive.
            units = tuple(rng.randrange(1, 9) if i < 5 else 0 for i in range(n))
            mass = tuple(F(q, sum(units)) for q in units)
            k = min(n, 5)
            best_sign = min(product((-1, 1), repeat=k),
                            key=lambda sign: abs(sum(a*w for a, w in zip(sign, units))))
            imbalance = sum(a*p for a, p in zip(best_sign, mass))
            maximum = (2*h/3)*sum(p*p for p in mass)-h*h*imbalance**2/2
            endpoint = [
                i*h + (0 if i < k and best_sign[i] == 1 else h)
                for i in range(n)
            ]
            assert primitive_energy_from_signed_pair_integral(mass, endpoint) == maximum
            for _ in range(4):
                positions = [i*h + h*F(rng.randrange(25), 24) for i in range(n)]
                energy = primitive_energy_from_signed_pair_integral(mass, positions)
                assert 0 <= energy <= maximum
                checked += 1
    print("endpoint maxima", 32, "interior checks", checked)
    for base in (2, 16):
        high = base//2
        a = cyclic_energy(base, (0, high))
        b = cyclic_energy(base, (0, 0, high, high))
        assert a[1] == b[1] and a[2] != b[2]
        print("radix", base, "aperture", a[1], "Green energies", a[2], b[2])
    assert cyclic_energy(16, (0, 8))[2] == F(73, 1734)
    assert cyclic_energy(16, (0, 0, 8, 8))[2] == F(53, 1542)


if __name__ == "__main__":
    controls()
