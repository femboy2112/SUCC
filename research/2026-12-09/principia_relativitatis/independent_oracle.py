"""Independent exact finite oracle for plate span and relative null rotations."""
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def v3(n):
    assert n > 0
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def allocations(total, k):
    if k == 1:
        yield (total,)
    else:
        for i in range(total + 1):
            for rest in allocations(total - i, k - 1):
                yield (i,) + rest


def Q(state):
    u, x, v = state
    return u * v - x * x


def null(c, state):
    u, x, v = state
    return u, x + c*u, v + 2*c*x + c*c*u


def sim(a, state):
    u, x, v = state
    return u, a*x, a*a*v


def probe():
    spans = weighted = allocations_checked = lifts = boosts = reads = 0
    for J in (1, 2, 3, 6, 9, 10):
        for k in range(1, 6):
            for a in range(1, 13):
                R = max(0, a-k*(1+v3(J)))
                q,s = divmod(R,k)
                rr = list(allocations(R,k))
                assert min(J*sum(3**r for r in rs) for rs in rr) == J*3**q*(k+2*s)
                spans += 1
                allocations_checked += len(rr)
                for w in (tuple(range(1,k+1)), tuple(2**i for i in range(k))):
                    r = [0]*k
                    for _ in range(R):
                        i = min(range(k), key=lambda i:(w[i]*3**r[i],i))
                        r[i] += 1
                    expected = min(J*sum(wi*3**ri for wi,ri in zip(w,rs)) for rs in rr)
                    assert J*sum(wi*3**ri for wi,ri in zip(w,r)) == expected
                    weighted += 1
    for b,a in product((4,8,16,25,32),(2,3,5,7,15)):
        for y,i,v in product((F(-2,7),F(0),F(5,9)), (F(-3,11),F(0),F(7,4)), (F(-1,3),F(2,5))):
            X = (b-1)*y+i
            state = (i,X,v)
            S = lambda z:sim(b,z)
            A = lambda z:null(1-a,sim(a,z))
            sa,as_ = S(A(state)), A(S(state))
            assert as_ == null((b-1)*(a-1),sa)
            assert Q(sa) == Q(as_) == (a*b)**2*Q(state)
            lifts += 1
            normalized = tuple(c/F(a) for c in sim(a,state))
            assert Q(normalized)==Q(state)
            boosts += 1
            read = lambda z:(z[1]+b*(a-1)*z[0])/a
            assert read(sa)==b*X
            assert read(as_)==b*X+F((a-1)*(b-1),a)*i
            reads += 1
    return dict(spans=spans,weighted=weighted,allocations_checked=allocations_checked,lifts=lifts,boosts=boosts,reads=reads)


if __name__ == '__main__':
    print(json.dumps(probe(),sort_keys=True))
