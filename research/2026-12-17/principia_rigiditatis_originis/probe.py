"""Exact origin passport and frame-covariant signed current certificates."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json

spec = importlib.util.spec_from_file_location(
    "af", Path(__file__).resolve().parent.parent /
    "principia_rigiditatis_antifocalis/probe.py")
af = importlib.util.module_from_spec(spec)
spec.loader.exec_module(af)
rw, cr = af.rw, af.cr


def signed_addresses(rows):
    N, M = [r[0] for r in rows], [r[1] for r in rows]
    assert len(set(N)) == len(N) and len(set(M)) == len(M)
    c = Counter(M)
    c.subtract(N)
    return {n: k for n, k in c.items() if k}


def prefix(at, length, stop):
    """Fractional driver digits, certified from the positive Green tail.
    at must obey the literal recurrence from the sampled clock onward.
    """
    for j in range(length + 1, stop + 1):
        low = at(j) * F(16)**(length + 1 - j)
        high = low + cr.force(j+1)/15 * F(16)**(length + 1 - j)
        if low//1 == high//1:
            return int(low//1) % 16**length, j
    raise ValueError("prefix unresolved; extend the authenticated chronology")


def word_at(code, length, n, m):
    assert 1 <= n <= n+m-1 <= length
    return code // 16**(length-(n+m-1)) % 16**m


def histograms(rows, code, length, m):
    return tuple(Counter(word_at(code, length, r[k], m) for r in rows)
                 for k in (0, 1))


def block_score(rows, code, length, m):
    c = signed_addresses(rows)
    b = len(rows)
    return sum((k*rw.p(F(word_at(code, length, n, m), 16**m))
                for n, k in c.items()), F()) / b


def certificate(rows, at, code, length, m):
    B = len(rows)
    c = signed_addresses(rows)
    work = sum((k*rw.p(at(n)) for n, k in c.items()), F()) / B
    block = block_score(rows, code, length, m)
    hist = histograms(rows, code, length, m)
    tv = F(sum(abs(hist[1][x]-hist[0][x])
               for x in hist[0].keys() | hist[1].keys()), 2*B)
    radius = 46*sum((abs(k)*(F(1, 16**m)+F(1, 40*n*n))
                     for n, k in c.items()), F())/B
    assert abs(work-block) <= radius
    assert abs(block) <= F(27, 7)*tv
    return work, block, radius, tv


def ports(phases, signs, v):
    """Group-algebra polynomial for |F_v|^2, split by marked records."""
    assert len(phases) == len(signs) and phases
    c = Counter()
    for q, s in zip(phases, signs):
        c[q % 1] += s
    L = len(phases)
    co, off = Counter(), Counter()
    for q, s in c.items():
        for r, t in c.items():
            z = v*(q-r) % 1
            co[z] += s*t
            if q != r:
                off[z] += s*t
    marked = F(sum(s*s for s in c.values()), L*L)
    return ({z: F(k, L*L) for z, k in co.items() if k},
            marked, {z: F(k, L*L) for z, k in off.items() if k})


def raw_polynomial(phases, signs, v):
    L = len(phases)
    c = Counter()
    for q, s in zip(phases, signs):
        for r, t in zip(phases, signs):
            c[v*(q-r) % 1] += s*t
    return {z: F(k, L*L) for z, k in c.items() if k}


def finite_fourier_labels(phases, D, v, h):
    """Conditional path exponent after record Fourier readout h, in Z/D."""
    assert all((q*D).denominator == 1 for q in phases)
    return [int((v-h)*q*D) % D for q in phases]


def receipt():
    raw, corr, _ = rw.sew(1100)
    cases = []
    for a, b, word in ((11, 41, (1, 1)), (61, 92, (1, 2)),
                       (92, 365, (3, 2)), (547, 821, (3, 2))):
        rows = rw.cohort(a, b, word)
        if not rows:
            continue
        nmax = max(n for row in rows for n in row[:2])
        length = nmax+3
        code, clock = prefix(raw.__getitem__, length, len(raw)-1)
        for m in (1, 2, 4):
            for label, at in (("raw", raw.__getitem__),
                              ("folded", lambda n: corr[n+1]/16)):
                work, block, radius, tv = certificate(rows, at, code, length, m)
                phases = [at(r[j]) % 1 for j in (0, 1) for r in rows]
                signs = [-1]*len(rows)+[1]*len(rows)
                co, mark, off = ports(phases, signs, 1)
                assert co == raw_polynomial(phases, signs, 1)
                assert mark == af.fold_probability(phases, signs)
                assert sum(co.values()) == 0
                cases.append(dict(lo=a, hi=b, word=word, B=len(rows),
                                  m=m, label=label, prefix_clock=clock,
                                  score_millionths=int(work*10**6),
                                  block_millionths=int(block*10**6),
                                  radius_millionths_upper=int(-(-radius*10**6//1)),
                                  tv=str(tv), marked=str(mark)))
    rows = rw.cohort(547, 821, (3, 2))
    at, selected, edit = af.alien_edit(rows, raw)
    length = max(n for row in rows for n in row[:2])+3
    code, clock = prefix(at, length, length+8)
    work, block, radius, tv = certificate(rows, at, code, length, 4)
    assert work*rows[0][3] == selected
    assert work < -F(3) and block < -F(2)
    return dict(parent="06382e6cdc2a061b2dd3be05095ebd55056ba18e",
                cases=cases, alien=dict(B=len(rows), prefix_clock=clock,
                nonzero_edit=bool(edit), score_below_minus_three=work < -3,
                block_below_minus_two=block < -2, tv=str(tv)))


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2))
