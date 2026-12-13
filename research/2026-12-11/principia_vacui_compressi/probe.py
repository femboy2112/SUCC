"""PRINCIPIA VACUI COMPRESSI — focused probe (stdlib).  python probe.py -> receipt.json"""
import json, os, sys
from fractions import Fraction
from math import comb, exp, pi as PI_FLOAT

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vacui_core as c

COUNT = {}
def ok(s, cond, msg=""):
    if not cond:
        raise AssertionError(f"[{s}] {msg}")
    COUNT[s] = COUNT.get(s, 0) + 1

def main():
    out = {}
    lo_pi, hi_pi = c.pi_enclosure()
    # A: ladder data are rational; they are the return probabilities of the fair binary walk
    for n in range(0, 400):
        ok("A_ladder", c.fock_origin_ratio(n) == Fraction(comb(2 * n, n), 4**n), "|psi_2n(0)|^2/|psi_0(0)|^2 = C(2n,n)/4^n")
    # B: the fellowship computes pi from the vacuum with a certified enclosure
    widths = {}
    for n in (1, 2, 5, 10, 100, 1000, 5000):
        lo, hi = c.wallis_enclosure(n)
        ok("B_wallis", lo < lo_pi and hi_pi < hi, "2 W_n < pi < 2 W_n (2n+1)/(2n)")
        widths[str(n)] = float(hi - lo)
    out["Wallis enclosure width (n: hi - lo)"] = widths
    # C: digit shift = squeeze; exact energy bookkeeping
    for b in (Fraction(2), Fraction(3), Fraction(10), Fraction(16), Fraction(3, 2)):
        ch, sh = (b + 1 / b) / 2, (b - 1 / b) / 2
        ok("C_squeeze", ch * ch - sh * sh == 1, "Bogoliubov: cosh^2 - sinh^2 = 1")
        for n in range(0, 12):
            N, E = c.squeeze_number(b, n), c.squeeze_energy(b, n)
            ok("C_squeeze", E == N + Fraction(1, 2), "E = <N> + 1/2")
            ok("C_squeeze", b ** (2 * n) == 4 * E - b ** (-2 * n), "b^2n = 4 E_n - b^-2n")
    # D (FLOAT): Poisson/theta identity for the wrapped packet; Fourier defect; the vacuum forgets its centre
    for sigma in (0.25, 0.5, 2**-0.5, 1.3):
        for mu in (0.0, 0.123, PI_FLOAT):
            for x in (0.0, 0.31, 0.77):
                a, f = c.wrapped_density_images(x, mu, sigma), c.wrapped_density_fourier(x, mu, sigma)
                ok("D_float", abs(a - f) < 1e-10, "FLOAT: images = Fourier series")
    forget = {}
    for b, n in ((2, 0), (2, 1), (10, 0), (16, 0)):
        sigma = b**n * 2**-0.5
        grid = [(i + 0.5) / 4000 for i in range(4000)]
        tv_unif = sum(abs(c.wrapped_density_fourier(x, b**n * PI_FLOAT, sigma) - 1) for x in grid) / 8000
        tv_pair = sum(abs(c.wrapped_density_fourier(x, b**n * PI_FLOAT, sigma)
                          - c.wrapped_density_fourier(x, b**n * 22 / 7, sigma)) for x in grid) / 8000
        bound = exp(-PI_FLOAT**2 * b ** (2 * n))
        ok("D_float", tv_unif <= bound * 1.0001 + 1e-13 and tv_pair <= 2 * bound * 1.0001 + 1e-13, "FLOAT: TV bounds")
        forget[f"b={b},n={n}"] = [tv_unif, tv_pair, bound]
    out["FLOAT (TV to uniform, TV between centres pi and 22/7, bound e^(-pi^2 b^2n))"] = forget
    receipt = {"packet": "PRINCIPIA VACUI COMPRESSI", "base": "main 129234acb83f00ba3f25647b67b89bcedcc143a2",
               "sections": out, "assertions": COUNT, "assertions_total": sum(COUNT.values())}
    json.dump(receipt, open(os.path.join(HERE, "receipt.json"), "w"), indent=1)
    print(json.dumps({"assertions": COUNT, "total": receipt["assertions_total"]}))
    print(json.dumps(out)[:900])

if __name__ == "__main__":
    main()
