"""Integer interval checks for MX and BT. Run with Python 3.10+.

Use two different series for the selected source. Import only the rounded
histogram, interval log and check helpers used in the parent packet.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "principia_interferentiae"))
from innovation_probe import P, log_ratio, rounded
from prime_probe import LANES, check, checks

b, scale, guard = 16, 10**12, 16**32


def atan_bounds(q, k):
    # q arctan(1/k). Each nonzero term costs <1 unit, as does the
    # entire alternating remainder at the first term rounding to zero.
    s, a, j = 0, k, 0
    while (term := q // (a*(2*j+1))):
        s += term if j % 2 == 0 else -term
        j += 1
        a *= k*k
    return s-j-1, s+j+1


def completed(B):
    q = 16**(2*B+64)
    a, c = atan_bounds(q, 5)
    d, f = atan_bounds(q, 239)
    lo, hi = 15*(16*a-4*f), 15*(16*c-4*d)
    # The Machin identity follows by tan(4 atan(1/5))=120/119,
    # then subtracting atan(1/239) gives tangent 1 in (0, pi/2).
    check(3*q*15 < lo <= hi < 4*q*15, "orientation")
    leader = F(0)
    pts = []
    for n in range(1, 2*B+1):
        leader = 16*leader+sum(F(v,8*n-8+j) for v,j in LANES)
        if n <= B:
            continue
        denom = 16**(2*B+65-n)
        z = lo*guard//denom
        check(z == hi*guard//denom, "completed phase floor")
        check(leader < F(lo,denom) and
              F(hi,denom)-leader <= F(15,(8*n+1)*(8*n+2)), "BBP cross-check")
        pts.append(z % guard)
    check(all((b*x % guard) <= y < (b*x % guard)+b
              for x,y in zip(pts,pts[1:])), "radix clock")
    return pts


def telescope():
    for x,y,z in product(range(32), repeat=3):
        m, d = x*z-y*y, x+z-2*y
        t, w = x*x+y*y+z*z, (x+y)*(y+z)
        flux = F((z-y)**3,y+z or 1)-F((y-x)**3,x+y or 1)
        check(w*(d*d-flux) == 2*m*(y*d+m), "flux")
        check(t*d*d <= 2*t*flux+17*m*m, "second difference")
    # Integer geometric tails, lambda=1/h, without normalization.
    for h in (2, 7, 64):
        a = {j:h**(2*b-1-min(j+b-1,2*b-1-j)) for j in range(1-b,2*b)}
        def mass(k):
            return sum(a[b*k-b+1+r+s]**2 for r,s in product(range(b),repeat=2))
        check(mass(0) == mass(1), "opposed masses")
        err = sum((a[1-b+r+s]-h**(2*b-1-r-s))**2
                  for r,s in product(range(b),repeat=2))
        check(0 < err <= b*b*h**(2*b-2), "rank-one approximation")
        check((a[0]-a[1])**2*b*b >= (h-1)**2*err, "failed shortcut")


def evaluate(name, points, den, M, selected=False):
    p = rounded(points,den,b*M)
    q = rounded(points,den,M)
    total, N = sum(p), len(p)
    fold = [sum(p[k::M]) for k in range(M)]
    tv = F(sum(abs(x-y) for x,y in zip(q,fold)),2*total)
    logs = {key:[0,0] for key in ("Delta","A","C","K","P8")}
    def add(key,w,x,y):
        if w:
            l,u = log_ratio(x,y)
            logs[key][0] += w*l
            logs[key][1] += w*u

    for k in range(M):
        rows = [[p[(b*k-b+1+i+j)%N] for j in range(b)] for i in range(b)]
        r = list(map(sum,rows))
        m = sum(r)
        check(m == b*q[k], "coarsening")
        for i,row in enumerate(rows):
            add("A",r[i],b*r[i],m)
            for j,x in enumerate(row):
                add("Delta",x,b*b*x,m)
                add("C",x,x*m,r[i]*r[j])
    for j,x in enumerate(p):
        add("K",b*x,b*x,fold[j%M])
    pair = rounded(points,den,2*M)
    R = F()
    for j in range(M):
        x = pair[2*j]+pair[2*j+1]
        y = pair[2*j+1]+pair[(2*j+2)%(2*M)]
        add("P8",8*x,2*x,x+y)
        add("P8",8*y,2*y,x+y)
        R += F(2*(x-y)**2,(x+y or 1)*total)
    val = {key: [F(x,P*b*total) for x in v] for key,v in logs.items()}
    dl,du = val["Delta"]
    al,au = val["A"]
    cl,cu = val["C"]
    check(dl <= 2*au+cu and du >= 2*al+cl, "chain rule")
    check(R <= 8*val["P8"][1] and 4*val["P8"][0] <= R, "bit sandwich")
    val["R"] = [R,R]
    # Fixed-point floor of the radicals and outward rounding per summand.
    L0 = L1 = G0 = G1 = 0
    for j,y in enumerate(p):
        x,z = p[j-1],p[(j+1)%N]
        t = x+y+z
        if not t:
            continue
        v = abs(P*y-isqrt(P*P*x*z))
        L0 += max(v-1,0)**2//(P*t)
        L1 += (v+1)**2//(P*t)+1
        g = P*(x+y)-2*isqrt(P*P*x*y)
        G0 += max(0,g-2)
        G1 += g
    val["L"] = [F(L0,P*total), F(L1,P*total)]
    val["G"] = [F(G0,P*total), F(G1,P*total)]
    check(7*val["L"][0] <= 8*b*cu, "adjacent minors")
    check(dl <= 680*val["G"][1], "gradient upper")
    check(val["G"][0] <= 16*tv+34*b*b*43*val["L"][1], "stationary fold")
    if name == "parity":
        check(all(x == p[j-2] for j,x in enumerate(p)) and dl > F(69,100),
              "signed alias")
    if name == "uniform":
        check(all(l <= 0 <= u for l,u in val.values()), "uniform null")
    if name == "lock":
        check(cl > F(277,100) and val["P8"][0] > F(69,100), "locked atom")
    pad = F(1,10**14) if selected else F(0)
    if selected:
        check(N*10**34 < den and tv <= F(1,len(points))+F(2*N,den), "guard")
    return dict(name=name,M=M,intervals={
        k:[max(0,int((x-pad)*scale//1)),int(-(-(y+pad)*scale//1))]
        for k,(x,y) in val.items()})


def main():
    telescope()
    results = [evaluate("lock",[0],1,16),
               evaluate("uniform",list(range(256)),256,16),
               evaluate("parity",list(range(0,256,2)),256,16)]
    for B in (32,128,512,257,2048):
        pts = completed(B)
        for M in (1,4,16,64):
            results.append(evaluate("completed_"+str(B),pts,guard,M,True))
    print(json.dumps(dict(scale=scale,checks=checks,results=results,
                          scope="MX ideal tables and BT even rows. Completed "
                          "shells n=B+1..2B, beta=15 pi/16. Entropy in nats."),
                     sort_keys=True,indent=2))


if __name__ == "__main__":
    main()
