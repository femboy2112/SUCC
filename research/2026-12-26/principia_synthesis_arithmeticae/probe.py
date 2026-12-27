"""Compact receipts, plus --full for all native comparator journals."""
import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
import random

import press as P
import tail as T


def words(d, first=2):
    if d == 0:
        yield ()
    for i in range(first,d+1):
        for suffix in words(d-i,1):
            yield (i,)+suffix


def inverse(x, y, steps):
    """Separate iterative inverse bank. Ceiling uses y+1, no parity optimizer."""
    stack = [(y, steps, ((x-1)*3**steps) >> steps)]
    while stack:
        v, d, top = stack.pop()
        if v < x:
            return True
        if not d:
            continue
        # ceil(2*floor(t)/3) >= floor(2*t/3) for a real upper bound t.
        m = (2*top+2)//3
        z = v << 1
        while z <= 3*m-2:
            if z % 3 == 1:
                stack.append(((z-1)//3,d-1,m))
            z *= 2
    return False


def compare(v, lag, c, r):
    x = (c << r)-1
    labels = (1,)*(r-1)+v
    y = P.M.replay(x,labels)
    nodes, w = T.longer(v)
    if w:
        right = (1,)*(len(labels)-len(w))+w
        z = ((x+1) >> (len(w)-len(v)))-1
        assert 0 < z < x and y == P.M.replay(z,right)
    assert bool(w) == inverse(x,y,len(labels)+lag)
    return dict(v=v, lag=lag, c=c, r=r, x=x, y=y, nodes=nodes, alternative=w)


def encode(obj):
    if isinstance(obj,F):
        return [obj.numerator,obj.denominator]
    raise TypeError(type(obj))


def digest(obj):
    return sha256(json.dumps(obj,sort_keys=True,default=encode).encode()).hexdigest()


def run(full=False):
    matches = []
    for d in range(2,12):
        for v in words(d):
            if v[0] != 2:
                continue
            for lag in range(4):
                row = T.lift(v,lag)
                if row["r"] <= 700:
                    matches.append(compare(v,lag,row["c"],row["r"]))
    # Fresh later costs and a distinct seed. Include higher lags where affordable.
    randomizer = random.Random(0x1116A)
    holdouts = []
    for _ in range(80):
        d = randomizer.randrange(12,16)
        lag = randomizer.randrange(5)
        cuts = [0]+[i for i in range(1,d-2) if randomizer.getrandbits(1)]+[d-2]
        v = (2,)+tuple(b-a for a,b in zip(cuts,cuts[1:]))
        row = T.lift(v,lag)
        if row["r"] <= 2200:
            holdouts.append(compare(v,lag,row["c"],row["r"]))
    tapes = [P.ledger(xs,t,lag=1) for xs,t in
             [([1,9],1),([55,47],121),([47,121,91,103,351,83],47),
              ([83,47,121,91,103,175,445],167),([165],None),([79],None)]]
    for tape in tapes:
        assert P.verify(tape)
    observers = [P.refine(bank) for bank in
                 [[83,47,121,91,103,175,445],[47,121,91,103,351,83],range(33,600,2)]]
    if full:
        return dict(tapes=tapes,observers=observers,matches=matches,holdouts=holdouts)
    reports = []
    for t in tapes:
        reports.append(dict(source=t["source"], faithful=t["faithful"], fingerprint=digest(t),
                            J=[r["J"] for r in t["supplied"]["rows"]],
                            edges=[{k:r[k] for k in ("score","reset","phase","winding","toll","joint")}
                                   for r in t["rows"]]))
    coverage = []
    for bank in (matches,holdouts):
        winners = [r for r in bank if r["alternative"]]
        coverage.append(dict(tests=len(bank),wins=len(winners),fingerprint=digest(bank),
                             samples=bank[:1]+winners[:1]+bank[-1:]))
    return dict(pins=P.PINS, tapes=reports, comparisons=coverage,
                protected=[T.protected(w,l) for w,l in
                           [((1,2),1),((1,2)*128,19),((7,4,6,1,12,18),12)]],
                winning=compare((2,6,1),3,1,991),
                refinements=[dict(mask=o["mask"],verdict=o["verdict"],fingerprint=digest(o),
                                  splits=[dict(bit=r["bit"],edges=r["edges"]) for r in o["rounds"]])
                             for o in observers])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--full",action="store_true")
    ap.add_argument("--jsonl",action="store_true")
    args = ap.parse_args()
    data = run(args.full or args.jsonl)
    if args.jsonl:
        for name,rows in data.items():
            for i,row in enumerate(rows):
                print(json.dumps([name,i,row],sort_keys=True,separators=(",",":"),default=encode))
    else:
        print(json.dumps(data, sort_keys=True, indent=2, default=encode))
