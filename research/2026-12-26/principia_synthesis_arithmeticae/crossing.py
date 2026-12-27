"""Selected crossing guard with joint binary prefixes and alternative inverse words."""
from fractions import Fraction as F
from functools import lru_cache
from math import prod


@lru_cache(None)
def ancestor_floor(g):
    """For each unit target, maximize 3^j/2^B over legal inverse words j<=g."""
    if type(g) is not int or g <= 0:
        raise ValueError("positive ternary depth")
    table = []
    for y in range(3**g):
        if not y % 3:
            continue
        best = F(1)
        pending = [(y,0,0)]
        while pending:
            t, j, b = pending.pop()
            best = max(best,F(3**j,1 << b))
            if j >= g or t%3 == 0:
                continue
            a = 1 if t%3 == 2 else 2
            while (1 << (b+a+g-j-1)) < 3**g:
                pending.append((((t << a)-1)//3,j+1,b+a))
                a += 2
        table.append((y,best))
    return dict(table)


def floors(d, g, minimum, mode="joint"):
    if type(d) is not int or d < 3 or type(minimum) is not int:
        raise ValueError("binary depth or minimum")
    if mode not in ("joint","binary","origin","sewn"):
        raise ValueError("unknown restriction")
    m = (1 << d)*3**g
    if minimum <= m:
        raise ValueError("need a positive shifted denominator")
    ancestor_floor(g)
    if mode == "sewn" and g>9:
        raise ValueError("sewn cap is nine trits")
    # Floor denominators in integer units of x/(2^16*minimum).
    scale = (1 << 16)*minimum
    data = []
    for j in range(1,m,2):
        if not j%3:
            continue
        level = scale
        y, p, h, c, k = j, 1, 1, 0, 0
        for i in range(d):
            if y % 2 and (mode in ("joint","sewn") or mode == "origin" and i == 0):
                # Multiplication by 3 at each past odd date adds a known trit.
                depth = min(g+k,9) if mode == "sewn" else g
                r = ancestor_floor(depth)[y % (3**depth)]
                level = max(level, (p*scale*r.numerator // r.denominator - (c << 16))//h)
            if y%2:
                y, h, c = (3*y+1)//2, 3*h, 3*c+p
                k += 1
            else:
                y //= 2
            p *= 2
            level = max(level, (p*scale-(c << 16))//h)
        data.append(level-(m << 15))
    return m, scale, sorted(data)


def bound(data, multiple, target=(3,2)):
    m, scale, levels = data
    p, q = target
    total = m*multiple*scale
    for k,v in enumerate(levels,1):
        total += v
        if k == len(levels) or total <= k*levels[k]:
            break
    assert total >= k*levels[k-1]
    top = total**k * q**(3*m)
    bottom = prod(levels[:k])*k**k*p**(3*m)
    return top < bottom, k


def threshold(d, g, minimum, mode="joint", target=(3,2)):
    data = floors(d,g,minimum,mode)
    a,b = 0,1
    if not bound(data,0,target)[0]:
        return None
    while bound(data,b,target)[0]:
        a,b = b,b*2
    while a+1 < b:
        mid = (a+b)//2
        if bound(data,mid,target)[0]:
            a = mid
        else:
            b = mid
    return dict(mode=mode, d=d, g=g, target=target, minimum=minimum,
                B=a, active=bound(data,a,target)[1], next=bound(data,b,target)[0])


def report():
    settings = [(10,2,m,(3,2)) for m in ("binary","origin","joint")]
    settings += [(10,2,"joint",t) for t in ((1333,1000),(9,8))]
    results = [threshold(d,g,10**6,m,t) for d,g,m,t in settings]
    data = floors(14,1,10**6)
    results.append(dict(d=14,g=1,minimum=10**6,mode="joint",target=(3,2),
                        rows=[(i,*bound(data,i)) for i in (114,115)]))
    data = floors(14,1,10**6,"sewn")
    for lo, target in [(123,(3,2)),(36,(1333,1000)),(3,(9,8))]:
        results.append(dict(d=14,g=1,minimum=10**6,mode="sewn",target=target,
                            rows=[(i,*bound(data,i,target)) for i in (lo,lo+1)]))
    return results


if __name__ == "__main__":
    import json
    print(json.dumps(report(),sort_keys=True,indent=2))
