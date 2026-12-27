"""Rebuild the exact packet receipt with Python 3.10+."""
import json
import polecycle as p


def receipts():
    witnesses = []
    for h in range(1, 8):
        g = p.cycle_guard(h)
        M, R, L = p.threshold(h)
        s = max(1, g["Q"]//M)
        witnesses.append(dict(**g, M=M, R=R, L=L, cap=p.packing_cap(s, h), permanent=p.permanent_cap(h)))
    exceptions = []
    for h, d in [(4, 1), (5, 1), (5, 2), (5, 3), (6, 1), (6, 2), (6, 3)]:
        exceptions.append(dict(**p.cycle_guard(h, d), defects=d, cap=p.defect_cap(h, d)))
    shadows = [p.hostile(h, count, spare=t) for h, count, t in
               [(1, 9, 1), (2, 4, 35), (3, 3, 11)]]
    banks = []
    for h in (1, 2, 3):
        M, R, L = p.threshold(h)
        xs = []
        for a in range(max(1, R-5), R+6):
            r, G = p.cylinder(a, h)
            for j in range(90):
                X = r+j*G
                v = (X >> a)*3**a-1
                y = v//(v & -v)
                if min(X-1, y) >= L-1 and (y+1) % 3**h == 0:
                    xs.append(X-1)
        report = p.pack(xs, h)
        # Retain raw X strings, mass reproducible as sum reciprocal.
        mass = report["mass"]
        banks.append(dict(h=h, xs=xs, cap=report["bound"],
                          mass_floor_120=int(mass*2**120)))
    return dict(cycles=witnesses, exceptions=exceptions, shadows=shadows, banks=banks,
                tape=p.observer(55, 5), expansion=p.observer(shadows[0]["xs"][0], 2),
                dyadic_caps=[dict(r=r, h=h, s=2**r, bound=p.packing_cap(2**r,h))
                             for h in range(1, 7) for r in [3*p.cost(h)]])


if __name__ == "__main__":
    print(json.dumps(receipts(), default=str, indent=2, sort_keys=True))
