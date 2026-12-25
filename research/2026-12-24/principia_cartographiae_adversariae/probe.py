"""Exact, dependency-free controls for the declared persistent-touch cube.

The geometry simulator and the row-clock combinatorial recurrence are
different implementations. Sticker identities are synthetic test signals,
not evidence that equal-colour physical stickers are distinguishable.
"""
from collections import Counter
from functools import lru_cache
from fractions import Fraction
from itertools import product
import json
from random import Random


@lru_cache(None)
def sites(n):
    return tuple((p, u) for p in product(range(n), repeat=3)
                 for axis in range(3) for sign in (-1, 1)
                 if p[axis] == (n-1 if sign == 1 else 0)
                 for u in [tuple(sign if k == axis else 0 for k in range(3))])


def front(n):
    return tuple(s for s in sites(n) if s[1] == (0, 0, 1))


@lru_cache(None)
def permutation(n, axis, layer, sign=1):
    """Active right-handed quarter turn, positions AND outward normals."""
    if axis not in range(3) or layer not in range(n) or sign not in (-1, 1):
        raise ValueError("illegal slice")
    a, b = (axis+1) % 3, (axis+2) % 3
    out = {}
    for p, u in sites(n):
        q, v = list(p), list(u)
        if p[axis] == layer:
            if sign == 1:
                q[a], q[b] = n-1-p[b], p[a]
                v[a], v[b] = -u[b], u[a]
            else:
                q[a], q[b] = p[b], n-1-p[a]
                v[a], v[b] = u[b], -u[a]
        out[p, u] = tuple(q), tuple(v)
    assert set(out) == set(out.values())
    return out


class Cube:
    """Carrier oracle. Only read() and addressed turn() are exposed to scan."""
    def __init__(self, n, scramble=(), forget=False, colours=False):
        self.n = n
        self.signal = {s: s[1] if colours else s for s in sites(n)}
        for a, i, d in scramble:
            self.signal = {t: self.signal[s] for s, t in permutation(n,a,i,d).items()}
        # Independent origin labels for touch provenance (not readout values).
        self.origin = {s: s for s in sites(n)}
        self.touched = set()
        self.forget = forget
        self.actions = []

    def read(self):
        return {(s[0][0], s[0][1]): self.signal[s] for s in front(self.n)
                if self.origin[s] in self.touched}

    def turn(self, axis, layer, sign=1, *, blind=False):
        if axis not in (0,1):
            raise ValueError("only rows and columns")
        visible = self.read()
        if not blind:
            marked = {xy[axis] for xy in visible}
            if not any(abs(i-layer) <= 1 for i in marked):
                raise ValueError("unaddressable from current visible chart")
        if self.forget:
            self.touched.clear()
        self.touched.update(self.origin[s] for s in front(self.n) if s[0][axis] == layer)
        p = permutation(self.n, axis, layer, sign)
        self.origin = {t: self.origin[s] for s,t in p.items()}
        self.signal = {t: self.signal[s] for s,t in p.items()}
        self.actions.append((axis,layer,sign))


def blind_counts(n):
    """Number of blind index histories at each length, independent of geometry."""
    states = {(0,)*n: 1}
    totals = [1]
    for _ in range(3*n+1):
        nxt = Counter()
        for counts, mult in states.items():
            for i in range(n):
                if counts[i] < 3:
                    c = list(counts)
                    c[i] += 1
                    nxt[tuple(c)] += mult
        states = nxt
        totals.append(sum(states.values()))
    return totals


def scan(read, turn):
    """Observer only: starts with one full row, infers n from the readout.

    Coordinates in the report are positions of visible cells in the front
    plane; no invisible values and no hidden permutation or size are used.
    Records a pulled-back signal at each anchor-time position.
    """
    initial = read()
    if not initial:
        raise ValueError("no anchor")
    n = len({x for x,y in initial})
    ys = {y for x,y in initial}
    if len(ys) != 1 or n < 2 or set(x for x,y in initial) != set(range(n)):
        raise ValueError("requires first full row and calibrated grid")
    # The known geometric permutation of anchor-position labels.
    chart = {s: s for s in sites(n)}
    recovered = {}
    count = 0

    def collect():
        for (x,y), value in read().items():
            s = chart[((x,y,n-1),(0,0,1))]
            if s in recovered:
                assert recovered[s] == value
            recovered[s] = value

    def step(axis, layer, sign=1):
        nonlocal chart, count
        turn(axis, layer, sign)
        p = permutation(n, axis, layer, sign)
        chart = {t: chart[s] for s,t in p.items()}
        count += 1
        collect()

    collect()
    # Acquire the whole front while preserving all but one of the anchor row.
    for x in range(n):
        step(0,x,1)
        step(0,x,-1)
    assert len(read()) == n*n
    # Two cycles each: first visits mark, second visits read; all cycles close.
    for axis in (1,0):
        for layer in range(n):
            for _ in range(8):
                step(axis,layer)
    assert all(s == t for s,t in chart.items())
    assert set(recovered) == set(sites(n))
    return recovered, count


def delayed_word(n):
    return [i for i in range(n) for _ in range(3)] + [n-1]


def fresh_interior(n, requests):
    # Stronger adversary: fresh interior slices across a mixed-axis prefix.
    c = Cube(n)
    next_layer = [1,1]
    for axis,sign in requests:
        i = next_layer[axis]
        next_layer[axis] += 1
        assert 0 < i < n-1
        c.turn(axis,i,sign,blind=True)
        assert not c.read()
    return len(c.actions)


def native_label(t, a, b):
    """TP-02 native CRT clock, implemented with the literal four poles.

    Returns the pair rather than applying the equivalent CRT isomorphism.
    2-adic arithmetic uses the combined odd-denominator expression.
    """
    A = 2**a
    total = 0
    for j in range((a+3)//4):
        u = t-j
        g = 15*(Fraction(4,8*u-7)-Fraction(1,8*u-3)
                -Fraction(3*u-1,(2*u-1)*(4*u-1)))
        total += 16**j*g.numerator*pow(g.denominator,-1,A)
    return total % A, t % b


def native_receipt(a,b):
    """Declared mark-on-visit gate; authentic reference labels, not phase data."""
    R = 2**a*b
    labels = [native_label(t,a,b) for t in range(R)]
    assert len(set(labels)) == R
    assert native_label(0,a,b) == (0,0)
    # Compare the power series with the literal zero-origin recurrence.
    U = Fraction(0)
    for t in range(1,R+1):
        U = 16*U+Fraction(4,8*t-7)-Fraction(2,8*t-4)-Fraction(1,8*t-3)-Fraction(1,8*t-2)
        v = 15*U
        assert native_label(t,a,b)[0] == v.numerator*pow(v.denominator,-1,2**a) % 2**a
    for offset in range(R):
        touched, reports = set(), []
        for k in range(2*R+1):
            l = native_label(offset+k,a,b)
            reports.append(l if l in touched else None)
            touched.add(l)
        assert reports[:R] == [None]*R
        assert reports[R] == labels[offset]
        assert len(set(reports[R:2*R])) == R
        assert reports[2*R] == reports[R]
        assert labels.index(reports[R]) == offset
    return {"a":a,"b":b,"R":R,"offsets_checked":R,"first_report_visit":R+1,
            "complete_gate_visit":2*R,"size_from_repeat_visit":2*R+1}


def source_cuts(k, stop):
    """GI-05 cuts using literal four-pole rationals, no floating logs."""
    b, m = 16, 16**k-1
    def eligible(j,J):
        t=J+1
        r=Fraction(4,8*t-7)-Fraction(2,8*t-4)-Fraction(1,8*t-3)-Fraction(1,8*t-2)
        return m*Fraction(b)**(j-J)*r >= b-1
    D=0
    cuts=[]
    for j in range(stop+1):
        assert eligible(j,D)
        while eligible(j,D+1):
            D+=1
        cuts.append(D)
    return cuts


def plateau_receipt(k, stop, j0, h0):
    ds=source_cuts(k,stop)
    assert ds[j0]>=2 and 4*ds[j0]>=h0
    assert all(b-a in (0,1) for a,b in zip(ds,ds[1:]))
    p0=j0-ds[j0]
    first=None
    plateaus=[]
    L0=4*ds[j0]-h0
    for j in range(j0,stop+1):
        L=L0+4*(j-j0)
        h=4*ds[j]-L
        assert h==h0-4*(j-ds[j]-p0)
        if j>j0 and ds[j]==ds[j-1]:
            plateaus.append(j)
        if h<=0 and first is None:
            first=j
    assert first is not None
    assert first==next(j for j in range(j0,stop+1)
                       if j-ds[j]-p0>=max(0,(h0+3)//4))
    return {"k":k,"start":j0,"end":stop,"initial_debt":h0,
            "first_full_rank":first,"plateaus":plateaus,
            "final_debt":h0-4*(stop-ds[stop]-p0)}


def run():
    rows = []
    for n in range(2,8):
        rng = Random(1000+n)
        scramble = [(rng.randrange(3),rng.randrange(n),rng.choice((-1,1)))
                    for _ in range(31)]
        c = Cube(n,scramble)
        word = delayed_word(n)
        for i in word[:-1]:
            c.turn(1,i,blind=True)
            assert not c.read()
        c.turn(1,word[-1],blind=True)
        assert len(c.read()) == n
        anchor = dict(c.signal)
        marks_anchor = len(c.touched)
        recovered, steps = scan(c.read,c.turn)
        assert recovered == anchor == c.signal
        assert len(c.touched) == 6*n*n
        rows.append(dict(n=n, blind_moves=len(word), scan_moves=steps,
                         facelets=len(recovered), anchor_marks=marks_anchor,
                         final_marks=len(c.touched)))
    counts = {str(n): blind_counts(n) for n in range(2,7)}
    # Every mixed-axis/sign policy word of length N-2 for small N.
    mixed = []
    for n in range(3,7):
        requests = list(product(range(2),(-1,1)))
        count = 0
        for word in product(requests,repeat=n-2):
            assert fresh_interior(n,word) == n-2
            count += 1
        mixed.append({"n":n,"blank_prefix":n-2,"request_words":count})
    # Nonpersistent touch is a falsifying mutation.
    bad = Cube(3,forget=True)
    for _ in range(32):
        bad.turn(1,0,blind=True)
        assert not bad.read()
    # Same complete current carrier and mask, distinct actual blind order.
    w1,w2 = (0,0,0,1,1,0), (1,0,1,0,0,0)
    c1,c2 = Cube(2,colours=True),Cube(2,colours=True)
    transcripts = []
    for c,w in [(c1,w1),(c2,w2)]:
        prefix = []
        for a in w:
            c.turn(1,a,blind=True)
            prefix.append(c.read())
        transcripts.append(prefix)
    assert transcripts[0] == transcripts[1]
    assert c1.signal == c2.signal and c1.origin == c2.origin and c1.touched == c2.touched
    assert w1 != w2
    return {"scope":"finite exact controls; no asymptotic or physical claim",
            "geometry":rows,"blind_history_counts":counts,"mixed_axis_fresh_interior":mixed,
            "native_reference_gate":[native_receipt(a,b) for a,b in [(0,3),(2,1),(3,5),(4,3),(5,3)]],
            "native_plateau_payment":[plateau_receipt(k,512,16,h) for k in (1,2,3) for h in (4,8)],
            "forgetting_mutation_blind_steps":32,
            "history_alias":{"w1":w1,"w2":w2,"same_report":True,
                             "same_current_carrier_and_mask":True}}


if __name__ == "__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
