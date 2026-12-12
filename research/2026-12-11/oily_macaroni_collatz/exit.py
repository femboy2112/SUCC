"""Exact stopped matrices, transfer and distinct-source test in EXIT.md at a=2."""
from collections import Counter, defaultdict
from fractions import Fraction as F
import json
from floor import counts as depth_bound

checks = Counter()


def verify(key, ok):
    if not ok:
        raise ArithmeticError(key)
    checks[key] += 1


def step(u, mode="ordinary"):
    if mode == "loop" and u == 3:
        return 3, F(1)
    if mode == "escape" and u & (u-1) == 0:
        return 2*u, F(2)
    return ((3*u+1)//2, F(3, 2)) if u % 2 else (u//2, F(1, 2))


def first(z, R, mode="ordinary"):
    seen = set()
    u, a = z, F(1)
    while u <= R:
        if u in seen:
            return None, F(0), len(seen)
        seen.add(u)
        u, m = step(u, mode)
        a *= m
    return u, a/u, len(seen)


def backward(R):
    rows = {}
    for y in range(R+1, (3*R+1)//2+1):
        if y % 3 != 2:
            continue
        stack = [(y, F(1, y), 0)]
        while stack:
            u, value, d = stack.pop()
            if d:
                verify("unique_preimage_date", u not in rows)
                rows[u] = (y, value, d)
            if 2*u <= R:
                stack.append((2*u, value/2, d+1))
            if u % 3 == 2 and (2*u-1)//3 <= R:
                stack.append(((2*u-1)//3, 3*value/2, d+1))
    return rows


def pair_test(w, column, delay):
    m = {z: v*v for z, v in column.items()}
    diagonal = sum((v*v for v in m.values()), F(0))
    B = F(0)
    for y in range(2, (w-1)//(2 << delay)+1, 3):
        r, s = y*(2 << delay), ((2*y-1)//3) << delay
        pair = m.get(r, 0)*m.get(s, 0)
        verify("paired_slope", pair == F(3, 4 << (2*delay))**2*m.get(y, 0)**2)
        if pair:
            checks["positive_pair_delay_" + str(delay)] += 1
        B += pair
    C = F(4*(3*(4 << (2*delay)))**2, 1-F(1, 16))
    verify("diagonal_dominance", 2*B <= diagonal <= C*B+F((16 << delay)**4, w**3))
    return B


def transfer(N, mode):
    # Include all current columns through 2N, including their diagonal sources.
    T = {w: {w: F(1, w)} for w in range(1, 2*N+1)}
    trace = sum(F(1, w*w) for w in T)
    rows = []
    Rk, _ = depth_bound(N.bit_length()+1)
    for w in range(1, N+1):
        col = T.pop(w)
        mass = sum(x*x for x in col.values())
        v, factor, _ = first(w, w, mode)
        t = w*factor
        if v is not None:
            verify("disjoint_transfer", T[v].keys().isdisjoint(col))
            T[v].update({z: t*b for z, b in col.items()})
        trace -= (1-t*t)*mass
        if mode == "ordinary":
            for d in range(4):
                pair_test(w, col, d)
        if w in (1, 2, 3, 4, 7, 15, 16, 31, 64, 97, 256, N):
            by_source = {z: (y, b) for y, c in T.items() for z, b in c.items()}
            verify("trace_transfer", trace == sum(q*q for _, q in by_source.values()))
            inv = backward(w) if mode == "ordinary" else None
            for z in range(1, w+1):
                y, b, depth = first(z, w, mode)
                verify("forward_columns", by_source.get(z, (None, F(0))) == (y, b))
                if inv is not None:
                    verify("reverse_columns", inv.get(z) == (None if y is None else (y,b,depth)))
                    if y is not None:
                        verify("uniform_depth", depth <= Rk[(w-1).bit_length()])
            if mode == "escape":
                verify("persistent_ray", by_source[1][1] == 1)
            if mode == "loop" and w >= 3:
                verify("new_loop", 3 not in by_source)
            rows.append([w, len([z for z in by_source if z <= w]),
                         int(trace*10**9)])
    return rows


if __name__ == "__main__":
    rows = {mode: transfer(1024, mode) for mode in ("ordinary", "loop", "escape")}
    verify("unequal_date_overlap", step(step(4)[0])[0] == 1)
    verify("mersenne_exits", first(31, 31)[0] == 47 and first(31, 100000)[0] is None)
    print(json.dumps(dict(scope="finite exact, tail above 2048 excluded from trace",
                          columns=["R", "interior exits", "floor trace times 1e9"],
                          rows=rows, checks=dict(checks)), indent=2, sort_keys=True))
