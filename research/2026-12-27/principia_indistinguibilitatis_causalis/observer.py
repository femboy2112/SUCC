"""Exact observer quotients of the retained-carry Newton deck.

Probabilities here are normalized Haar cylinder masses or explicitly finite
source populations, never a randomness assumption about a fixed trajectory.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec
import sys

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("causal_indist_newton",
    HERE.parent / "principia_refinementis_newtonianae/refinement.py")
N = module_from_spec(spec)
sys.modules[spec.name] = N
spec.loader.exec_module(N)
D, R = N.D, N.R


def native_cell(deck):
    """Residue of initial q=(u0-sigma)/6; exact relative Haar mass."""
    sigma = deck["initial"]
    assert (deck["U"]-sigma) % 6 == deck["M"] % 6 == 0
    v, m = (deck["U"]-sigma)//6, deck["M"]//6
    assert 0 <= v < m
    assert m == 2**deck["V"] * 3**(deck["H"]-1)
    return v, m


def native_history(h, depth, verify=False):
    """Compile the unique actual prefix, through Newton, without dropping C."""
    if type(depth) is not int or depth < 0:
        raise ValueError("nonnegative horizon")
    r = R.rail(h)
    if r["c"]:
        raise ValueError("canonical head required")
    f = D.cylinder(r["L"], r["u"]%6, ())
    out = [f]
    x = h
    for _ in range(depth):
        e = R.transition(x)
        row = N.refine(f, e["r"], e["a_next"])
        if row["record"]:
            g = e["c_next"]-row["E"]
            child = N.lift_record(f, row, g, e["u_next"]%6)["child"]
        else:
            child = row["child"]
        v, m = native_cell(child)
        v0, m0 = native_cell(f)
        assert m % m0 == 0 and v % m0 == v0
        q, rem = divmod(r["u"]-child["U"], child["M"])
        assert not rem and q >= 0
        assert child["unit_offset"]+child["unit_slope"]*q == e["u_next"]
        assert child["P"]*e["u_next"] == child["Q"]*r["u"]+child["C"]
        f, x = child, e["h_next"]
        out.append(f)
    if verify:
        replay = D.replay(f, (r["u"]-f["U"])//f["M"])
        assert replay["end"] == R.rail(x)["u"]
        g = D.gamma_marks(f)
        assert not depth or g["filtered"][-1] == f["C"]
    return out


def source_modulus(b, c):
    if any(type(x) is not int or x < 0 for x in (b, c)):
        raise ValueError("nonnegative prime depths")
    return 2**b * 3**c


def compatible(deck, z, b, c):
    """The exact pullback incidence between source and chronological ports."""
    v, m = native_cell(deck)
    d = source_modulus(b, c)
    if type(z) is not int or not 0 <= z < d:
        raise ValueError("canonical source residue")
    return (z-v) % gcd(d, m) == 0


def conditional_residue(deck, z, b, c):
    d = source_modulus(b, c)
    _, m = native_cell(deck)
    g = gcd(d, m)
    return F(g,d) if compatible(deck,z,b,c) else F(0)


def conditional_tv(deck,b,c):
    """TV of source port conditional on W vs its independent uniform law."""
    _, m = native_cell(deck)
    return 1-F(1,gcd(m,source_modulus(b,c)))


def cell_likelihood(deck, q):
    """Full-mark conditional likelihood ratio relative to unconditioned Haar."""
    if type(q) is not int or q < 0:
        raise ValueError("nonnegative initial quotient")
    v, m = native_cell(deck)
    return m if q % m == v else 0


def next_pair_mass(deck, r, a):
    """Exact reference pair mass; check native inverse child modulus."""
    row = N.refine(deck,r,a)
    assert row["M"] == deck["M"]*2**(r+a)
    return F(deck["M"],row["M"])


def finite_law(L, sigma, quotients, depth, verify=False):
    """Exact TV of marked-history law of a finite uniform source set vs Haar.

    All positive sources in one initial stratum; all future heights allowed.
    Returns every horizon, including the unobserved word at 0.
    """
    qs = tuple(quotients)
    if (type(L) is not int or L < 1 or sigma not in (1,5) or
        type(depth) is not int or depth < 0 or not qs or
        len(set(qs)) != len(qs) or any(type(q) is not int or q < 0 for q in qs)):
        raise ValueError("finite distinct nonnegative quotients and valid stratum")
    K = len(qs)
    cells = [Counter() for _ in range(depth+1)]
    words = [{} for _ in cells]
    for q in qs:
        hist = native_history((sigma+6*q)*2**L-1,depth,verify)
        for i,f in enumerate(hist):
            key = f["marks"]
            v,m = native_cell(f)
            assert q % m == v
            if key in words[i]:
                assert words[i][key] == (v,m)
            words[i][key] = v,m
            cells[i][key] += 1
    out = []
    for i,(cnt,ws) in enumerate(zip(cells,words)):
        assert sum(cnt.values()) == K
        mass = sum((F(1,ws[w][1]) for w in cnt),F(0))
        overlap = sum((min(F(n,K),F(1,ws[w][1])) for w,n in cnt.items()),F(0))
        tv = 1-overlap
        lower = max(F(0),1-F(K,4**i))
        assert 0 <= mass <= 1 and tv >= 1-mass >= lower
        if out:
            assert tv >= out[-1]["tv"]
        out.append(dict(depth=i,sources=K,words=len(cnt),support_mass=mass,
                        tv=tv,lower=lower))
    return out


def carry_ceiling(product):
    """Smallest integer b>=0 with (3/2)^b >= positive exact carry product."""
    if product < 1:
        raise ValueError("carry product must be >=1")
    B = 0
    power = F(1)
    while power < product:
        B += 1
        power *= F(3,2)
    return B


def tail_witness(h, depth, cut, numerator=17, denominator=10):
    """Exact finite expansion-tail inequality, conditional on endpoint >= h.

    numerator/denominator <= log(2)/log(3/2), certified by integer powers.
    Unbounded visits are not clipped; only the observable rank statistics are.
    """
    if (type(depth) is not int or depth < 1 or type(cut) is not int or cut < 1 or
        type(numerator) is not int or type(denominator) is not int or
        min(numerator,denominator) < 1 or
        3**numerator > 2**(numerator+denominator)):
        raise ValueError("positive depth/cut and certified rational slope")
    v = R.rail(h)
    if v["c"]:
        raise ValueError("canonical head required")
    x=h; A=RR=Am=Rm=S=0; product=F(1)
    for _ in range(depth):
        e=R.transition(x)
        A+=e["a_next"]; RR+=e["r"]
        Am+=min(cut,e["a_next"]); Rm+=min(cut,e["r"])
        S+=e["w"]
        product*=F(e["y"]+1,e["y"]+F(1,2**e["r"]))
        x=e["h_next"]
    assert S == A+v["L"]-R.rail(x)["L"]
    assert F(x+1,h+1) == F(3,2)**S * F(1,2**RR)*product
    B=carry_ceiling(product)
    survives=x>=h
    rhs=numerator*Rm-denominator*(Am+v["L"]+B)
    if survives:
        assert denominator*(A-Am)>=rhs
    return dict(h=h,depth=depth,cut=cut,end=x,endpoint_non_descent=survives,
        A=A,R=RR,A_clipped=Am,R_clipped=Rm,tail=A-Am,carry_product=product,
        carry_ceiling=B,slope=F(numerator,denominator),required_tail=max(0,F(rhs,denominator)),
        clipped_geometric_mean=2*(1-F(1,2**cut)))
