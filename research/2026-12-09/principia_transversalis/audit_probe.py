#!/usr/bin/env python3
"""Small exact, separately written controls for the carry gluing audit."""
from collections import Counter
from fractions import Fraction as F
import json


def forcing(n):
    return F(60, 8*n-7)-F(30, 8*n-4)-F(15, 8*n-3)-F(15, 8*n-2)


def crt_state(r):
    A, q = r.numerator, r.denominator
    assert q % 2 == 1
    Q, E = 1, q
    for p in (3, 5):
        while E % p == 0:
            E //= p
            Q *= p
    c = (A * pow(E, -1, Q)) % Q if Q > 1 else 0
    u = (A * pow(Q, -1, E)) % E if E > 1 else 0
    a, e = F(c, Q), F(u, E)
    z = r-a-e
    assert z.denominator == 1
    return z.numerator, a, e, Q, c


def main():
    checks = Counter()
    r = F(0)
    states = [crt_state(r)]
    for n in range(1, 67):
        r = 16*r+forcing(n)
        states.append(crt_state(r))
        checks['literal_fraction_steps'] += 1

    assert 16*forcing(4)+forcing(5) == F(121643419, 23546985)
    assert 16*forcing(10)+forcing(11) == F(18463811939, 27402594219)
    checks['independent_gamma_fraction_checks'] += 2
    assert 0 < 16*forcing(4)+forcing(5) < 6
    assert 0 < 16*forcing(10)+forcing(11) < 1
    checks['gamma_bounds'] += 2

    currents, screens = {}, {}
    for B in range(1, 33):
        n = 2*B+1
        z, a, e, Q, c = states[n]
        modulus = 16**B
        screens[B] = z % modulus
        w = (z+c*pow(Q, -1, modulus)) % modulus
        assert (w-c*pow(Q, -1, modulus)) % modulus == screens[B]
        checks['decharging'] += 1
        if B <= 31:
            zn, an, en, _, _ = states[n+2]
            direct = zn-256*z
            via_fractions = 256*(a+e)+16*forcing(n+1)+forcing(n+2)-(an+en)
            assert via_fractions.denominator == 1
            assert direct == via_fractions
            assert -1 <= direct <= (512 if B >= 4 else 517)
            currents[B] = direct
            checks['independent_current_evaluation'] += 1

    wrong_sign = wrong_step = 0
    for B in range(1, 32):
        target = screens[B+1]
        modulus = 16**(B+1)
        assert (256*screens[B]+currents[B]) % modulus == target
        checks['authentic_gluing'] += 1
        wrong_sign += (256*screens[B]-currents[B]) % modulus != target
        wrong_step += (16*screens[B]+currents[B]) % modulus != target
    assert wrong_sign > 0 and wrong_step > 0

    for B in range(2, 33):
        memory = sum(256**(B-1-j)*currents[j] for j in range(B//2, B))
        assert memory % 16**B == screens[B]
        checks['memory_formula'] += 1

    for B0 in range(1, 9):
        for delta in (1, 2, 7, 15, 16, 17, 255, 256, 257, -1, -16):
            delta %= 16**B0
            if not delta:
                continue
            a, reduced = 0, delta
            while reduced % 16 == 0:
                a += 1
                reduced //= 16
            expiry = 2*B0-a
            alternate = (screens[B0]+delta) % 16**B0
            for B in range(B0, 2*B0+3):
                expected = 256**(B-B0)*delta % 16**B
                assert (alternate-screens[B]) % 16**B == expected
                assert (alternate == screens[B]) == (B >= expiry)
                checks['sharp_forgetting_instances'] += 1
                if B < 2*B0+2:
                    alternate = (256*alternate+currents[B]) % 16**(B+1)

    # A bounded, aperiodic, explicitly nonnormal current control: only digits 0,1.
    digit = [0] + [(n-1).bit_count() % 2 for n in range(1, 258)]
    z = [0]
    for n in range(1, 258):
        z.append(16*z[-1]+digit[n])
    for B in range(1, 128):
        n = 2*B+1
        D = 16*digit[n+1]+digit[n+2]
        assert D in (0, 1, 16, 17)
        assert z[n+2]-256*z[n] == D
        assert (256*(z[n] % 16**B)+D) % 16**(B+1) == z[n+2] % 16**(B+1)
        checks['thue_morse_current_controls'] += 1

    # Concrete witnesses to the nonperiodicity proof's valuation step.
    for P in range(1, 65):
        v2 = (P & -P).bit_length()-1
        k = v2+9
        n = 2**k-1
        t = lambda j: j.bit_count() % 2
        assert (t(n+1)-t(n)) % 2 != (t(n+P+1)-t(n+P)) % 2
        checks['nonperiodicity_valuation_witnesses'] += 1

    print(json.dumps({
        'status': 'passed',
        'exact_arithmetic': 'Python fractions and integers',
        'checks': dict(checks),
        'mutation_rejections': {'wrong_current_sign': wrong_sign, 'wrong_shell_step': wrong_step},
        'scope': 'finite independent-method controls; no asymptotic source decay or full suite claim'
    }, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
