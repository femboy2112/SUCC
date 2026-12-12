"""Finite controls for BANDS.md. Pure Python 3, exact unless labeled numerical."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from json import dumps
from math import comb, cos, cosh, exp, fsum, log, prod, sin, sqrt, tau, lcm


def phi(s, L, a):
    return max(Q(0), Q(s, L) - a)**2


def q(s, L, a):
    return (phi(s+2, L, a)-2*phi(s, L, a)+phi(s-2, L, a))/4


def walsh(L, a):
    """Walsh transform by butterflies on the full truth table, index bit 1 = -1."""
    v = [phi(L-2*j.bit_count(), L, a) for j in range(1 << L)]
    for i in range(L):
        for j in range(1 << L):
            k = j | (1 << i)
            if k != j:
                v[j], v[k] = (v[j]+v[k])/2, (v[j]-v[k])/2
    return v


def expect(means, fun):
    law = {0: 1}
    for m in means:
        new = Counter()
        for s, mass in law.items():
            for x in (-1, 1):
                new[s+x] += mass*((1+x*m)*Q(1, 2))
        law = new
    return sum(mass*fun(s) for s, mass in law.items())


def paired_norm(L, a, d, shared=True):
    law = {(0, 0): 1}
    for i in range(1, L-1):
        new = Counter()
        for (s, t), mass in law.items():
            for x, y in product((-1, 1), repeat=2):
                w = Q(2+x*y, 8) if shared and i < d else Q(1, 4)
                new[s+x, t+y] += mass*w
        law = new
    assert sum(law.values()) == 1
    return sum(w*q(s, L, a)*q(t, L, a) for (s, t), w in law.items()) / 2


def spectrum(v, d, h):
    """Expand the marked Walsh polynomials into signed digits at zeta=1."""
    out = {}
    for digits in product((-1, 0, 1), repeat=d-1):
        mask = 1 + (1 << d) + sum(1 << i for i, x in enumerate(digits, 1) if x)
        for last in (-1, 1):
            k = h*(1+sum(x*16**i for i, x in enumerate((*digits, last), 1)))
            assert k not in out
            out[k] = v[mask]/2**(mask.bit_count()-1)
    return out


def exact_checks():
    counts = Counter()
    for L, a in product(range(2, 8), (Q(1, 5), Q(2, 3))):
        v = walsh(L, a)
        assert all(isinstance(x, Q) for x in v)
        means = [Q(2, 3), -1, Q(-1, 2), 1, Q(1, 7), Q(-4, 5), Q(-1, 3)][:L]
        terms = Counter()
        for mask, c in enumerate(v):
            subset = [i for i in range(L) if mask & (1 << i)]
            key = (subset[0], subset[-1]) if len(subset) >= 2 else None
            terms[key] += c*prod(means[i] for i in subset)
        assert sum(terms.values()) == expect(means, lambda s: phi(s, L, a))
        counts['walsh_truth_tables'] += 1
        for s in range(2-L, L-1, 2):
            assert 0 <= q(s, L, a) <= Q(2, L*L)
            assert s > a*L-2 or q(s, L, a) == 0
        bank = set()
        for d in range(1, L):
            for i in range(L-d):
                interior = means[i+1:i+d]+[0]*(L-d-1)
                val = expect(interior, lambda s: q(s, L, a))
                assert terms[i, i+d] == means[i]*means[i+d]*val
                counts['marked_group_identities'] += 1
            coefs = spectrum(v, d, 8)
            assert len(coefs) == 2*3**(d-1)
            assert all(k % 16 == 8 and 14*8*16**d <= 15*abs(k) <= 16*8*16**d
                       for k in coefs)
            assert not bank.intersection(coefs)
            bank.update(coefs)
            assert bank.isdisjoint(-k for k in bank)
            norm = sum(c*c for c in coefs.values())
            assert norm == paired_norm(L, a, d)
            counts['paired_parseval'] += 1
            if d > 1:
                # Mutations incorrectly erase the common Haar draw or a marked port.
                assert paired_norm(L, a, d, False) < norm
                assert sum(c*c for k, c in coefs.items() if k > 0) < norm
                counts['independent_copy_mutations_rejected'] += 1
                counts['one_sided_mutations_rejected'] += 1
    return counts


def certified_lock():
    """Exact bounds on (1) for the same-forcing locked cofactor, y=v and z=0.

    No array of size B is allocated. Uniform analytic bounds replace enumeration.
    """
    L, B, a = 60, 16**30, Q(2, 3)
    assert 16**L == B**2
    # H_B >= 2^(2B-1)/(2B)^2 by the central binomial bound in IA-1.
    # The exponent comparison below proves H_B >= 64 B^2 as B=2^120.
    assert B == 2**120 and 2*B-1 >= 8+4*120
    # Thus ||v_n|| <= T_n + 1/H_B <= 1/(32 B^2) for this comparison seed.
    delta = Q(1, 32*B**2)
    # tau < 8; all absolute bank frequencies <= (16^L-1)/15, with h=1.
    amp = 1-8*delta*((16**L-1)//15)
    assert amp > Q(9, 10)
    err = Q(2*(L-1), B) + sum(Q(2*(L-d), L**2)*8*delta*((16**(d+1)-1)//15)
                               for d in range(1, L))
    first = (1-a-Q(L-1, B))**2
    # e > 2, so exp(-a^2 L/2) <= 2^-floor(a^2 L/2).
    lower = first-Q(L+1, 2**int(a*a*L/2))-err
    assert 0 < lower < first
    # Conditional independence given x and Jensen give P(S=S'=38) >= P(S=38)^2.
    # This event is inside the Chernoff tail. Hence *any* proved exponential
    # upper envelope for that tail must be >= the following rational floor.
    assert a*L-2 == 38 and 2*48-(L-2) == 38
    p = Q(comb(L-2, 48), 2**(L-2))
    saturated = []
    for d in range(1, L):
        E_lower = 2*3**(d-1)*amp**2
        if 2*E_lower*p*p >= 4:
            saturated.append(d)
    rhs_lower = sum(Q(2*(L-d), L*L) for d in saturated)
    assert lower > Q(1, 10) and first < Q(1, 9) < rhs_lower
    return {'chart': 'same-forcing locked cofactor', 'L': L, 'B': str(B),
            'a': str(a), 'certified': '1/10 < R < 1/9 < RHS',
            'first_certified_saturated_span': min(saturated), 'rhs_lower': str(rhs_lower)}


def source(B, locked=False):
    """Literal four taps. Only the evaluation of the real tail is truncated."""
    taps = [Q(0)] + [Q(4, 8*j-7)-Q(2, 8*j-4)-Q(1, 8*j-3)-Q(1, 8*j-2)
                     for j in range(1, 2*B+32)]
    x, H, rows = Q(0), 3, []
    for n in range(1, 2*B):
        x = (16*x+taps[n]) % 1
        H = lcm(H, 2*n-1)
        if n == B:
            H0 = H
        if n < B:
            continue
        # T - T^(32) < 16^-32/(8(n+32)+1)^2 by the source contract.
        tail = sum(taps[n+j]/16**j for j in range(1, 33))
        assert 0 < tail < Q(1, (8*n+1)**2)
        raw = (-tail) % 1 if locked else x
        rows.append((Q(0) if locked else (x+tail) % 1, raw, Q(int(H*raw), H)))
    return rows, H0


def phasor(x, k):
    # Reduce before conversion to double, including for the largest bank modes.
    angle = tau*float((k*x) % 1)
    return complex(cos(angle), sin(angle))


def rate(L, d, a):
    base = 0 if L == 2 else 2*max(a*L-2, 0)**2/(2*L+d-5)
    u = log((a+sqrt(9-8*a*a))/(3*(1-a)))
    mgf = (1+3*cosh(u))/4
    assert log(mgf) <= 3*u*u/8+1e-13
    return max(base, u*(a*L-2)-(L-2)*log(mgf))


def numerical(B, L, h, index, locked=False):
    rows, H0 = source(B, locked)
    z, y = [row[0] for row in rows], [row[index] for row in rows]
    delta = Q(1, (8*B+1)**2)+(Q(1, H0) if index == 2 else 0)
    assert all(abs((u-v+Q(1, 2)) % 1-Q(1, 2)) <= delta for u, v in zip(z, y))
    W = sum(phasor(u, h) for u in z)/B
    phase = W.conjugate()/abs(W) if W else 1
    a = Q(1, 3)
    v = walsh(L, a)

    def means(u):
        return [(phase*phasor(u, h*16**j)).real for j in range(L)]

    mz, my = list(map(means, z)), list(map(means, y))
    full = fsum(expect(m, lambda s: float(phi(s, L, a))) for m in mz)/B
    reconstruction = float(v[0])+float(v[1])*fsum(map(sum, mz))/B
    rhs = err = 0.0
    energies = []
    for d in range(1, L):
        coefs = spectrum(v, d, h)
        E = fsum(abs(sum(phasor(u, k) for u in y)/B)**2 for k in coefs)
        energies.append(round(E, 9))
        # Independent pair implementation of the product formula.
        def kernel(u):
            return (2*phasor(u, h).real*phasor(u, h*16**d).real
                    * prod(1+2*phasor(u, h*16**j).real for j in range(1, d)))

        pair = fsum(kernel(u-vv) for u in y for vv in y)/B**2
        assert abs(E-pair) < 1e-9

        def group(m, i=0):
            return (m[i]*m[i+d]*expect(m[i+1:i+d]+[0]*(L-d-1),
                                       lambda s: float(q(s, L, a))))

        gz = fsum(map(group, mz))/B
        gy = fsum(map(group, my))/B
        transport = 2*tau*h*float(delta)*(16**(d+1)-1)/(15*L**2)
        assert abs(gy-gz) <= transport+1e-11
        assert abs(gy) <= sqrt(E*float(sum(c*c for c in coefs.values())))+1e-11
        for i in range(L-d):
            shifted = fsum(group(m, i) for m in mz)/B
            assert abs(shifted-gz) <= 4*i/(B*L**2)+1e-11
            reconstruction += shifted
        err += (L-d)*(4/(B*L)+transport)
        threshold = rate(L, d, float(a))
        assert float(sum(c*c for c in coefs.values())) <= 2/L**4*exp(-threshold)+1e-12
        rhs += (L-d)/L**2*min(2, sqrt(2*E)*exp(-threshold/2))
    assert abs(full-reconstruction) < 1e-10
    jensen = max(0, abs(W)-(L-1)/B-float(a))**2
    assert full+1e-11 >= jensen
    R = jensen-(L+1)*exp(-float(a*a)*L/2)-err
    assert R <= rhs+1e-10
    return {'B': B, 'L': L, 'h': h, 'chart': 'raw' if index == 1 else 'cofactor',
            'seed': 'locked with truncated tail' if locked else 'zero',
            'E': energies, 'R': round(R, 9), 'rhs': round(rhs, 9)}


def main():
    if not __debug__:
        raise RuntimeError('Assertions required')
    checks = exact_checks()
    lock = certified_lock()
    cases = [numerical(*args) for args in ((16, 2, 8, 1), (67, 3, 1, 2),
                                          (37, 6, 15, 1), (37, 3, 1, 2, True))]
    print(dumps({'exact': checks, 'exact_lock': lock, 'numeric_diagnostics': cases,
                 'scope': 'Small numerical R bounds are vacuous. Only the large locked cofactor '
                          'uses the exact nonvacuous enclosure.'}, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
