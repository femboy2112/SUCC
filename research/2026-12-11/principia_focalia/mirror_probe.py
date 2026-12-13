"""Run with python mirror_probe.py. Exact integer controls and finite complex checks."""
from cmath import exp, pi
from fractions import Fraction
from math import sqrt


def grid(j):
    limit = (1 << j) * (j - 1) // j
    q = 1
    a = 1
    while a <= limit:
        b = a
        while b <= limit:
            q = max(q, b)
            b *= 5
        a *= 3
    return q


def exact():
    # Build a shared finite tape. Unwritten continuation is zero in this fixture.
    digits = [0] * (1 << 12)
    rows = []
    for j in range(3, 12):
        B, q = 1 << j, grid(j)
        k, mod = B - q, 15 * q
        assert j * k >= B
        r, orbit = 1, set()
        for i in range(q):
            orbit.add(r)
            digits[B + k + i], r = divmod(r * 16, mod)
        assert r == 1 and orbit == set(range(1, mod, 15))
        rows.append((B, k, q))
    # On every shell compare intermediate shifts to their target exactly.
    power = 1
    num = 0
    shell_error = {}
    for n in reversed(range(8, len(digits))):
        num = num + digits[n] * power
        power *= 16
        j = n.bit_length() - 1
        B, k, q = rows[j - 3]
        pos = n - B
        d = (k if pos < k else B) - pos
        mod = 15 * q
        target = 0 if pos < k else pow(16, pos - k, mod)
        diff = abs(num * mod - target * power)
        assert diff * 16**d <= mod * power
        shell_error[B] = shell_error.get(B, Fraction()) + Fraction(1, 4**d)
    assert all(v <= Fraction(2, 3) for v in shell_error.values())
    # Unbalanced triangle vs balanced. Exact optimum by matching a dual bound.
    for sign, scale, off in [(1, Fraction(2, 3), 1), (-1, Fraction(1, 2), Fraction(-1, 2))]:
        # C has diagonal 1/3 and off diagonal sign/6. M has off diagonal off.
        assert min(1 + 2 * off, 1 - off) >= 0
        a, b = Fraction(1, 3), Fraction(sign, 6)
        assert min(a + 2 * b, a - b) >= 0
        assert max(a + 2 * b, a - b) == scale
        assert 3 * a + 6 * b * off == 3 * scale
    print("Exact 9 (B, k, q) blocks, 4088 shifts, two dual triangle controls:", rows)


def finite_complex():
    for Q in (3, 15, 17, 35, 73, 101):
        sites = (0, 1, Q - 1)
        w = (0.5, 0.3, 0.2)
        # One full odd-grid aperture. Restore after an arbitrary phase ramp.
        coeff = [sum(p * exp(-2j*pi*((r*x) % Q)/Q) for x, p in zip(sites, w))
                 for r in range(Q)]
        g = [0] + [coeff[k % Q]/k if k % 16 else 0 for k in range(1, Q+1)]
        norm = sqrt(sum(abs(x)**2 for x in g))
        a = [x/norm for x in g]
        state = [x*exp(-2j*pi*2*k/Q) for k, x in enumerate(a)]
        recovered = [x*exp(2j*pi*2*k/Q) for k, x in enumerate(state)]
        assert abs(1/(Q*abs(recovered[Q])) - norm) < 1e-12
        for r in range(1, Q):
            k = r if r % 16 else Q-r
            val = (k/Q)*recovered[k]/recovered[Q]
            assert abs((val if k == r else val.conjugate()) - coeff[r]) < 1e-12
        # Each conditional ket against a phase-aligned matched Fourier basis.
        for j in (0, Q//2, Q-1):
            psi = [z*exp(-2j*pi*j*k/Q) for k, z in enumerate(a)]
            probs = []
            for h in range(Q):
                overlap = sum(((z/abs(z)).conjugate() if z else 1) *
                              exp(2j*pi*h*k/Q)*psi[k] for k, z in enumerate(a))
                probs.append(abs(overlap)**2 / Q)
            assert abs(sum(probs)-1) < 1e-11
            assert abs(Q*probs[j] - sum(map(abs, a))**2) < 1e-10
    print("Numerical only: 6 odd grids, 18 matched phase readouts")


if __name__ == "__main__":
    exact()
    finite_complex()
