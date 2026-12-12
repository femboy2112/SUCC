"""Exact replay for WINDOWS.md. Tests finite interfaces only."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
import json


counts = Counter()


def check(key, value):
    if not value:
        raise AssertionError(key)
    counts[key] += 1


def branch(w):
    power, c = 1, 0
    for j, b in enumerate(w):
        c = 3**b*c + (b << j)
        power *= 3**b
    return power, 1 << len(w), c


def anchor(w):
    g, d, c = branch(w)
    return F(c, d-g)


def path(z, length):
    out = [z]
    for _ in range(length):
        out.append((3*z+1)//2 if z % 2 else z//2)
        z = out[-1]
    return out


def witnesses(w, k, short):
    """Rauzy decomposition at chosen finite order and maximum short length."""
    verts = [w[i:i+k] for i in range(len(w)-k+1)]
    edges = defaultdict(set)
    for i, v in enumerate(verts[:-1]):
        edges[v].add(w[i+k])
    marks = {verts[0], verts[-1]} | {v for v in edges if len(edges[v]) > 1}
    B = len(marks)
    check("overlap_margin", k >= (3*B+1)*short)
    dates = [i for i, v in enumerate(verts) if v in marks]
    check("arc_labels", len({w[i:j] for i,j in zip(dates,dates[1:])}) <= 2*B)
    long_at = [j for j,(p,q) in enumerate(zip(dates,dates[1:])) if q-p > short]
    cuts = [0] + long_at + [len(dates)-1]
    result, phase = [], {}
    for h, (s,t) in enumerate(zip(cuts,cuts[1:])):
        a,b = dates[s], dates[t]
        d = s + int(h != 0)
        inphase, outphase = 0, 0
        end = b
        if t-d > B:
            for j in range(d,t-B+1):
                old = {}
                for i in dates[j:j+B+1]:
                    if verts[i] in old:
                        p = old[verts[i]]
                        period = w[p:i]
                        check("periodic_overlap", all(w[l] == period[(l-p)%len(period)]
                                                      for l in range(p, b)))
                        if j == d:
                            end = p
                            inphase = anchor(period)
                            u = (b-p) % len(period)
                            outphase = anchor(period[u:] + period[:u])
                            prev = phase.setdefault(verts[b], outphase)
                            check("terminal_phase", prev == outphase)
                        break
                    old[verts[i]] = i
                else:
                    raise AssertionError("missing repeat")
        g, den, c = branch(w[a:end])
        R = F(-c, g) + F(den, g)*inphase
        result.append((a, b, R, outphase))
    return result


def replay(w, k, short, source=None):
    p, d, c = branch(w)
    x = source if source is not None else d + (-c * pow(p,-1,d)) % d
    xs = path(x, len(w))
    check("literal_window", tuple(v%2 for v in xs[:-1]) == w)
    check("forward_convolution", d*xs[-1] == p*x+c)
    M = [F(1)]
    for b in w:
        M.append(M[-1]*F(2,3**b))
    total = F(x)
    for i,j,R,Q in witnesses(w,k,short):
        check("inverse_group", M[i]*(xs[i]-R) == M[j]*(xs[j]-Q))
        total += -M[i]*R+M[j]*Q
        check("telescope", total == M[j]*xs[j])
        check("integral_endpoint", total.denominator%2 and total.numerator%(1<<j)==0)
        if Q:
            check("phase_sign_mutation", M[i]*(xs[i]-R) != M[j]*(xs[j]+Q))


def determinant(mat):
    data = [list(map(F,r)) for r in mat]
    value = F(1)
    for i, row in enumerate(data):
        if not row[i]:
            j = next((j for j in range(i+1,len(data)) if data[j][i]),None)
            if j is None:
                return 0
            data[i],data[j] = data[j],data[i]
            row = data[i]
            value = -value
        value *= row[i]
        for nxt in data[i+1:]:
            if nxt[i]:
                factor = nxt[i]/row[i]
                for j in range(i,len(data)):
                    nxt[j] -= factor*row[j]
    return value


def algebra():
    # Box image for normalized units 1, 2^n, 3^n, 6^n. One relation
    # among generators means exponent vectors must first be identified.
    gens = [(0,0), (1,0), (0,1), (1,1)]
    box = {(0,0)}
    for size in range(1,20):
        old = box
        box = {(i+a*h,j+b*h) for i,j in box for a,b in gens for h in (0,1,-1)}
        if len(box) <= 2*len(old):
            break
    check("box_growth", len(box) <= 2*len(old))
    I = sorted(old)
    columns = {e:i for i,e in enumerate(I)}
    mat = []
    for x,y in I:
        row = [0]*len(I)
        for (a,b),coeff in zip(gens,(1,3,-2,7)):
            key = (x+a,y+b)
            check("shift_closure", key in box)
            if key in columns:
                row[columns[key]] = coeff
        mat.append(row)
    check("pivot_determinant", determinant(mat)==1)
    mat[0] = mat[-1][:]
    check("duplicate_shift_rejected", determinant(mat)==0)
    # The first row can introduce constant-ratio aliases.
    for n in (2, 4, 8, 16, 32, 64, 127, 241):
        u, v = 2**n, 3**n
        check("normalization_collapses_proportional", F(7*u,14)==F(u,2))
        check("true_zero", (3*u) - 3*u == 0)
        # On independent unit slots [u,v], the 2x2 Cramer relation
        # (u+v) Z1 - u Z2=0 permits cutting either coordinate.
        z1,z2 = u,u+v
        P1,P2 = u+v,-u
        check("normal_relation", P1*z1+P2*z2==0)
        check("max_term", max(u,v)*abs(z1) <= abs(u*z2))
        head = 5*z1+7*z2
        check("elimination", head*P2 == 5*P2*z1-7*P1*z1)
        check("wrong_sign", head*P2 != 5*P2*z1+7*P1*z1)
        check("normalized_nonzero", abs(P1)>=max(u,v))
        check("head_can_cancel", z1-z2+v == 0)
    return dict(box=len(box), shifts=len(I), generator_count=len(gens))


def experiment():
    for bits in product((0,1),repeat=9):
        replay(bits,4,0)
    for seed in (3, 7, 27, 97, 703, 6171, 77031, 837799, -5, -17):
        w = tuple(x%2 for x in path(seed,128)[:-1])
        replay(w,16,0,seed)
    for a,b in (("1","10"), ("110","0"),("1001","11000"),("10","1")):
        w = tuple(map(int, (a*1200)[:851]+(b*1200)[:831]+(a*1200)[:779]))
        replay(w,256,5)
    for n in (12,37,71,141,233,509):
        x=2**n-1
        xs=path(x,n)
        check("false_short_horizon", xs[-1]==3**n-1 and min(xs)==x and
              all(x%2 for x in xs[:-1]))
    for z in range(3,400):
        states=path(z,300)
        for m in range(z.bit_length(),20):
            hits=[i for i,x in enumerate(states) if x>=2**(m+3)]
            if not hits:
                continue
            t=hits[0]
            i=1+max(j for j in range(t) if states[j]<2**m)
            check("last_crossing", t-i>=3 and 2**m<=states[i]<2**(m+1)
                  and min(states[i:t+1])>=2**m)
    return dict(scope="finite algebra and parsing only, no EF or ESS certificate",
                algebra=algebra(), checks=dict(sorted(counts.items())))


if __name__ == "__main__":
    print(json.dumps(experiment(), indent=2, sort_keys=True))
