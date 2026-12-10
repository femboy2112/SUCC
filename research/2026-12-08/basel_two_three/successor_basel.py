"""Exact triangle gcd, square convolution, lane gates and four-grade tests."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
import json

LANES = ((1,4),(4,-2),(5,-1),(6,-1))


def mobius(n):
    p, parity = 2, 1
    while p*p <= n:
        if n%p == 0:
            n //= p
            parity = -parity
            if n%p == 0:
                return 0
        p += 1
    return -parity if n>1 else parity


def count_class_pairs(radius, a, b, step):
    last = (radius-1-a-b)//step
    return (last+1)*(last+2)//2 if last>=0 else 0


def odd_class_count(radius, d, e, g):
    total=0
    for k in range(1,(8*radius)//g+1,2):
        mu=mobius(k)
        if not mu:
            continue
        step=g*k
        a=(-d*pow(8,-1,step))%step
        b=(-e*pow(8,-1,step))%step
        total += mu*count_class_pairs(radius,a,b,step)
    return total


def octaves(clock):
    return sum(F(w,8*clock+d) for d,w in LANES)


def check_history():
    previous=F(0)
    phases=[]
    for i in range(64):
        phases.append(previous%1)
        previous=16*previous+octaves(i)
    rows=[]
    for first in (5,11,23,32):
        points=phases[first:2*first]
        def statistics(scale):
            dyads=[(scale*(x-y))%1 for x,y in product(points, repeat=2)]
            a=1-4*sum(min(u,1-u) for u in dyads)/len(dyads)
            c=F(1,6)-sum(u*(1-u) for u in dyads)/len(dyads)
            return a,c
        grades=[statistics(2**r)[0] for r in range(4)]
        energy=statistics(1)[1]
        mapped=statistics(16)[1]
        assert all(a>=0 for a in grades)
        assert 6*energy == sum(w*a for w,a in zip((64,16,4,1),grades))/85+6*(mapped-energy)/255
        rows.append({"first_clock":first,"floor_million_unsigned_odd_reading":int(10**6*grades[0]),
                     "floor_million_normalized_energy":int(10**6*6*energy)})
    return rows


def main():
    triangle_checks=lane_checks=conv_checks=gate_checks=0
    for radius in (1,3,10,23,42):
        pairs=[(i,j) for i in range(radius) for j in range(radius-i)]
        assert len(pairs)==radius*(radius+1)//2
        data=Counter(gcd(i+1,j+1) for i,j in pairs)
        for g in range(1,radius+1):
            c=0
            for k in range(1,(radius+1)//(2*g)+1):
                q=(radius+1)//(k*g)
                c += mobius(k)*q*(q-1)//2
            assert c==data[g]
            triangle_checks+=1
        for (d,_),(e,_) in product(LANES,repeat=2):
            samples=Counter()
            for i,j in pairs:
                g=gcd(8*i+d,8*j+e)
                depth=g & -g
                assert depth==min(d & -d,e & -e)
                samples[g//depth]+=1
            for g in range(1,8*radius+1,2):
                assert samples[g]==odd_class_count(radius,d,e,g)
                lane_checks+=1
    weights=Counter()
    for (d,w),(e,z) in product(LANES,repeat=2):
        weights[min(d & -d,e & -e)] += w*z
    assert dict(weights)=={1:-9,2:5,4:4}
    for t in range(40):
        direct=sum(octaves(i)*octaves(t-i) for i in range(t+1))
        folded=sum(F(2*w*z,8*t+d+e)*sum(F(1,8*i+d) for i in range(t+1))
                   for (d,w),(e,z) in product(LANES,repeat=2))
        assert direct==folded
        conv_checks+=1
    limit=12
    coefficients=[(8*i+d,F(w,16**(i+1)*(8*i+d))) for i in range(limit) for d,w in LANES]
    layers=Counter()
    for (a,c),(b,d) in product(coefficients,repeat=2):
        layers[gcd(a,b)]+=c*d
    maximum=max(a for a,_ in coefficients)
    sub={q:sum((v for a,v in coefficients if a%q==0),F(0)) for q in range(1,maximum+1)}
    for g in range(1,maximum+1):
        assert layers[g]==sum(mobius(i)*sub[g*i]**2 for i in range(1,maximum//g+1))
        gate_checks+=1
    assert sum(layers.values())==sub[1]**2
    assert F(47,240)*F(1,96) > F(2,45)*(F(1,96)+F(1,270))
    assert sub[1]*sub[6]-sub[2]*sub[3]<0
    assert sub[1]**2*sub[6]**2-sub[2]**2*sub[3]**2>0
    # Genuine finite periodic laws and the deliberately invisible locked mode.
    for q in (1,3,5,7,11,13,17,37):
        orbit=[1%q]
        k=16*orbit[0]%q
        while k!=orbit[0]:
            orbit.append(k)
            k=16*k%q
        def grade(r):
            parts=[((a-b)*2**r)%q for a,b in product(orbit,repeat=2)]
            return 1-F(4*sum(min(x,q-x) for x in parts),q*len(parts))
        a=[grade(r) for r in range(6)]
        s=[-9*a[r]+5*a[r+1]+4*a[r+2] for r in range(4)]
        assert a[:2]==a[4:]
        weighted=sum(w*x for w,x in zip((64,16,4,1),a))/85
        assert abs(weighted-a[0])<=max(map(abs,s))/17
        if q==1:
            assert all(x==0 for x in s) and weighted==1
    print(json.dumps({"ordinary_gcd_cells":triangle_checks,"native_odd_gcd_cells":lane_checks,
                      "dyadic_signed_weights":[weights[x] for x in (1,2,4)],
                      "square_coefficients":conv_checks,"gcd_square_layers":gate_checks,
                      "exact_zero_seed_shells":check_history()},indent=2))


if __name__=="__main__":
    main()
