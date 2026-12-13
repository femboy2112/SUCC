"""Independent standard-library checks for FIDELITATIS. No asymptotic inference."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, lcm, prod


def v(n, p):
    assert n
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def walk(words, length, w=(), K=0):
    if len(w) == length:
        words.append(w)
        return
    a = 1
    while 2**(K+a) < 3**(len(w)+1):
        walk(words, length, w+(a,), K+a)
        a += 1


def seed_endpoint(w):
    m, K = len(w), sum(w)
    C = sum(3**(m-1-j)*2**sum(w[:j]) for j in range(m))
    x = (2**K-C)*pow(3**m, -1, 2**(K+1)) % 2**(K+1)
    y = x
    for a in w:
        assert v(3*y+1, 2) == a
        y = (3*y+1)//2**a
    assert 2**K*y == 3**m*x+C
    return x, y % 3**m


def skeleton(w):
    s = list(w)
    gates = []
    for j in range(len(w)%4, len(w), 4):
        if w[j:j+2] == (1,1) and sum(w[j+2:j+4]) == 3:
            gates.append(j+2)
            s[j+2:j+4] = (0,0)
    return tuple(s), gates


counts = Counter()
for moduli in ((3,5,7),(3,5,7,11),(5,7,11,13,17)):
    k = len(moduli)
    for W in range(2, 65):
        d = min(sum(n % p != 0 for p in moduli) for n in range(1,W))
        for t in range(k+1):
            for e in range(k-2*t+1):
                r = k-2*t-e
                formula = r > 0 and prod(moduli[:r]) >= W
                assert formula == (d > 2*t+e)
                counts['CRT distance thresholds'] += 1
for m in range(1, 10):
    ws=[]
    walk(ws,m)
    groups=defaultdict(list)
    for w in ws:
        x,y=seed_endpoint(w)
        s,g=skeleton(w)
        groups[s].append((w,x,y,g))
        counts['actual deficient-word trajectories'] += 1
    for rows in groups.values():
        g=rows[0][3]
        assert len(rows)==2**len(g)
        for a,b in combinations(rows,2):
            wa,xa,ya,_=a
            wb,xb,yb,_=b
            diff=[j for j in g if wa[j]!=wb[j]]
            assert v(xa-xb,2)==sum(wa[:diff[0]])+1
            assert v(ya-yb,3)==m-(diff[-1]+2)
            counts['opposite valuations'] += 1
        for q in range(1,m+1):
            visible=sum(m-(j+2)<q for j in g)
            c=Counter(y%3**q for _,_,y,_ in rows)
            assert len(c)==2**visible and set(c.values())=={2**(len(g)-visible)}
            counts['ternary aperture fibers'] += 1
    Z=sum(Q(1,2**sum(w)) for w in ws)
    for q in range(1,m+1):
        p=defaultdict(Q)
        bound=Q(0)
        for rows in groups.values():
            for w,x,y,g in rows:
                wt=Q(1,2**sum(w))/Z
                p[y%3**q]+=wt
                bound+=wt/2**sum(m-(j+2)<q for j in g)
        assert max(p.values())<=bound
        coarse=defaultdict(Q)
        for y,a in p.items():
            coarse[y%3**(q-1)]+=a
        avg=(3*sum(a*a for a in p.values())-sum(a*a for a in coarse.values()))/2
        assert 0<=avg<=Q(3,2)*max(p.values())
        counts['survivor collision/primitive average']+=1


def force(n):
    return Q(4,8*n-7)-Q(2,8*n-4)-Q(1,8*n-3)-Q(1,8*n-2)


for N in range(1,41):
    f=[force(n) for n in range(1,N+1)]
    M=lcm(*(z.denominator for z in f))
    assert M%2==1 and M>1
    x=Q(0)
    k=0
    for a in f:
        old=k
        x=(16*x+a)%1
        k=(16*k+int(M*a))%M
        assert Q(k,M)==x
        assert (pow(16,-1,M)*(k-int(M*a)))%M==old
        counts['actual BBP grid forward/reverse']+=1
    u=pow(16,-1,M)
    assert Q(min(u,M-u),M)>=Q(M-1,16*M)
    counts['BBP real-metric inverse instability']+=1
print(dict(sorted(counts.items())))
