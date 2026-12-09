#!/usr/bin/env python3
"""Independent exact audit of PO-02 coefficient resummation.

No transcendental decimal, fitted coefficient, symbolic package or external
dependency is used.  The limit and tail proofs are in SOURCE_AUDIT.md.
"""
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import json

counts = Counter()
mutations = Counter()
lanes = {1: (7, 60), 4: (4, -30), 5: (3, -15), 6: (2, -15)}


def pulse(m, r):
    lane = lanes.get(m*r % 8)
    if lane is None:
        return F(0)
    j, c = lane
    epsilon = 1 if r in (1, 7) else -1
    assert (m+j) % 2 == 0
    return F(c * epsilon**m, m * 2**((m+j)//2))


def g(n):
    return sum((F(c, 8*n-j) for j, c in lanes.values()), F(0))


def block(k, plus):
    if plus:
        return F(15, 16**(k+1)) * (
            F(4, 8*k+1)-F(2, 8*k+4)-F(1, 8*k+5)-F(1, 8*k+6))
    return F(15, 32*16**k) * (
        -F(8, 8*k+2)-F(4, 8*k+3)-F(4, 8*k+4)+F(1, 8*k+7))


plus = [F(0)]
minus = [F(0)]
for k in range(144):
    plus.append(plus[-1]+block(k, True))
    minus.append(minus[-1]+block(k, False))

# Direct PO-02 construction versus independently declared block coefficients.
for k in range(128):
    for r in (1, 3, 5, 7):
        raw = sum((pulse(m, r) for m in range(8*k+1, 8*k+9)), F(0))
        assert raw == block(k, r in (1, 5))
        counts['eight_pulse_blocks'] += 1
    for m in range(8*k+1, 8*k+9):
        assert pulse(m, 1) == pulse(m, 5)
        assert pulse(m, 3) == pulse(m, 7)
        counts['pulse_class_pairings'] += 2
    assert block(k, True) == g(k+1) / 16**(k+1)
    assert block(k, True) > 0 and block(k, False) < 0
    assert plus[k+1]+minus[k+1] > 0
    counts['literal_source_block_equalities'] += 1
    counts['strict_block_and_neutral_signs'] += 3


def prime(p):
    return p >= 2 and all(p % d for d in range(2, int(p**0.5)+1))


primes = [p for p in range(11, 114) if prime(p)]
max_n = max((min(64, p-1)*p+7)//8 for p in primes)
alpha = [F(0)]
for n in range(1, max_n+1):
    alpha.append(alpha[-1] + g(n)/16**n)


def mod(q, p):
    assert q.denominator % p
    return q.numerator * pow(q.denominator, -1, p) % p


for p in primes:
    cumulative = F(0)
    for M in range(1, min(64, p-1)+1):
        cumulative += pulse(M, p % 8)
        n = (M*p+7)//8
        original = mod(p*alpha[n], p)
        assert original == mod(cumulative, p)
        counts['literal_full_rational_state_charges'] += 1
        lane = lanes.get(M*p % 8)
        if lane is not None:
            j, c = lane
            row = (M*p+j)//8
            direct = mod(p*g(row)/16**row, p)
            assert direct == mod(pulse(M, p % 8), p)
            counts['literal_row_current_charges'] += 1
        if M % 8 == 0:
            expected = plus[M//8] if p % 8 in (1, 5) else minus[M//8]
            assert mod(expected, p) == original
            counts['complete_block_native_charges'] += 1
    # The very next stage m=p has denominator p^2 in the actual address.
    row = (p*p+7)//8
    native = g(row) / 16**row
    assert native.denominator % (p*p) == 0
    assert native.denominator % (p*p*p) != 0
    assert pulse(p, p % 8).denominator % p == 0
    counts['depth_one_boundary_failures_detected'] += 1


# Minimal polynomial arithmetic, coefficient order increasing in t.
def clean(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return tuple(a)


def add(a, b):
    n = max(len(a), len(b))
    return clean(tuple((a[i] if i < len(a) else 0) +
                       (b[i] if i < len(b) else 0) for i in range(n)))


def scale(c, a):
    return clean(tuple(c*x for x in a))


def mul(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return clean(c)


def derivative(a):
    return clean(tuple(i*a[i] for i in range(1, len(a))))


P = (4, 0, 0, -2, -1, -1)
H = (0, -8, -4, -4, 0, 0, 1)
D = (16, 0, 0, 0, 0, 0, 0, 0, -1)
N = (2, 0, -1)
Q = (2, -2, 1)
U = add(scale(2, P), H)
V = add(scale(2, P), scale(-1, H))
W = add(mul(derivative(N), Q), scale(-1, mul(derivative(Q), N)))
assert mul(V, Q) == D
assert scale(2, mul(mul(U, N), Q)) == mul(W, D)
assert P == mul((1, -1), (4, 4, 4, 2, 1))
assert H == scale(-1, mul((0, 1), (8, 4, 4, 0, 0, -1)))
assert add(N, scale(-1, Q)) == (0, 2, -2)
counts['polynomial_cross_multiplication_identities'] += 5


def plus_tail_bound(K, upper):
    return F(15 if upper else F(15, 4), 16**K*(8*K+1)*(8*K+2))


def minus_tail_bound(K, upper):
    return F(F(15, 2) if upper else F(15, 4), 16**K*(8*K+2))


# Certify tails within broad bounds using exact further truncations and the
# proved analytical remainder bound at that further truncation.
for K in range(1, 129):
    J = K+16
    lo = plus[J]-plus[K]
    hi = lo+plus_tail_bound(J, True)
    assert plus_tail_bound(K, False) <= lo <= hi <= plus_tail_bound(K, True)
    counts['positive_tail_enclosure_checks'] += 1
    lo = minus[K]-minus[J]
    hi = lo+minus_tail_bound(J, True)
    assert minus_tail_bound(K, False) <= lo <= hi <= minus_tail_bound(K, True)
    counts['negative_tail_enclosure_checks'] += 1

# Finite neutral cancellation is false; its first residual is exactly 1/28.
assert plus[1]+minus[1] == F(1, 28)
mutations['premature_finite_neutrality'] += 1
for k in range(32):
    wrong = F(15, 32*16**k) * (
        -F(8, 8*k+2)-F(4, 8*k+3)-F(4, 8*k+4)-F(1, 8*k+7))
    assert wrong != block(k, False)
    mutations['negative_last_lane_sign'] += 1

# Real closeness of rational templates is not proximity of modular angles.
assert mod(plus[1], 17) == 4
assert mod(plus[1], 41) == 26
assert F(mod(plus[1], 17), 17)-plus[1]/17 == F(1, 16)
assert F(mod(plus[1], 41), 41)-plus[1]/41 == F(9, 16)
mutations['real_lift_substituted_for_modular_angle'] += 2


def eta(p):
    """The mod-4 sign, distinct from the mod-8 Legendre symbol (2/p)."""
    return 1 if p % 4 == 1 else -1


def seed_defect(p, K, s):
    assert p > max(8*K, 7) and s.denominator % p
    C = plus[K]+minus[K]
    expression = p*(alpha[K*p]+s)-eta(p)*(alpha[K]+s)
    if eta(p) == -1:
        expression -= C
    return mod(expression, p)


# Actual shifted rational histories, with the short unit residue retained.
for p in primes:
    for K in range(1, min(6, (p-1)//8)+1):
        seeds = [F(0), F(1), F(-1), F(5, 7), F(-11, 9)]
        seeds += [F(k, 16**N) for N in (1, 3, 8)
                  for k in (1, -1, 7, 31, p, 2*p)]
        for s in seeds:
            d = seed_defect(p, K, s)
            assert d == (-eta(p)*mod(s, p)) % p
            assert (d == 0) == (s.numerator % p == 0)
            assert mod(p*(alpha[K*p]+s), p) == mod(p*alpha[K*p], p)
            counts['unit_sensitive_seed_witnesses'] += 1
            counts['long_charge_seed_blind_controls'] += 1
            if d != 0:
                # Dropping the unit-sensitive short prefix gives the original
                # zero-seed defect and loses the seed entirely.
                assert seed_defect(p, K, F(0)) == 0
                mutations['discarded_short_unit_residue'] += 1
                assert d != (eta(p)*mod(s, p)) % p
                mutations['reversed_seed_witness_sign'] += 1


def crt(residues, bank):
    M = 1
    for p in bank:
        M *= p
    return sum(a*(M//p)*pow(M//p, -1, p)
               for a, p in zip(residues, bank)) % M


# Small complete-domain CRT tests, using actual finite rational witnesses.
# Cases below and above the precise capacity threshold are both included.
for B, N, bank in [(1, 2, [11]), (1, 2, [11, 13]),
                   (2, 3, [11, 13]), (2, 3, [11, 13, 17]),
                   (2, 5, [11, 13, 17])]:
    K = 1
    M = 1
    for p in bank:
        M *= p
    word_count = 16**B
    signatures = {}
    for k in range(word_count):
        s = F(k, 16**N)
        residues = tuple((-eta(p)*pow(16, N, p)*seed_defect(p, K, s)) % p
                         for p in bank)
        assert residues == tuple(k % p for p in bank)
        assert crt(residues, bank) == k % M
        signatures.setdefault(residues, []).append(k)
        counts['exact_word_crt_reconstructions'] += 1
    assert (len(signatures) == word_count) == (M >= word_count)
    counts['exact_crt_capacity_thresholds'] += 1
    if M < word_count:
        assert tuple(seed_defect(p, K, F(0)) for p in bank) == tuple(
            seed_defect(p, K, F(M, 16**N)) for p in bank)
        mutations['insufficient_bank_collision_controls'] += 1

receipt = {
    'parent': '64c01df4be0608e41989d6b3e8d4a0913256282a PO-02',
    'exact_counts': dict(counts),
    'decisive_mutations': dict(mutations),
    'first_block': {'plus': str(plus[1]), 'minus': str(minus[1]),
                    'neutral_residual': str(plus[1]+minus[1])},
    'scope': 'Real coefficient resummation, not fixed-prime long-time p-adic convergence or normality.'
}
Path(__file__).with_name('source_resummation_receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
print(json.dumps(receipt, indent=2))
