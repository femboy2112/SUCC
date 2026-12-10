"""Exact finite influence/current/retarded-memory replay; Python standard library.

Formal roots use Q[z]/(z**D-1). Zero there implies zero at a D-th root.
For NONZERO mutation claims we additionally reduce modulo Phi_D.
No floating arithmetic and no asymptotic inference.
"""

from fractions import Fraction as F
from math import gcd, isqrt, lcm
from functools import lru_cache
import hashlib
import json
from pathlib import Path


def add(*terms):
    out = {}
    for term in terms:
        for k, v in term.items():
            out[k] = out.get(k, F(0)) + v
    return {k: v for k, v in out.items() if v}


def scale(a, q):
    return {k: v * q for k, v in a.items() if v * q}


def shift(a, k, modulus):
    out = {}
    for j, v in a.items():
        q = (j + k) % modulus
        out[q] = out.get(q, F(0)) + v
    return {k: v for k, v in out.items() if v}


def mul(a, b, modulus):
    return add(*(scale(shift(a, k, modulus), v) for k, v in b.items()))


def conj(a, modulus):
    return {(-k) % modulus: v for k, v in a.items()}


def one(k=0, modulus=1):
    return {k % modulus: F(1)}


def poly_div(a, b):
    a = list(a)
    q = [F(0)] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b):
        c, k = a[-1] / b[-1], len(a) - len(b)
        q[k] += c
        for j, x in enumerate(b):
            a[j + k] -= c * x
        while a and not a[-1]:
            a.pop()
    return q, a


@lru_cache(None)
def cyclotomic(n):
    p = [F(-1)] + [F(0)] * (n - 1) + [F(1)]
    for d in range(1, n):
        if n % d == 0:
            p, rem = poly_div(p, cyclotomic(d))
            assert not rem
    return tuple(p)


def nonzero_at_primitive(a, modulus):
    if not a:
        return False
    p = [F(0)] * (max(a) + 1)
    for k, v in a.items():
        p[k] = v
    return bool(poly_div(p, cyclotomic(modulus))[1])


def forcing(n):
    return 15 * (F(4, 8*n-7) - F(2, 8*n-4)
                 - F(1, 8*n-3) - F(1, 8*n-2))


def vector_add(*vecs):
    keys = set().union(*(v.keys() for v in vecs))
    return {k: a for k in keys if (a := add(*(v.get(k, {}) for v in vecs)))}


def project(v, labels, keep=True):
    return {h: p for h, p in v.items() if (h in labels) == keep}


def advance(v, c, modulus):
    inv = pow(16, -1, modulus)
    return {h: shift(p, h*c, modulus)
            for k, p in v.items() for h in [inv*k % modulus]}


def projected_path(v, start, stop, cs, modulus, labels, initial_hidden=False):
    w = project(v, labels, keep=not initial_hidden)
    for k in range(start, stop + 1):
        w = advance(w, cs[k-1], modulus)
        w = project(w, labels, keep=(k == stop))
    return w


def phase_from_source(cs, j, n, modulus):
    c = 0
    for r in range(j, n):
        c = (16*c + cs[r]) % modulus
    return c


def first_return_kernel(v, j, n, cs, modulus, labels):
    c = phase_from_source(cs, j, n, modulus)
    out = {}
    for h in labels:
        k = h
        allowed = True
        for r in range(1, n-j+1):
            k = 16*k % modulus
            if r < n-j and k in labels:
                allowed = False
        if allowed and k in labels and k in v:
            out[h] = shift(v[k], h*c, modulus)
    return out


def memory_replay():
    checks = kernels = crt_checks = mutations = 0
    return_rows = []
    for modulus in (9, 15, 17, 25, 27, 35, 45, 63, 81, 105):
        length = 30
        cs = [(11*n*n + 7*n + 3) % modulus for n in range(1, length+1)]
        z0 = {h: add(scale(one(h, modulus), F(1, 3)),
                     scale(one(3*h, modulus), F(2, 3))) for h in range(modulus)}
        z = [z0]
        for c in cs:
            z.append(advance(z[-1], c, modulus))
        label_sets = [{0, 1}, {0, 1, modulus-1}]
        for m in (1, 3, 5, 7, 9, 15):
            if modulus % m == 0:
                label_sets.append({k*(modulus//m) for k in range(m)})
        for labels in label_sets:
            vs = [project(w, labels) for w in z]
            for n in range(1, length+1):
                immediate = project(advance(vs[n-1], cs[n-1], modulus), labels)
                pieces = [immediate]
                for j in range(n-1):
                    brute = projected_path(vs[j], j+1, n, cs, modulus, labels)
                    fast = first_return_kernel(vs[j], j, n, cs, modulus, labels)
                    assert brute == fast
                    kernels += 1
                    pieces.append(brute)
                eta = projected_path(z0, 1, n, cs, modulus, labels, True)
                result = vector_add(*pieces, eta)
                assert result == vs[n]
                checks += 1
                without_initial = vector_add(*pieces)
                difference = vector_add(vs[n], {h: scale(p, -1)
                                               for h, p in without_initial.items()})
                if any(nonzero_at_primitive(p, modulus) for p in difference.values()):
                    mutations += 1
            # CRT projection closure is checked from the actual operator, not assumed.
            if all((16*h % modulus in labels) == (h in labels)
                   for h in range(modulus)):
                for n in range(1, 6):
                    assert project(advance(z0, cs[n-1], modulus), labels) == advance(
                        project(z0, labels), cs[n-1], modulus)
                    assert not projected_path(z0, 1, n, cs, modulus, labels, True)
                    crt_checks += 1
        k, first = 1, None
        for r in range(1, 2*modulus+1):
            k = 16*k % modulus
            if k == 1:
                first = r
                break
        assert first is not None
        labels = {0, 1}
        for n in range(1, first):
            assert not first_return_kernel({1: one()}, 0, n, [0]*first,
                                           modulus, labels)
        assert first_return_kernel({1: one()}, 0, first, [0]*first,
                                   modulus, labels) == {1: one()}
        return_rows.append({'D': modulus, 'first_return_of_1': first})
    assert mutations > 0
    return {'memory_identities': checks, 'kernel_formula_checks': kernels,
            'crt_operator_closure_checks': crt_checks,
            'hidden_initial_omission_mutations_detected': mutations,
            'return_onsets': return_rows}


def native_replay():
    rows = []
    grid_checks = phase_checks = hidden_checks = depth_checks = band_checks = 0
    boundary_transport_checks = 0
    for N in (2, 3, 4, 8, 16, 31, 32, 63, 64, 127, 128):
        gs = [forcing(n) for n in range(1, N+1)]
        ds = [1]
        for g in gs:
            ds.append(lcm(ds[-1], g.denominator))
        D = ds[-1]
        cs = [int(D*g) for g in gs]
        for p in range(7, 8*N+1, 2):
            if any(p % d == 0 for d in range(3, isqrt(p)+1, 2)):
                continue
            actual, rest = 0, D
            while rest % p == 0:
                rest //= p
                actual += 1
            expected, power, exponent = 0, p, 1
            while power <= 8*N-3:
                if (power % 4 == 1 and power <= 8*N-3) or (
                        power % 4 == 3 and power <= 4*N-1):
                    expected = exponent
                power *= p
                exponent += 1
            assert actual == expected
            depth_checks += 1
        no_wrap_lengths = {}
        for H in (1, 2, 5, 17):
            L, size = -1, H
            while size < D-H:
                L += 1
                size *= 16
            no_wrap_lengths[str(H)] = L
            for h in range(1, H+1):
                exited = False
                retained_steps, edge = 0, h
                while 16*edge <= H:
                    retained_steps += 1
                    edge *= 16
                for step in range(1, min(N, L)+1):
                    k = 16**step*h % D
                    inside = k <= H or k >= D-H
                    if exited:
                        assert not inside
                    exited = exited or not inside
                    band_checks += 1
                    if step > retained_steps:
                        r = retained_steps
                        phase = h*phase_from_source(cs, step-r, step, D)
                        phase += edge*phase_from_source(cs, 0, step-r, D)
                        assert phase % D == h*phase_from_source(cs, 0, step, D) % D
                        boundary_transport_checks += 1
        R, native_x, fixed_x = F(0), 0, 0
        for n, g in enumerate(gs, 1):
            R = 16*R + g
            m = ds[n]//ds[n-1]
            native_x = (16*m*native_x + int(ds[n]*g)) % ds[n]
            fixed_x = (16*fixed_x + cs[n-1]) % D
            assert fixed_x == native_x*(D//ds[n]) % D == int(D*R) % D
            grid_checks += 1
            for h in (1, -1, 3, 5, 17):
                assert (F(h*fixed_x, D) - h*R) % 1 == 0
                phase_checks += 1
            if 16**n < D-1:
                # For K={0,+1,-1}, every intermediate label is genuinely hidden.
                assert all(16**r not in (0, 1, D-1) for r in range(1, n+1))
                assert phase_from_source(cs, 0, n, D) == fixed_x
                hidden_checks += 1
        rows.append({'N': N, 'common_D_bits': D.bit_length(),
                     'full_horizon_no_return': 16**N < D-1,
                     'certified_no_wrap_lengths_by_band': no_wrap_lengths,
                     'source_phase_modulus_exactly_one': True})
    return {'native_fixed_grid_intertwinings': grid_checks,
            'literal_phase_checks': phase_checks,
            'no_return_hidden_boundary_checks': hidden_checks,
            'exact_reduced_envelope_depth_checks': depth_checks,
            'low_band_no_return_checks': band_checks,
            'propagated_hidden_boundary_checks': boundary_transport_checks, 'rows': rows}


def influence_controls():
    q = 5
    a = [one(t, q) for t in range(q)]
    f = [one(-t, q) for t in range(q)]
    c = scale(add(*(mul(x, y, q) for x, y in zip(a, f))), F(1, q))
    assert c == one()
    pair = {}
    for t in range(q):
        for s in range(q):
            gamma = mul(f[t], conj(f[s], q), q)
            pair = add(pair, scale(mul(mul(a[t], conj(a[s], q), q), gamma, q),
                                   F(1, q*q)))
            for u in range(q):
                assert mul(gamma, mul(f[s], conj(f[u], q), q), q) == mul(
                    f[t], conj(f[u], q), q)
    assert pair == one()
    ensemble_checks = 0
    for t in range(q):
        for s in range(q):
            gamma_mix = scale(add(*(one(r*(t-s), q) for r in range(q))), F(1, q))
            expected = one() if t == s else {}
            assert not nonzero_at_primitive(add(gamma_mix, scale(expected, -1)), q)
            ensemble_checks += 1
    diagonal_only = {0: F(1, q)}
    assert nonzero_at_primitive(add(pair, scale(diagonal_only, -1)), q)
    return {'phase_cocycle_checks': q**3, 'ensemble_orthogonality_checks': ensemble_checks,
            'coherent_lock_power': '1', 'diagonal_ensemble_power': '1/5',
            'diagonal_replacement_mutation_detected': True}


def prime_parts(q, limit):
    parts = []
    for p in range(3, limit+1, 2):
        Q = 1
        while q % p == 0:
            q //= p
            Q *= p
        if Q > 1:
            parts.append(Q)
    assert q == 1
    return parts


def current_replay():
    comparisons = transport = mutations = 0
    for B in (3, 8, 16, 23, 32):
        N = 2*B+1
        R = F(0)
        for n in range(1, N+1):
            R = 16*R + forcing(n)
        a, q = R.numerator, R.denominator
        pcs = [(Q, a*pow(q//Q, -1, Q) % Q) for Q in prime_parts(q, 8*N)]
        def is_bank(Q):
            for p in (3, 5):
                z = Q
                while z % p == 0:
                    z //= p
                if z == 1:
                    return True
            return False
        retained = [(Q, c) for Q, c in pcs if is_bank(Q)]
        omitted = [(Q, c) for Q, c in pcs if not is_bank(Q)]
        S = 16**B
        w = (a*pow(q, -1, S) - sum(c*pow(Q, -1, S) for Q, c in omitted)) % S
        for h in (1, -2, 3, 5):
            av = {t: (h*sum((F(c*pow(16, -t, Q) % Q, Q)
                               for Q, c in retained), F(0))) % 1
                  for t in range(1, 2*B+1)}
            fv = {t: F(h*w, 16**t) % 1 for t in range(1, B+1)}
            for t in range(1, B+1):
                tail = sum((F(c, Q*16**t) for Q, c in omitted), F(0))
                assert (h*R/16**t - av[t] - fv[t] - h*tail) % 1 == 0
                transport += 1
            D = lcm(*(v.denominator for v in (*av.values(), *fv.values())))
            ar = {t: one(int(D*v), D) for t, v in av.items()}
            fr = {t: one(int(D*v), D) for t, v in fv.items()}
            C0 = scale(add(*(mul(ar[t], fr[t], D) for t in range(1, B+1))), F(1, B))
            for d in sorted({0, 1, B//2, B-1}):
                Cd = scale(add(*(mul(ar[t+d], fr[t], D)
                                 for t in range(1, B+1))), F(1, B))
                direct = scale(add(*(mul(ar[t+d], add(fr[t+d], scale(fr[t], -1)), D)
                                     for t in range(1, B-d+1))), F(1, B))
                # Apply the two operators separately to the unnormalized constant vector.
                shifted_constant = {t: one() for t in range(d+1, B+1)}
                DF_S = {t: mul(fr[t], z, D) for t, z in shifted_constant.items()}
                S_DF = {t+d: fr[t] for t in range(1, B-d+1)}
                commutator = vector_add(DF_S, {t: scale(z, -1) for t, z in S_DF.items()})
                inserted = scale(add(*(mul(ar[t], z, D)
                                       for t, z in commutator.items())), F(1, B))
                assert inserted == direct
                boundary = scale(add(
                    *(mul(ar[t], fr[t], D) for t in range(1, d+1)),
                    *(scale(mul(ar[t+d], fr[t], D), -1)
                      for t in range(B-d+1, B+1))), F(1, B))
                assert add(C0, scale(Cd, -1), scale(direct, -1)) == boundary
                comparisons += 1
    # Exact small-root mutation: endpoint omission is not a valid identity.
    q, B, d = 5, 3, 1
    av, fv = {t: one(t, q) for t in range(1, 5)}, {t: one() for t in range(1, 4)}
    endpoint = scale(add(mul(av[1], fv[1], q),
                         scale(mul(av[4], fv[3], q), -1)), F(1, B))
    assert nonzero_at_primitive(endpoint, q)
    mutations += 1
    return {'literal_primary_complement_transport_checks': transport,
            'commutator_and_boundary_cases': comparisons,
            'endpoint_omission_mutations_detected': mutations}


def main():
    result = {'status': 'EXACT_FINITE_PASS',
              'scope': 'Finite identities and countermodels only; pi normality OPEN.',
              'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'memory': memory_replay(), 'native_source': native_replay(),
              'paired_influence': influence_controls(), 'selected_current': current_replay()}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
