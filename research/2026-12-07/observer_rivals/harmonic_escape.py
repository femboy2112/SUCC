"""Finite packet-byte detectors at the fifteen fixed-circle anchors."""
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import sys

# Run from the repository root, or directly from the research-note directory.
repo = next(p for p in (Path.cwd(), *Path(__file__).resolve().parents)
            if (p / "observational_succ" / "duck_bbp.py").is_file())
sys.path.insert(0, str(repo / "research/2026-12-07/ordinal_disclosure"))
from packet_decoder_probe import model_numerators, read_streams
from winding_digit_probe import winding

HARMONICS = (1, 37, 43, 73)
LOW, HIGH = Fraction(7, 256), Fraction(9, 256)
EDGE = HIGH**2 * Fraction(256, 255)


def distance(numerator, modulus):
    residue = numerator % modulus
    return Fraction(min(residue, modulus-residue), modulus)


def lookahead(h):
    m, denom = 0, 1
    while denom < 256*abs(h):
        m, denom = m+1, denom*16
    return m


def approximate(windings, at, h, perturbation=0):
    numerator = 0
    m = lookahead(h)
    for digit in windings[at:at+m]:
        numerator = 16*numerator + digit-15+perturbation
    return h*numerator, 16**m


def flags(numerator, denom):
    return [distance(15*numerator-j*denom, 15*denom) >= Fraction(1, 32)
            for j in range(15)]


def actual():
    ranges = ((97, 146), (175, 225))
    length = max(lookahead(h) for h in HARMONICS)
    clocks = sorted({n for start, end in ranges for n in range(start, end+length)})
    states = model_numerators(clocks)
    precision = max(clocks)+40
    (digits, _), _ = read_streams(precision)
    pi_floor = 3*16**precision + int(digits, 16)
    rows = []
    for start, end in ranges:
        wind = [winding(states[n]%256, states[n+1]%256) for n in range(start,end+length-1)]
        for h in HARMONICS:
            lower = [Fraction()] * 15
            upper = [Fraction()] * 15
            escapes = [0] * 15
            for n in range(start, end):
                num, den = approximate(wind, n-start, h)
                flags_here = flags(num, den)
                true_den = 16**(precision+1-n)
                uncertainty = Fraction(h, true_den)
                # BBP and Machin agreement gives a strict enclosure of h*y_n modulo one.
                for j, escaped in enumerate(flags_here):
                    midpoint = distance(15*h*pi_floor-j*true_den, 15*true_den)
                    dlo = max(0,midpoint-uncertainty)
                    dhi = min(Fraction(1,2),midpoint+uncertainty)
                    if escaped:
                        assert dlo >= LOW
                    else:
                        assert dhi < HIGH
                    escapes[j] += escaped
                    lower[j] += dlo**2
                    upper[j] += dhi**2
            for count, lo, hi in zip(escapes, lower, upper):
                assert LOW**2*count <= lo <= hi <= (Fraction(1,4)+EDGE)*count+EDGE
            rows.append(dict(first_clock=start,last_clock=end-1,h=h,
                             counts_at_anchors_0_to_14=escapes))
    return rows


def rational_wind(seed, ticks):
    e = Fraction(3,32)
    phase, symbols = seed, []
    for _ in range(ticks+1):
        model = 256*(phase-e)
        symbols.append((model.numerator//model.denominator)%256)
        phase = (16*phase)%1
    return [winding(a,b) for a,b in zip(symbols,symbols[1:])]


def controls():
    checks = mutated = 0
    for ell in range(15):
        wind = rational_wind(Fraction(ell,15),17)
        for h in HARMONICS:
            for start in range(14):
                seen = flags(*approximate(wind,start,h))
                assert [j for j,value in enumerate(seen) if not value] == [(h*ell)%15]
                wrong = flags(*approximate(wind,start,h,perturbation=1))
                assert wrong[h*ell%15]
                checks += 15
                mutated += 1
    wind = rational_wind(Fraction(1,43),25)
    counts = Counter()
    for start in range(21):
        for h in HARMONICS:
            counts[h] += flags(*approximate(wind,start,h))[0]
    assert counts[43]==0 and all(counts[h]>0 for h in (1,37,73))
    return dict(fixed_anchor_boolean_checks=checks,unit_winding_mutations_detected=mutated,
                seven_cycle_zero_anchor_escapes=dict(counts))


if __name__ == "__main__":
    print(json.dumps(dict(lookahead={h:lookahead(h) for h in HARMONICS},
                          genuine=actual(),calibrations=controls()),indent=2))
