"""Exact controls for LOCAL_CURRENT_AND_BIRTHS.md.

No floating-point phase sums, fitted rates, imported pi digits, or asymptotic
inference. Output is deterministic JSON, intended to be replayed byte-for-byte.
"""

from collections import Counter
from fractions import Fraction as F
from math import ceil, gcd, prod
import json


def valuation(n, p):
    assert n > 0
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def modone(x):
    return x % 1


def primary(x, p):
    q = x.denominator
    power = 1
    while q % p == 0:
        q //= p
        power *= p
    return F((x.numerator * pow(q, -1, power)) % power, power)


def force(n):
    return 15 * (F(4, 8*n-7) - F(2, 8*n-4)
                 - F(1, 8*n-3) - F(1, 8*n-2))


def primes(bound):
    bits = bytearray(b'\x01') * (bound + 1)
    bits[:2] = b'\x00\x00'
    for p in range(2, int(bound**0.5) + 1):
        if bits[p]:
            bits[p*p:bound+1:p] = b'\x00' * ((bound-p*p)//p+1)
    return [p for p in range(2, bound+1) if bits[p]]


def ports(x, prime_list):
    out = {}
    remaining = x.denominator
    for p in prime_list:
        if remaining % p == 0:
            out[p] = primary(x, p)
            while remaining % p == 0:
                remaining //= p
    assert remaining == 1
    return out


def binary_residue(x, modulus):
    assert x.denominator % 2
    return (x.numerator * pow(x.denominator, -1, modulus)) % modulus


def lift(x, pp, bank):
    return x - sum((v for p, v in pp.items() if p not in bank), F(0))


def symbolic_add(target, phase, coefficient):
    phase = modone(phase)
    target[phase] += coefficient
    if not target[phase]:
        del target[phase]


def is_zero_prime_sum(hist, p, a):
    """Exact vanishing of a Q(zeta_(p^a)) polynomial via its cyclotomic basis."""
    q = p**a
    if a == 0:
        return sum(hist.values()) == 0
    step = q//p
    return all(len({hist.get(r+j*step, 0) for j in range(p)}) == 1
               for r in range(step))


def autocorrelation_checks():
    zeros = constants = lags = 0
    for p, max_a in ((3, 6), (5, 4)):
        for a in range(1, max_a+1):
            q = p**a
            for J in (1, p, p*p, 2*p):
                w = 1 + valuation(J, p)
                T = p**max(0, a-w)
                xs = [pow(16, -J*t, q) for t in range(T)]
                if a > w:
                    assert is_zero_prime_sum(Counter(xs), p, a)
                    zeros += 1
                else:
                    assert len(set(xs)) == 1
                    constants += 1
                for d in range(T):
                    hist = Counter((xs[(t+d) % T]-xs[t]) % q for t in range(T))
                    R = p**max(0, a-2*w)
                    if d % R:
                        assert is_zero_prime_sum(hist, p, a)
                    else:
                        assert len(hist) == 1 and next(iter(hist.values())) == T
                    lags += 1
    return dict(zero_means=zeros, constant_controls=constants, exact_lags=lags)


def derivative_checks():
    checks = survival = mutated_stride = 0
    rows = []
    for q3, q5 in ((81, 125), (243, 625), (729, 3125)):
        for J in (1, 3, 5, 9, 15, 25):
            for ell in (0, 1, 2):
                L = 3**ell
                for K in (2, 3, 7):
                    w5 = 1 + valuation(J, 5)
                    if q5 <= 5**(2*w5)*(K-1):
                        continue
                    survival += 1
                    for r in range(1, K):
                        d = r*L
                        reduced = {}
                        for p, q in ((3, q3), (5, q5)):
                            numerator = (pow(16, -J*d, q)-1) % q
                            actual = q//gcd(q, numerator)
                            a = valuation(q, p)
                            expected = p**max(0, a-1-valuation(J, p)-valuation(d, p))
                            assert actual == expected
                            reduced[p] = actual
                            wrong = p**max(0, a-1-valuation(d, p))
                            mutated_stride += actual != wrong
                            for t in (0, 1, 4):
                                lhs = F(pow(16, -J*(t+d), q)-pow(16, -J*t, q), q)
                                rhs = F(pow(16, -J*t, q)*numerator, q)
                                assert modone(lhs-rhs) == 0
                                checks += 1
                        assert reduced[5] > 5**w5
                        assert F(reduced[3]*reduced[5]) <= (
                            max(F(1), F(q3, 3**(1+valuation(J, 3))*L))
                            * F(q5, 5**w5))
                    rows.append([q3, q5, J, L, K])
    assert mutated_stride > 0
    return dict(exact_phase_checks=checks, finite_survival_certificates=survival,
                omitted_stride_mutations_rejected=mutated_stride,
                certificate_inputs=rows)


def double_derivative_checks():
    phases = certificates = one_cut_mutations = wrong_fixed_driver = 0
    drivers = Counter()
    rows = []
    for q3, q5 in ((243, 3125), (6561, 3125), (531441, 390625)):
        qs = {3: q3, 5: q5}
        for J in (1, 3, 5, 9, 15, 25, 45, 225):
            ws = {p: 1+valuation(J, p) for p in qs}
            p0 = min(qs, key=lambda p: p**ws[p])
            p1 = 5 if p0 == 3 else 3
            assert p0**(2*ws[p0]) <= 15*J
            a1 = valuation(qs[p1], p1)
            L = p1**((a1+1)//2)
            for K in (2, 3, 4, 7):
                if qs[p0] <= p0**(3*ws[p0])*(K-1)**2:
                    continue
                certificates += 1
                drivers[p0] += 1
                for r1 in range(1, K):
                    for r2 in range(1, K):
                        d1, d2 = r1*L, r2*L
                        for p, q in qs.items():
                            charge = 2 if p == 3 else 3
                            factor = ((pow(16, -J*d1, q)-1)
                                      * (pow(16, -J*d2, q)-1)) % q
                            actual = q//gcd(q, factor)
                            expected = p**max(0, valuation(q, p)-2*ws[p]
                                              -valuation(d1, p)-valuation(d2, p))
                            assert actual == expected
                            if p == p1:
                                assert actual == 1
                                single = q//gcd(q, pow(16, -J*d1, q)-1)
                                one_cut_mutations += single != 1
                            else:
                                assert actual > p**ws[p]
                            for t in (0, 1, 5):
                                turns = (pow(16, -J*(t+d1+d2), q)
                                         -pow(16, -J*(t+d1), q)
                                         -pow(16, -J*(t+d2), q)
                                         +pow(16, -J*t, q))
                                oracle = charge*pow(16, -J*t, q)*factor
                                assert modone(F(charge*turns-oracle, q)) == 0
                                phases += 1
                if p0 == 5:
                    # A fixed ternary driver can freeze even though the adaptive
                    # quinary certificate above is valid. The other cut stride
                    # would be a power of 5 and cannot protect its 3-valuation.
                    fixed_q = 3**max(0, valuation(q3, 3)-2*ws[3])
                    if fixed_q <= 3**ws[3]:
                        assert pow(16, J, fixed_q) == 1 % fixed_q
                        wrong_fixed_driver += 1
                rows.append(dict(q3=q3, q5=q5, J=J, driver=p0, L=L, K=K))

    # An intentionally insufficient budget leaves a nontrivial constant port.
    q, J, K, L = 243, 1, 4, 125
    d = 3*L
    assert q > 3**2*(K-1)**2 and not q > 3**3*(K-1)**2
    factor = ((pow(16, -J*d, q)-1)**2) % q
    remaining = q//gcd(q, factor)
    assert remaining == 3 and pow(16, J, remaining) == 1
    hist = Counter([factor])
    assert not is_zero_prime_sum(hist, 3, 5)
    assert phases and one_cut_mutations and wrong_fixed_driver
    return dict(exact_double_phase_checks=phases,
                adaptive_driver_certificates=certificates,
                driver_counts=dict(sorted(drivers.items())),
                one_cut_erasure_mutations_rejected=one_cut_mutations,
                fixed_ternary_driver_mutations_rejected=wrong_fixed_driver,
                missing_third_w_budget_mutations_rejected=1,
                certificate_inputs=rows)


def current_and_alias_checks():
    rows = []
    transport = current = seam = dropped_boundary = 0
    action_checks = changed_action_checks = frozen_carry_mutations = 0

    def action_phase(increments, t, h):
        N = len(increments)-1
        return modone(sum((F(binary_residue(h*increments[N-s], 16**(t-s)),
                             16**(t-s)) for s in range(t)), F(0)))

    for B in (16, 32, 64, 127):
        N = 2*B+1
        prime_list = primes(8*N)
        states = [F(0)]
        increments = [None]
        for n in range(1, N+1):
            states.append(16*states[-1]+force(n))
        R = states[N]
        pp = ports(R, prime_list)
        bank = {3, 5}
        S = 16**B
        w = binary_residue(lift(R, pp, bank), S)
        rho = sum((v for p, v in pp.items() if p not in bank), F(0))

        def A(t):
            return sum((F(v.numerator*pow(16, -t, v.denominator) % v.denominator,
                          v.denominator) for p, v in pp.items() if p in bank), F(0))

        def Fphase(t):
            return F(w % (16**t), 16**t)

        for t in range(1, B+1):
            assert modone(R/16**t-A(t)-Fphase(t)-rho/16**t) == 0
            transport += 1

        for d in (0, 1, 3, B//3):
            left, right = Counter(), Counter()
            for t in range(1, B+1):
                symbolic_add(left, A(t)+Fphase(t), F(1, B))
                symbolic_add(left, A(t+d)+Fphase(t), -F(1, B))
            for t in range(1, B-d+1):
                symbolic_add(left, A(t+d)+Fphase(t+d), -F(1, B))
                symbolic_add(left, A(t+d)+Fphase(t), F(1, B))
            for t in range(1, d+1):
                symbolic_add(right, A(t)+Fphase(t), F(1, B))
            for t in range(B-d+1, B+1):
                symbolic_add(right, A(t+d)+Fphase(t), -F(1, B))
            assert left == right
            dropped_boundary += bool(right)
            current += 1

        for n in range(1, N+1):
            old, new, g = states[n-1], states[n], force(n)
            po, pn, pg = (ports(x, prime_list) for x in (old, new, g))
            all_p = set(po) | set(pg) | set(pn)
            carry = 0
            for p in all_p:
                z = 16*po.get(p, F(0))+pg.get(p, F(0))
                assert modone(z) == pn.get(p, F(0))
                if p not in bank:
                    carry += z.numerator//z.denominator
            assert lift(new, pn, bank) == 16*lift(old, po, bank)+lift(g, pg, bank)+carry
            increments.append(lift(g, pg, bank)+carry)
            seam += 1

        for t in range(1, N+1):
            for h in (1, 3, -5):
                direct = F(binary_residue(h*lift(R, pp, bank), 16**t), 16**t)
                assert action_phase(increments, t, h) == direct
                action_checks += 1

        Qfree = prod(v.denominator for p, v in pp.items() if p not in bank)
        row = dict(B=B, N=N, alias_available=Qfree > 16**N*B**2)
        if row['alias_available']:
            seed = F(ceil(-R*Qfree/16**N), Qfree)
            lock = R+16**N*seed
            assert 0 <= lock < F(1, B**2)
            lp = ports(lock, prime_list)
            assert all(pp.get(p) == lp.get(p) for p in bank)
            assert binary_residue(R, S) == binary_residue(lock, S)
            sp = ports(seed, prime_list)
            failures = []
            for p in sp:
                birth = next(n for n in range(1, N+1) if primary(force(n), p))
                before = birth-1
                assert primary(states[before], p) == 0
                assert primary(states[before]+16**before*seed, p) != 0
                failures.append(dict(p=p, authentic_birth=birth, probe_clock=before))
            assert failures and all(row['p'] not in bank for row in failures)
            row.update(alias_seed_denominator_bits=seed.denominator.bit_length(),
                       prebirth_charge_failures=failures)
            if B == 16:
                changed_increments = [None]
                for n in range(1, N+1):
                    old = states[n-1]+16**(n-1)*seed
                    new = states[n]+16**n*seed
                    g = force(n)
                    po, pn, pg = (ports(x, prime_list) for x in (old, new, g))
                    all_p = set(po) | set(pg) | set(pn)
                    carry = sum((16*po.get(p, F(0))+pg.get(p, F(0)))//1
                                for p in all_p if p not in bank)
                    u = lift(g, pg, bank)+carry
                    assert lift(new, pn, bank) == 16*lift(old, po, bank)+u
                    changed_increments.append(u)
                for t in range(1, N+1):
                    for h in (1, 3, -5):
                        direct = F(binary_residue(h*lift(lock, lp, bank), 16**t), 16**t)
                        assert action_phase(changed_increments, t, h) == direct
                        changed_action_checks += 1
                        frozen_carry_mutations += action_phase(increments, t, h) != direct
        rows.append(row)
    assert dropped_boundary > 0 and frozen_carry_mutations > 0
    return dict(exact_terminal_transport=transport, exact_signed_current_identities=current,
                exact_cross_terminal_carry_identities=seam,
                exact_chronological_action_checks=action_checks,
                exact_changed_seed_action_checks=changed_action_checks,
                frozen_old_carry_mutations_rejected=frozen_carry_mutations,
                dropped_boundary_mutations_rejected=dropped_boundary, rows=rows)


def is_prime(p):
    return p >= 2 and all(p % k for k in range(2, int(p**0.5)+1))


def force_p_unit(n, p):
    """Source p-primary numerator in an interval with no p^2 denominators."""
    out = 0
    for coefficient, d in ((60, 8*n-7), (-30, 8*n-4),
                           (-15, 8*n-3), (-15, 8*n-2)):
        if d % p == 0:
            assert d % (p*p) != 0
            out += coefficient*pow(d//p, -1, p)
    return out % p


def birth_checks():
    rows = []
    source_events = wrong_sign = erased_charge = 0
    ps = (73, 89, 97, 113, 1009, 2017, 65537,
          269, 277, 293, 389, 1021, 4093)
    for p in ps:
        assert is_prime(p) and p % 8 in (1, 5)
        n0 = (p+(7 if p % 8 == 1 else 3))//8
        n1 = (p+1)//2
        charge = 60 if p % 8 == 1 else p-15
        for n in range(1, n1):
            actual = force_p_unit(n, p)
            assert actual == (charge if n == n0 else 0)
            source_events += 1
        assert force_p_unit(n1, p) != 0
        c = charge
        first = None
        carries = []
        for s in range(1, min(n1-n0, 8)):
            total = 16*c
            k, c = divmod(total, p)
            assert c == charge*pow(16, s, p) % p
            carries.append(k)
            if k and first is None:
                first = s
        if p % 8 == 1:
            wanted = 1
            while 60*16**wanted < p:
                wanted += 1
            assert first == wanted and wanted <= (p-1)//8 < n1-n0
            mutant_c = 0
            mutant_carries = []
            for _ in range(wanted):
                mutant_k, mutant_c = divmod(16*mutant_c, p)
                mutant_carries.append(mutant_k)
            assert mutant_carries[-1] == 0 and carries[wanted-1] != 0
            erased_charge += 1
        else:
            assert first == 1 and carries[0] == 15
            assert (16*15)//p != 15
            assert F(-15, p)-primary(F(-15, p), p) == -1
            wrong_sign += 1
        rows.append(dict(p=p, congruence_mod8=p % 8, birth=n0, next_forcing=n1,
                         initial_charge=charge, first_carry_delay=first,
                         first_carries=carries))
    return dict(exact_source_event_checks=source_events,
                erased_charge_mutations_rejected=erased_charge,
                wrong_sign_mutations_rejected=wrong_sign, rows=rows)


def main():
    return dict(schema=1,
                scope='Exact finite arithmetic identities and hostile controls; no normality claim',
                autocorrelation=autocorrelation_checks(),
                short_window_derivatives=derivative_checks(),
                double_cut_derivatives=double_derivative_checks(),
                source_current=current_and_alias_checks(),
                source_births=birth_checks())


if __name__ == '__main__':
    print(json.dumps(main(), indent=2, sort_keys=True))
