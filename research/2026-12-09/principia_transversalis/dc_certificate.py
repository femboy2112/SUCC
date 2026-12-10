#!/usr/bin/env python3
"""Authenticated finite Green near-DC enclosures. Standard library only.

All theorem-facing arithmetic is exact Fraction/integer arithmetic. Decimal
displays are never certificates. Run with --out DIRECTORY to preserve JSON.
The finite checks do not imply an asymptotic bound or pi normality.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
import json
from math import factorial
from pathlib import Path

BANK = (64, 128, 256, 512, 1024)
GUARD = 16
GRID = 1 << 48
COUNTS = Counter()


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def enclosure(x, y, bits=128):
    q = 1 << bits
    return F(floor(x*q), q), F(ceil(y*q), q)


def arctan_interval(q, n=80):
    terms = [F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(n)]
    a = sum(terms, F(0))
    b = a + F((-1)**n, (2*n+1)*q**(2*n+1))
    return min(a, b), max(a, b)


def pi_interval():
    a, b = arctan_interval(5)
    c, d = arctan_interval(239)
    # Machin identity: pi = 16 arctan(1/5) - 4 arctan(1/239).
    lo, hi = enclosure(16*a-4*d, 16*b-4*c, 160)
    assert F(314159, 100000) < lo < hi < F(355, 113)
    assert hi-lo < F(1, 1 << 150)
    return lo, hi


def machin_fixedpoint(bits):
    """Independent high-precision pi interval, using bounded integer divisions."""
    scale = 1 << bits
    def atan(q):
        lower = upper = j = 0
        power = q
        while True:
            t = scale // ((2*j+1)*power)
            if t == 0:
                # The next alternating remainder has magnitude < one unit.
                if j % 2: lower -= 1
                else: upper += 1
                return lower, upper
            if j % 2:
                lower -= t+1
                upper -= t
            else:
                lower += t
                upper += t+1
            j += 1
            power *= q*q
            COUNTS['independent_machin_integer_terms'] += 1
    a, b = atan(5)
    c, d = atan(239)
    return 16*a-4*d, 16*b-4*c, scale


def verify_completed_phases(B, points, error, machin):
    lo, hi, scale = machin
    den = 16*scale
    for n, point in zip(range(B+1, 2*B+1), points):
        a = 15*lo*16**n
        b = 15*hi*16**n
        left = F(a % den, den)
        right = left+F(b-a, den)
        grid_point = F(point, GRID)
        lift = floor(left-grid_point+F(1, 2))
        assert grid_point+lift-error <= left
        assert right <= grid_point+lift+error
        COUNTS['independent_machin_phase_enclosures'] += 1


def sin_turn_interval(r, pi):
    r -= floor(r+F(1, 2))
    p, q = pi
    x = r*(p+q)
    term = x
    value = x
    for j in range(32):
        term *= -x*x / ((2*j+2)*(2*j+3))
        value += term
    # Degree 66 Taylor polynomial (even coefficient zero), remainder order 67.
    error = F(4**67, factorial(67)) + abs(r)*(q-p)
    COUNTS['certified_sine_intervals'] += 1
    return enclosure(value-error, value+error)


def multiply(x, y):
    a = [u*v for u in x for v in y]
    return min(a), max(a)


def source_states():
    wanted = {2*B+GUARD: B for B in BANK}
    value = F(0)
    out = {}
    for n in range(1, max(wanted)+1):
        g = F(60, 8*n-7)-F(30, 8*n-4)-F(15, 8*n-3)-F(15, 8*n-2)
        assert g > 0
        value = 16*value + g
        COUNTS['direct_fraction_source_steps'] += 1
        if n in wanted:
            out[wanted[n]] = value
    return out


def authentic_grid(B, terminal):
    M = 2*B+GUARD
    den = terminal.denominator * 16**(M-B-1)
    num = terminal.numerator % den
    points = []
    for n in range(B+1, 2*B+1):
        points.append(num*GRID//den)
        num = 16*num % den
        COUNTS['authenticated_phase_intervals'] += 1
    tau = F(15, (8*M+1)*(8*M+2))
    # Completed y_n is within this circular error of the quantized relay.
    error = F(1, GRID)+tau/F(16**GUARD)
    return points, error


def lag_numerators(points):
    B = len(points)
    out = [B*GRID*GRID]
    for d in range(1, B):
        total = 0
        for i in range(B-d):
            r = (points[i+d]-points[i]) % GRID
            total += 6*r*r-6*GRID*r+GRID*GRID
        out.append(total)
        COUNTS['exact_bernoulli_pairs'] += B-d
    return out


def near_dc(points, delta, phase_error, pi):
    B = len(points)
    numerators = lag_numerators(points)
    sums = [F(0), F(0)]
    q = delta.denominator
    sins = [sin_turn_interval(F(j, q), pi) for j in range(q)]
    reciprocal = (1/pi[1], 1/pi[0])
    for d, c in enumerate(numerators[1:], 1):
        sinc = multiply(sins[(delta.numerator*d) % q], reciprocal)
        term = multiply((F(c, d), F(c, d)), sinc)
        sums[0] += term[0]
        sums[1] += term[1]
        COUNTS['certified_integrated_lags'] += 1
    denominator = 3*B*GRID*GRID
    mass = (delta/3+sums[0]/denominator, delta/3+sums[1]/denominator)
    # Off-diagonal B2 error <=2 phase_error, integrated arc length 2 delta.
    transfer = 4*delta*phase_error*(B-1)
    completed_mass = (max(F(0), mass[0]-transfer), min(F(1, 6), mass[1]+transfer))
    J = F(numerators[0]+2*sum(numerators[1:]), 6*B*B*GRID*GRID)
    J_true = (max(F(0), J-2*phase_error), min(F(1, 6), J+2*phase_error))
    # Universal AF-SHARP bound, simple rational constant 4, C^2=1/6.
    allowance = F(2, 3*B)/delta
    assert J <= mass[1]+allowance
    assert completed_mass[0] <= completed_mass[1]
    assert mass[1]-mass[0] < F(1, 10**25)
    COUNTS['sharp_localization_fixtures'] += 1
    return {
        'delta': str(delta),
        'phase_error': str(phase_error),
        'near_dc_grid_interval': [str(x) for x in mass],
        'near_dc_completed_interval': [str(x) for x in completed_mass],
        'near_dc_display': [float(x) for x in completed_mass],
        'green_completed_interval': [str(x) for x in J_true],
        'green_display': [float(x) for x in J_true],
        'spectral_transfer_error': str(transfer),
        'localization_error': str(allowance),
        'certified_green_upper_from_dc': str(min(F(1, 6), completed_mass[1]+allowance)),
        'dc_green_upper_display': float(min(F(1, 6), completed_mass[1]+allowance)),
        'lag_numerators': [str(x) for x in numerators],
        'grid_sha256': hashlib.sha256(json.dumps(points, separators=(',', ':')).encode()).hexdigest(),
    }


def controls(pi):
    # Known exact trigonometric values must lie in independently made intervals.
    for r, value in ((F(0), F(0)), (F(1, 4), F(1)),
                     (F(1, 2), F(0)), (F(3, 4), F(-1))):
        lo, hi = sin_turn_interval(r, pi)
        assert lo <= value <= hi
        COUNTS['known_sine_controls'] += 1
    # The q=9 primary chirp becomes exactly constant under tilt 1/3.
    for t in range(72):
        assert (pow(16, -t, 9)-1-3*t) % 9 == 0
        COUNTS['resonant_tilt_controls'] += 1
    # The sharp order control uses constant tapes; two other fixtures prevent
    # accidentally testing only stationary/maximal signals.
    out = []
    for B in (1, 8, 16):
        points = [(j*j*GRID//(2*B)) % GRID for j in range(B)]
        row = near_dc(points, F(1, 2), F(0), pi)
        assert F(row['near_dc_grid_interval'][0]) <= F(1, 6)
        assert F(row['near_dc_grid_interval'][1]) >= F(1, 6)
        COUNTS['whole_circle_parseval_controls'] += 1
        out.append({'B': B, 'control': 'whole_circle', **row})
    for B in (16, 32, 64):
        cases = {
            'constant': [0]*B,
            'alternating': [(j % 2)*(GRID//2) for j in range(B)],
            'spatial_grid': [j*GRID//B for j in range(B)],
        }
        for name, points in cases.items():
            row = near_dc(points, F(1, 8), F(0), pi)
            if name == 'constant':
                assert F(row['green_completed_interval'][0]) == F(1, 6)
                assert F(row['near_dc_grid_interval'][1]) < F(1, 6)
                COUNTS['constant_tape_leakage_controls'] += 1
                # Flipping every signed off-diagonal term makes the purported
                # positive spectral mass negative in this exact fixture.
                assert F(1, 12)-F(row['near_dc_grid_interval'][0]) < 0
                COUNTS['wrong_off_diagonal_sign_mutations'] += 1
            out.append({'B': B, 'control': name, **row})
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    pi = pi_interval()
    control_rows = controls(pi)
    states = source_states()
    machin = machin_fixedpoint(8*max(BANK)+128)
    rows = []
    for B in BANK:
        points, error = authentic_grid(B, states[B])
        verify_completed_phases(B, points, error, machin)
        # Aperture is fixed before seeing data: reciprocal nearest lower power
        # of two to sqrt(B), not optimized to the observed spectrum.
        q = 1 << ((B.bit_length()-1)//2)
        rows.append({'B': B, 'leader_clock': 2*B+GUARD,
                     **near_dc(points, F(1, q), error, pi)})
    receipt = {
        'status': 'VERIFIED_FINITE',
        'scope': 'finite authenticated Green spectral enclosures; no asymptotic claim',
        'base_commit': '8ff7af641e65c45b4503fa99e7cefb8444503dc2',
        'source': 'R_0=0; literal four-pole Fraction recurrence; beta=15*pi/16',
        'pi_interval': [str(x) for x in pi],
        'independent_machin_bits': 8*max(BANK)+128,
        'independent_machin_interval_width': str(F(machin[1]-machin[0],machin[2])),
        'bank': list(BANK), 'guard': GUARD, 'grid': str(GRID),
        'counts': dict(COUNTS), 'actual': rows, 'controls': control_rows,
    }
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out/'dc_receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps({'status': receipt['status'], 'counts': receipt['counts'],
                      'actual': [{k:r[k] for k in ('B','near_dc_display',
                         'green_display','dc_green_upper_display')} for r in rows]}, indent=2))


if __name__ == '__main__':
    main()
