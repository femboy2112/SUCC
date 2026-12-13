#!/usr/bin/env python3
"""Exact finite calibration of moving-aperture reference defects.

Standard library only. No assertion below infers distribution of pi from
finite data. The direct Fourier implementation uses the exact power-of-two
cyclotomic relation z^(M/2)=-1, not a floating Fourier transform.
"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import argparse
import json
import platform


def forcing(n):
    return F(60, 8*n-7)-F(30, 8*n-4)-F(15, 8*n-3)-F(15, 8*n-2)


def integer_sector(r):
    q = r.denominator
    assert q % 2
    E = q
    for p in (3, 5):
        while E % p == 0:
            E //= p
    Q = q // E
    c = (r.numerator * pow(E, -1, Q)) % Q if Q > 1 else 0
    u = (r.numerator * pow(Q, -1, E)) % E if E > 1 else 0
    z = r-F(c, Q)-F(u, E)
    assert z.denominator == 1
    return z.numerator


def valuation(h, b):
    assert h
    v = 0
    while h % b == 0:
        h //= b
        v += 1
    return v


def cyclotomic_sum(weights, h, M):
    """Integer vector for sum weights[x] exp(2pi i h*x/M)."""
    out = [0]*(M//2)
    for x, w in weights.items():
        r = (h*x) % M
        out[r % (M//2)] += w if r < M//2 else -w
    return out


def single_character(h, D, M, weight):
    r = (h*D) % M
    out = [0]*(M//2)
    out[r % (M//2)] = weight if r < M//2 else -weight
    return out


def main(max_screen):
    counts = Counter()
    mutations = Counter()
    # Independent direct histogram/Fourier calibration of B1.
    for b, depth in ((2, 5), (4, 3), (16, 1)):
        for j in range(1, depth+1):
            old, M, m = b**j, b**(j+1), b**(j-1)
            for D in (-1, 0, 1, b+1):
                pushed = Counter((b*b*v+D) % M for v in range(old))
                assert len(pushed) == m
                assert set(pushed.values()) == {b}
                weights = {x: b*pushed.get(x, 0)-1 for x in range(M)}
                for h in range(M):
                    actual = cyclotomic_sum(weights, h, M)
                    expected = ([0]*(M//2) if h % m else
                                single_character(h, D, M, M))
                    if h % M == 0:
                        expected[0] -= M
                    assert actual == expected
                    counts['direct_cyclotomic_B1'] += 1
                counts['direct_pushforward_histograms'] += 1
    # Literal source, no imported digits or older probe implementation.
    r = F(0)
    zs = {0: 0}
    for n in range(1, 2*max_screen+4):
        r = 16*r+forcing(n)
        zs[n] = integer_sector(r)
        counts['literal_fraction_source_steps'] += 1
    D = {j: zs[2*j+3]-256*zs[2*j+1]
         for j in range(1, max_screen)}
    screens = {j: zs[2*j+1] % 16**j
               for j in range(1, max_screen+1)}
    for j in D:
        assert screens[j+1] == (256*screens[j]+D[j]) % 16**(j+1)
        counts['actual_gluing'] += 1
    tapes = {
        'actual': D,
        'zero_lock': {j: 0 for j in D},
        'constant_bias': {j: 1 for j in D},
        'thue_morse': {j: j.bit_count() % 2 for j in D},
    }
    for name, current in tapes.items():
        v = {1: screens[1] if name == 'actual' else 7}
        for j in current:
            v[j+1] = (256*v[j]+current[j]) % 16**(j+1)
        for C in range(2, max_screen+1):
            M = 16**C
            # All forcing later than j, in the final integer grid.
            later = {}
            acc = 0
            for j in range(C-1, 0, -1):
                later[j] = acc
                acc += 256**(C-1-j)*current[j]
            assert v[C] == acc % M
            energy = F(0)
            for j in range(C//2, C):
                a = 2*j-C
                term = F(255, 1536) if a == -1 else F(65535, 6*65536*16**(2*a))
                energy += term
                counts['transported_band_energy_terms'] += 1
            assert energy == F(1, 6)-F(1, 6*M*M)
            counts['orthogonal_energy_sums'] += 1
            for v_h in range(C):
                for unit in (-17, -3, -1, 1, 2, 3, 15, 17):
                    h = unit*16**v_h
                    predicted = (C+v_h)//2
                    active = []
                    for j in range(1, C):
                        ell = 16**(C-j-1)*h
                        present = ell % 16**(j-1) == 0 and ell % 16**(j+1) != 0
                        if present:
                            active.append(j)
                    assert active == [predicted]
                    counts['unique_birth_selection'] += 1
                    j = active[0]
                    phase = h*(256**(C-j-1)*current[j]+later[j]) % M
                    assert phase == h*v[C] % M
                    counts['exact_transported_phase'] += 1
                    if name == 'actual':
                        wrong_sign = h*(-256**(C-j-1)*current[j]+later[j]) % M
                        mutations['wrong_current_sign_detected'] += wrong_sign != phase
                        wrong_multiplier = h*(16**(C-j-1)*current[j]+later[j]) % M
                        mutations['wrong_transport_multiplier_detected'] += wrong_multiplier != phase
                        wrong_birth = (C+v_h+1)//2
                        mutations['wrong_birth_index_detected'] += wrong_birth != j
            for unit in (1, 2, -1):
                h = unit*M
                for j in range(1, C):
                    ell = 16**(C-j-1)*h
                    assert ell % 16**(j+1) == 0
                    counts['grid_invisible_character_checks'] += 1
        counts['current_tapes'] += 1
    assert all(mutations[k] for k in ('wrong_current_sign_detected',
                                    'wrong_transport_multiplier_detected',
                                    'wrong_birth_index_detected'))
    return {
        'status': 'PASS', 'arithmetic': 'exact integers and Fraction; cyclotomic coefficient vectors',
        'python': platform.python_version(),
        'source_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
        'parent_commit': 'b176eb20da6843a4adcc360862988fed712c1a60',
        'max_screen': max_screen, 'counts': dict(counts),
        'mutations': dict(mutations),
        'scope': 'Finite identities and controls only. A single-screen phase or Green norm is not an asymptotic time-average bound.',
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-screen', type=int, default=48)
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    assert args.max_screen >= 2
    result = json.dumps(main(args.max_screen), indent=2, sort_keys=True)+'\n'
    if args.out:
        args.out.write_text(result)
    else:
        print(result, end='')
