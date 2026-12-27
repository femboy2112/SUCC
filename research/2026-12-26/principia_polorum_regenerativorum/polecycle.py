"""Selected −1 pole costs, exact cylinder packing and confined-period guards."""
from fractions import Fraction as F
from functools import lru_cache
import importlib.util
from pathlib import Path


spec = importlib.util.spec_from_file_location(
    "ppr_pcc", Path(__file__).resolve().parent.parent /
    "principia_couplationis_cyclotomicae/cyclotomic.py")
PCC = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PCC)


def positive(n):
    if type(n) is not int or n < 1:
        raise ValueError("positive integer required")
    return n


def cost(h):
    """First positive e with 2**e = 1 modulo 3**h."""
    return 2 * 3**(positive(h)-1)


@lru_cache(None)
def threshold(h):
    """VP-05 by monotone search past a=1,2. Exact comparisons."""
    M = cost(h)
    R = 1
    while 3**R <= ((1 << R)-1) << M:
        R += 1
    return M, R, 3**h << R


def _log4(u, depth):
    k = 0
    for i in range(depth):
        Q = 3**(i+2)
        k = next(j for j in range(k, k+3**(i+1), 3**i)
                 if pow(4, j, Q) == u % Q)
    return k


def phase_mark(x, depth):
    """One accelerated step. The pole digit is recovered at the OUTPUT."""
    positive(depth)
    if positive(x) % 2 != 1:
        raise ValueError("odd source")
    v = PCC.val(3*x+1, 2)
    y = (3*x+1) >> v
    base = 1 if y % 3 == 2 else 2
    k = (v-base)//2
    phi = _log4(3*x+1, depth)
    Q = 3**depth
    theta = -_log4((1 << base)*y, depth) % Q
    wrap, residue = divmod(k-phi, Q)
    assert residue == theta and y % 3
    assert ((k-theta) % 3 == 0) == (x % 3 == 0)
    anchor_exp = base+2*(theta % 3)
    anchor = ((y << anchor_exp)-1)//3
    assert anchor % 3 == 0 and 3*anchor+1 == y << anchor_exp
    return dict(x=x, y=y, v=v, base=base, winding=k, phi=phi,
                theta=theta, depth=depth, wrap=wrap, anchor=anchor,
                anchor_exp=anchor_exp)


def rewind(y):
    """Maximal inverse all-ones prefix. No arbitrary predecessor search."""
    if positive(y) % 2 != 1:
        raise ValueError("odd target")
    b = PCC.val(y+1, 3)
    z = ((y+1)//3**b << b)-1
    assert z > 0 and z % 2 == 1 and (z+1)*3**b == (y+1)*2**b
    return z, b


def pole_budget(x, count, h):
    """Exact selected map. Costs at every depth, fixed-h corridor indicator."""
    positive(count)
    M = cost(h)
    start = x
    rows = []
    K = E = toll = 0
    product = F(1)
    mark = (0, 0, 0)
    for _ in range(count):
        r = PCC.run(x)
        y, e = r["terminal"], r["e"]
        a, b, u = r["before"]
        z, bp = rewind(y)
        depth = min(a+b, bp)
        m = cost(depth) if depth else 1
        assert depth == min(a+b, r["h"]) and e % m == 0
        corridor = b >= h and bp >= h
        assert corridor == (b >= h and e % M == 0)
        q = 1 + F(2**e-1, 3**(a+b)*u)
        assert F(y+1, x+1) == F(3**a, 2**(a+e))*q
        assert 1 < q < F(y+1, y)
        product *= q
        K += a
        E += e
        toll += m
        cut = PCC.PC.seam(mark, r["mark"])
        mark = cut["total"]
        assert (K+E, K) == mark[:2]
        rows.append(dict(run=r, cut=cut, landing_depth=bp, charged_depth=depth,
                         toll=m, multiplier=e//m, corridor=corridor,
                         rewind=z, smaller=z < start, factor=q, cumulative=product))
        x = y
    assert product == F((x+1) << (K+E), (start+1)*3**K)
    assert E >= toll
    return dict(source=start, terminal=x, h=h, rows=rows, K=K, E=E, toll=toll,
                debt=2*K-3*E, ceiling=2*K-3*toll, correction=product)


def floor_log3(n):
    positive(n)
    lo, hi = 0, n.bit_length()
    while hi-lo > 1:
        mid = (lo+hi)//2
        if 3**mid <= n:
            lo = mid
        else:
            hi = mid
    return lo


def packing_cap(s, h):
    """Upper bound on sum 1/x for distinct eligible starts."""
    M, _, L = threshold(h)
    B = floor_log3(positive(s) << M)
    return (10+18*F(2)**(B-M))/L


def cylinder(a, h):
    """X=x+1 is in this class whenever the h corridor survives."""
    M = cost(h)
    positive(a)
    G = 3**h << (a+M)
    residue = (pow(3, -a-h, 1 << M)*3**h) << a
    return residue, G


def pack(xs, h):
    """Points need not be consecutive. Reject repeats or false eligibility."""
    xs = list(xs)
    M, R, L = threshold(h)
    if not xs or len(xs) != len(set(xs)):
        raise ValueError("nonempty distinct bank")
    rows = []
    for x in xs:
        r = PCC.run(x)
        a, b, _ = r["before"]
        if min(x, r["terminal"]) < L-1 or min(b, r["after"][1]) < h:
            raise ValueError("outside thresholded corridor")
        residue, gap = cylinder(a, h)
        high, low = divmod(x+1, gap)
        assert low == residue and r["e"] % M == 0
        minimum = F(3, 2)**(R-1-a) if a < R else 2**(a-R)
        assert x >= F(L, 2)*minimum
        rows.append(dict(run=r, high=high, low=low, spacing=gap))
    mass = sum(F(1, x) for x in xs)
    bound = packing_cap(len(xs), h)
    assert mass < bound
    return dict(rows=rows, mass=mass, bound=bound)


def _ln_bounds(d, bits):
    """Outward dyadic bounds for log((d+1)/(d-1)), using d>=3."""
    if d < 3:
        raise ValueError("series chart")
    scale = 1 << positive(bits)
    n, power, total = 0, d, 0
    while power < 3*scale:
        total += 2*scale//((2*n+1)*power)
        power *= d*d
        n += 1
    # Series tail <= 2/(power*(1-1/d**2)) < 1/scale.
    return F(total, scale), F(total+n+1, scale)


@lru_cache(None)
def slope(h, bits):
    M = cost(h)
    a, b = _ln_bounds(5, bits)
    c, d = _ln_bounds(3, bits)
    if not c:
        raise ValueError("insufficient precision")
    return a/(M*d), b/(M*c)


def lower_convergents(x):
    """Search aid only. Certificates do not depend on best approximation."""
    a, b = x.numerator, x.denominator
    p, r, q, t = 0, 1, 1, 0
    while b:
        k, rem = divmod(a, b)
        a, b = b, rem
        p, r = r, k*r+p
        q, t = t, k*t+q
        if F(r, t) <= x:
            yield F(r, t)


def guard_margin(h, Q, bits, lower, defects=0):
    """Positive margin suffices. Check only the supplied rational witness."""
    M, _, _ = threshold(h)
    positive(Q)
    lo, hi = slope(h, bits)
    if defects:
        lo, hi = M*lo, M*hi
    if type(lower) is not F or not 0 <= lower <= lo:
        raise ValueError("uncertified lower witness")
    smax = max(1, Q//M)
    err = 2*min(packing_cap(smax, h), permanent_cap(h))/M
    if defects:
        err = 2*defect_cap(h, defects)
    return F(1, lower.denominator) - Q*(hi-lower) - err


def cycle_guard(h, defects=0):
    """Search a lower-rational certificate, no enumeration of periods."""
    M, _, L = threshold(h)
    bits = 2*L.bit_length()+40
    lo, hi = slope(h, bits)
    if defects:
        lo, hi = M*lo, M*hi
    # Try dyadic caps. Smaller caps preserve the same successful witness.
    candidates = list(lower_convergents(lo))
    lo_q, hi_q, winner = -1, 2*L.bit_length()+1, None
    while hi_q-lo_q > 1:
        b = (hi_q+lo_q)//2
        Q = 1 << b
        w = max(candidates, key=lambda f: F(1, f.denominator) - Q*(hi-f))
        gap = guard_margin(h, Q, bits, w, defects)
        if gap > 0:
            lo_q, winner = b, dict(h=h, Q=Q, bits=bits, lower=w, margin=gap)
        else:
            hi_q = b
    return winner


def hostile(h, count, binary=5, ternary=4, spare=1):
    """Positive expanding shadows of a negative rational fixed return."""
    from math import gcd, lcm
    positive(count)
    positive(binary)
    positive(ternary)
    if gcd(positive(spare), 6) != 1:
        raise ValueError("supplementary modulus must be coprime to 6")

    def order(base):
        i = 1
        while pow(base, i, spare) != 1 % spare:
            i += 1
        return i

    e = lcm(cost(h), order(2))
    period = order(3*pow(2, -1, spare))
    a = 1 + ((2*e+period-1)//period)*period
    D = 3**a - 2**(a+e)
    C = 3**a - 2**a
    shadow = F(-C, D)
    b = PCC.val(2**e-1, 3)
    # Extra digits ensure constant complementary unit as well as x.
    aperture = (1 << binary)*3**ternary*spare
    modulus = (aperture*3**b) << (a+count*(a+e))
    x = (-C*pow(D, -1, modulus)) % modulus + modulus
    assert D > 0 and shadow < -1 and b >= h
    xs, units = [x], []
    for i in range(count+1):
        ai, bi, ui = PCC.factor(x+1)
        assert (ai, bi) == (a, b)
        units.append(ui)
        if i == count:
            break
        y, rem = divmod(3**(a+b)*ui-1, 1 << e)
        assert rem == 0 and y % 2 and y > x
        xs.append(y)
        x = y
    assert len(set(u % aperture for u in units)) == 1
    return dict(h=h, a=a, b=b, e=e, shadow=shadow, aperture=aperture,
                modulus=modulus, xs=xs, units=units, surplus=9*a-15*e)


def observer(x, count, h=1, depth=3):
    """Accelerated winding / exit surplus on distinct clocks. Supplied masks."""
    positive(depth)
    tape = pole_budget(x, count, h)
    src = PCC.RX.source_port(depth)
    modulus = 3**depth
    phases, terms = [], []
    for row in tape["rows"]:
        r = row["run"]
        a = r["before"][0]
        for _ in range(a):
            p = phase_mark(x, depth)
            phases.append(p)
            x = p["y"]
        assert x == r["terminal"]
        terms.append(5*r["credit"]-a)
    journal = PCC.CT.signed_journal(terms, depth)
    residue = PCC.CT.masked_ternary(src["R"], sum(terms), modulus)
    bound = sum(map(abs, terms))
    p2 = 1
    while p2*modulus <= 2*bound:
        p2 *= 2
    binary = sum(terms) % p2
    crt = binary+p2*((residue-binary)*pow(p2, -1, modulus) % modulus)
    recovered = (crt+bound) % (p2*modulus)-bound
    assert recovered == journal["value"] == sum(terms)
    assert residue == journal["residue"]
    channels = {}
    for label, values in dict(surplus=terms, wrap=[p["wrap"] for p in phases],
                               winding=[p["winding"] for p in phases]).items():
        mixed = PCC.CC.order(F(1, 2), F(1, 3), values)
        assert PCC.CC.order(F(-1, 2), F(1, 3), mixed) == values
        channels[label] = mixed
    return dict(tape=tape, phases=phases, gamma=channels, journal=journal,
                source_port=src, residue=residue, binary=binary, p2=p2,
                bound=bound, recovered=recovered)


def word_tail(k, M):
    """Sum_{j>=k} c_{j+1} 2^-j by exact rational generating function."""
    positive(k)
    if positive(M) < 2:
        raise ValueError("need nontrivial exit divisibility")
    z = 1 << M
    generating = F(4*(z-1), z-2)
    c, numerator = [1], 1
    for i in range(1, k+1):
        c.append(c[-1] + (1 if i < M else c[i-M]))
        numerator = 2*numerator + c[-1]
    return 2*(generating-F(numerator, 1 << k))


@lru_cache(None)
def permanent_cap(h):
    """Uniform for any set of distinct starts whose entire future is confined."""
    M, R, L = threshold(h)
    b = floor_log3(1 << M)
    k = (((L-1)*3**b) >> b).bit_length()-1
    return F(10, L)+word_tail(k, M)


def defect_word_tail(k, M, allowed):
    """Rational binary mass above shell k with <=allowed defective zero runs."""
    positive(k)
    if type(allowed) is not int or allowed < 0 or positive(M) < 2:
        raise ValueError("nonnegative defects and nontrivial modulus")
    prev = [0]*(k+1)
    for d in range(allowed+1):
        c = [1 if d == 0 else 0]
        window = 0
        for i in range(1, k+1):
            # Defect tile 0^r 1, 1 <= r < M. Full zero blocks are separate.
            if i >= 2:
                window += prev[i-2]
            if i > M:
                window -= prev[i-M-1]
            c.append(c[-1]+(c[i-M] if i >= M else int(d == 0))+window)
        if d == 0:
            totals = c[:]
        else:
            totals = [a+b for a, b in zip(totals, c)]
        prev = c
    z = 1 << M
    generating = F(4*(z-1)*(allowed+1), z-2)
    return 2*(generating-F(sum(v << (k-j) for j, v in enumerate(totals)), 1 << k))


@lru_cache(None)
def defect_cap(h, defects):
    """Cycle with at least one clean exit and at most defects exceptions."""
    M = cost(h)
    positive(defects)
    n = int((M-1)/(F(8, 5)**(defects+1)-1))
    if n < 2:
        raise ValueError("height lower bound too small")
    L = 1 << n
    b = floor_log3(1 << M)
    k = (((L-1)*3**b) >> b).bit_length()-1
    return F(10+defects, L)+defect_word_tail(k, M, 2*defects)
