"""One replayable causal ledger and a finite positive-cycle separator."""
from fractions import Fraction as F
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, HERE.parent / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


R = load("reserve_I", "principia_coercivitatis_regenerativae/reserve.py")
M = load("merger_II", "principia_mergeris_causalis/merger.py")
V = load("poles_III", "principia_polorum_regenerativorum/polecycle.py")
C = R.PCC
ES = C.I.E
PINS = ("e223326a6472a3c70cad5e6adff892ac85732fbf",
        "efebe51f9a4cb58ae396e6405cef41bbb9835252",
        "3dd866d8e14b20325f1c55c8331c963f1a07f816")


def crt(terms, src, depth):
    """Actual masked odd turns. Complementary bits use the supplied integers."""
    b = sum(map(abs, terms))
    binary = 1
    moduli = [3**depth, 5]
    if any(src["D"] % m for m in moduli):
        raise ValueError("unborn prime aperture")
    while binary*moduli[0]*moduli[1] <= 2*b:
        binary *= 2
    z = sum(terms) % binary
    product = binary
    pieces = []
    for m in moduli:
        turns = [C.CC.masked_report(src["R"], t, m) for t in terms]
        low = sum(turns, F())*m % m
        if low.denominator != 1:
            raise ArithmeticError("nonintegral mask")
        step = (int(low)-z)*pow(product, -1, m) % m
        z += step*product
        product *= m
        pieces.append(dict(modulus=m, turns=turns, low=low, digit=step))
    signed = C.CC.signed_decode(z, product, b)
    assert signed == sum(terms)
    return dict(terms=terms, bound=b, binary=binary, binary_terms=[divmod(t,binary) for t in terms],
                primes=pieces, product=product, lifted=signed,
                ternary=C.CT.signed_journal(terms,depth))


def rectangles(x, labels):
    """PP births, both high quotients and exact anchor phases, one odd step at a time."""
    source = (x-1)//2
    p = h = 1
    u = w = c = 0
    q = source
    rows = []
    for a in labels:
        y, v = M.step(x)
        if v != a:
            raise ValueError("illegal letter")
        q1, k = divmod(q, 1 << a)
        s, d = divmod(w+h*k, 1 << a)
        new = 3*s+(2 if a%2 else 0)
        assert 6*d+4 == (1 << a)*(5 if a%2 else 1)
        c, u, p, h = 3*c+p, u+p*k, p << a, 3*h
        assert p*q1+u == source and 2*(h*q1+new)+1 == y
        phase = V.phase_mark(x, 2)
        assert phase["y"] == y
        rows.append(dict(q_before=q, q=q1, k=k, h_c=s, low=d, W_change=new-w,
                         P=p, H=h, U=u, W=new, C=c, phase=phase))
        x, w, q = y, new, q1
    return rows


def ledger(sources, terminal=None, lag=None, depth=2):
    """A merger search is opt-in by explicit nonnegative lag. Never sew across a false cut."""
    if type(depth) is not int or depth not in (1,2,3,4):
        raise ValueError("supported born depths 1..4")
    if lag is not None and (type(lag) is not int or lag < 0):
        raise ValueError("nonnegative lag")
    tape = C.sew(sources,terminal)
    src = C.RX.source_port(max(2,depth))
    if src["D"] % 5:
        raise ValueError("unborn 5 port")
    x0 = tape["source"]
    labels, rows, scores, charges = (), [], [], []
    cumulative = (0,0,0)
    reliable = True
    for item in tape["rows"]:
        run = item["run"]
        a, b, u = run["before"]
        x, y = run["source"], run["terminal"]
        v = (1,)*(a-1)+(run["e"]+1,)
        assert M.replay(x,v) == y and M.mark(v)[2] == run["mark"][2]
        raw = rectangles(x,v)
        cut = C.PC.seam(cumulative,run["mark"])
        cumulative = cut["total"]
        assert cumulative == item["mark"]
        A,K,carry = cumulative
        labels += v
        scores.append(5*run["credit"]-a)
        start, end = R.local(x), R.local(y)
        charges.append(scores[-1]-start["reserve"]+end["reserve"])
        assert 5*item["debt"]-K == (sum(scores)+10*(R.v2(x0+1)
                                   -R.v2(item["target"]+1)+item["rank_gap"]))
        reliable = reliable and item["delta"] == 0
        joint = None
        if reliable:
            p,h,c,U,W = M.mark(labels)
            q = (x0-1)//(2*p)
            assert (p,h,c) == (2**A,3**K,carry)
            assert y == 2*(h*q+W)+1 and x0 == 2*(p*q+U)+1
            assert sum(charges) == sum(scores)-R.local(x0)["reserve"]+end["reserve"]
            delta = (p-h)*x0-c
            assert delta == p*(x0-y)
            minimum = max(0,(W-U)//(p-h)+1) if p>h else None
            merger = None if lag is None else M.witness(x0,labels,lag)
            rho = F(p*y,h*x0)
            # Exponentiated SA-8 Q, including the raw ending rank. This algebra
            # holds on all clean paths. Nonnegativity uses the stated hypotheses.
            q_power = F(9*h,8*p)**15 * 2**(10*end["a"])
            assert q_power == (F(9*y,8*x0)/rho)**15 * 2**(10*end["a"])
            q_initial = F(9,8)**15 * 2**(10*R.v2(x0+1))
            assert F(2)**sum(scores) == (F(2**24,3**15)**K)*q_power/q_initial
            joint = dict(P=p,H=h,C=c,U=U,W=W,q=q,labels=labels,
                         rho=rho, Q_power=q_power, gate_9_8=8*p>=9*h,
                         margin=delta, q_min=minimum, direct=y<x0, merger=merger,
                         normalized=F(p*(y-1),4**K), signed=F(x0-y,x0+y))
        # Gaussian/Eisenstein unit ratio (-omega^2)^K/(-i)^A = zeta^(2K+3A).
        wind, phase = divmod(2*K+3*A,12)
        pole_depth = min(a+b,run["after"][1])
        toll = V.cost(pole_depth) if pole_depth else 1
        assert run["e"] % toll == 0
        rows.append(dict(local=raw, before=start, after=end, cut=cut, joint=joint,
                         phase=phase, winding=wind, unit=C.power(C.Z,phase),
                         toll=toll, multiplier=run["e"]//toll,
                         rewind=V.rewind(y), score=scores[-1], reset=charges[-1],
                         current_crt=crt(item["terms"],src,depth),
                         surplus_crt=crt(scores[:],src,depth)))
    shape, discount = F(1,2), F(1,3)
    # Native denominator mixer and receiver on a declared raw surplus comparator.
    chart = C.I.source_chart(3,len(rows))
    flat = [F(0)]*4 + [F(v) for w,r in zip(scores,charges) for v in (w,r,0,0)]
    native = C.RX.order_raised(chart,flat,shape,discount)
    recovered = C.RX.order_raised(chart,native["output"],-shape,discount)
    assert recovered["output"] == flat
    for idx, seq in enumerate((scores,charges)):
        assert tuple(native["output"][idx::4]) == ES.gamma(shape,discount,[0]+seq)
    atoms = ES.prefix_journal(len(rows))
    assert sum(ES.validate_lane(t) for t in atoms) == ES.resolvent(ES.prefix_atoms(len(rows)))
    return dict(pins=PINS, source=x0, supplied=tape, lag=lag, depth=depth, rows=rows,
                emission=atoms, port=src, gamma=native, gamma_inverse=recovered,
                anchor=C.RX.reciprocal_anchor(native["g"]),
                current_gamma=C.gamma_journal(tape,shape,discount),
                faithful=tape["faithful"])


def verify(record):
    s = record["supplied"]
    xs = [item["run"]["source"] for item in s["rows"]]
    return record == ledger(xs,s["terminal"],record["lag"],record["depth"])


def cycle(edges):
    """Bellman iteration with an explicit positive closed subpath on failure."""
    vertices = {u for src,dst,*_ in edges for u in (src,dst)}
    best = {v:(0,()) for v in vertices}
    for _ in vertices:
        old = best.copy()
        for i,(u,v,w,_,_) in enumerate(edges):
            if old[v][0]+w > best[u][0]:
                best[u] = old[v][0]+w,(i,)+old[v][1]
        if best == old:
            return None,{v:r[0] for v,r in best.items()}
    for u in vertices:
        if best[u][0] <= old[u][0]:
            continue
        path = best[u][1]
        seen = {u:0}
        for k,i in enumerate(path,1):
            v = edges[i][1]
            if v in seen:
                cut = [edges[j] for j in path[seen[v]:k]]
                assert sum(e[2] for e in cut)>0
                return cut,None
            seen[v] = k
    return None,{}


def refine(bank):
    """Exact t and a learned set of binary digits of the rank."""
    runs = [C.run(x) for x in sorted(set(bank))]
    mask, rounds = 0, []

    def vertex(x):
        a = R.v2(x+1)
        return (x+1)>>a, a&mask

    while True:
        edges = [(vertex(r["source"]), vertex(r["terminal"]),
                  5*r["credit"]-r["before"][0], r["source"], r["terminal"])
                 for r in runs]
        bad, H = cycle(edges)
        if bad is None:
            assert all(H[u]-H[v] >= w for u,v,w,_,_ in edges)
            return dict(verdict="finite_potential", rounds=rounds, mask=mask,
                        potential=sorted(H.items()), edges=edges)
        xs = [e[3] for e in bad]
        tape = C.sew(xs,xs[0])
        row = dict(edges=bad, tape=tape, mask=mask)
        rounds.append(row)
        if tape["faithful"]:
            return dict(verdict="authentic_positive_cycle", rounds=rounds, mask=mask)
        differences = [R.v2(z["target"]+1)^z["run"]["after"][0]
                       for z in tape["rows"] if z["delta"]]
        bit = min(v & -v for v in differences)
        assert bit and not bit&mask
        row["bit"] = bit
        mask |= bit
