"""Generate deterministic, replayable receipts for MC. Run from this directory."""
from collections import Counter
from hashlib import sha256
import json
import random

import merger as mc


def literal(x, count):
    out = [x]
    for _ in range(count):
        x = 3*x+1
        while not x % 2:
            x //= 2
        out.append(x)
    return out


def holdout(lo, hi, size, seed):
    rng = random.Random(seed)
    xs = rng.sample(range(lo, hi, 2), size)
    bank = {}
    for z in range(1, hi, 2):
        for j, a in enumerate(literal(z, 11)):
            bank.setdefault((a, j), z)
    results = []
    for x in xs:
        w, y = (), x
        for i in range(8):
            for lag in (0, 2, 4):
                expected = any(bank.get((y, j), x) < x for j in range(i+lag+1))
                r = mc.witness(x, w, lag)
                assert (r is not None) == expected
                if r:
                    assert mc.verify(r)
                    assert literal(r["alternative"], len(r["right"]))[-1] == y
                results.append((x, i, lag, r and r["alternative"]))
            y, a = mc.step(y)
            w += (a,)
    return dict(seed=seed, start=lo, stop=hi, size=size, checks=len(results),
                wins=sum(row[-1] is not None for row in results),
                raw_sha256=sha256(json.dumps(results).encode()).hexdigest())


def tables():
    rows = []
    for lag in range(1, 10):
        t = mc.shadow_table(lag)
        base, extra = set(), set()
        for ell, j, b, h, u, v in t:
            (extra if b else base).update(range(j, 3**lag, 3**ell))
        rows.append(dict(lag=lag, rows=len(t), ancestor=len(base),
                         additional=sorted(extra-base)))
    return rows


def crossing():
    out = []
    for multiple, p, q in ((1, 9, 8), (25, 3, 2), (26, 3, 2)):
        top, bottom, exp, active, floors = mc.uniform_crossing_bound(7, multiple)
        # Independent AM-GM extremum check from all candidate water levels.
        candidates = [(sum(floors[:j])+384*multiple*6*10**6, j)
                      for j in range(1, len(floors)+1)]
        levels = [(a, j) for a, j in candidates if a >= floors[j-1]*j and
                  (j == len(floors) or a <= floors[j]*j)]
        assert len(levels) == 1 and levels[0][1] == active
        out.append(dict(multiple=multiple, threshold=[p,q], active=active,
                        exponent=exp, floor_counts=sorted(Counter(floors).items()),
                        upper_num=top, upper_den=bottom,
                        exclude=top*q**exp <= bottom*p**exp))
    return out


def run():
    m = 2**279-1
    family = mc.witness(m, (1,)*278, 6)
    assert family["alternative"] == (512*m-569)//729 and family["q"] == 0
    assert mc.witness(m, (1,)*278, 5) is None
    hard = 2**(1+2*3**5)-1
    assert hard % 3**6 == 1
    assert mc.witness(hard, (1,)*486+(2,), 6) is None
    return dict(
        status="Local proofs and finite controls. Universal merger coverage OPEN.",
        holdouts=[holdout(3, 1001, 128, 160346), holdout(100001, 140001, 257, 778139)],
        tables=tables(), mersenne=family, blocked=dict(exponent=487, lag=6, exit=2),
        near_crossing=crossing(), generic=[mc.first_cut(x, 20, 3) for x in (7, 27, 79, 871, 6171)])


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
