"""Enclose a predeclared set of two-strand BBP shell Fourier coefficients."""
from fractions import Fraction
from pathlib import Path
import json
import sys

SIBLING = Path(__file__).resolve().parents[1] / "inferential_dichotomies"
sys.path.insert(0, str(SIBLING))
from marked_holdout import read_streams
from prime_fibers import SCALE, fine_character, prime_sieve, select_prime

SHELLS = (3001, 6173, 12547)
MODES = ((1, 0), (0, 1), (1, 1), (1, -1), (2, 1), (1, 2))
DIGITS = 9


def interval(total, size, error):
    midpoint = Fraction(total, size * SCALE)
    low = (midpoint - error) * 1_000_000
    high = (midpoint + error) * 1_000_000
    return [low.__floor__(), high.__ceil__()]


def run():
    end = 2 * max(SHELLS) + DIGITS
    (digits, _), guard = read_streams(end)
    primes = prime_sieve(6 * max(SHELLS))
    scale = 16 ** DIGITS
    rows = []
    for size in SHELLS:
        try:
            prime, order = select_prime(size, primes)
        except ValueError:
            rows.append(dict(shell=size, status="no admissible prime"))
            continue
        birth = (prime + 7) // 8
        state = 4 * pow(16, size - birth, prime) % prime
        sums = {mode: [0, 0] for mode in MODES}
        for n in range(size, 2 * size):
            prefix = int(digits[n-1:n-1+DIGITS], 16)
            for (u, v), acc in sums.items():
                numerator = ((u-v) * state * scale + v * prefix * prime) % (prime * scale)
                real, imag = fine_character(numerator, prime * scale)
                acc[0] += real
                acc[1] += imag
            state = state * 16 % prime
        modes = []
        for (u, v), (real, imag) in sums.items():
            # Inherited rational trigonometric enclosure plus certified prefix error.
            error = Fraction(1, 25000) + Fraction(7 * abs(v), scale)
            modes.append(dict(u=u, v=v, real=interval(real, size, error),
                              imaginary=interval(imag, size, error)))
        rows.append(dict(shell=size, prime=prime, order=order, modes=modes))
    return dict(scope="authentic zero-seeded shell averages; rectangular millionths",
                verified_pi_hex_digits=end, guard=guard, phase_digits=DIGITS, rows=rows)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
