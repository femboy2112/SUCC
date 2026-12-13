"""Outward integer bounds on IR-1. Python 3.10+, NumPy. No floating trig."""
import json
from fractions import Fraction as F
from itertools import product
from math import isqrt, lcm, prod
import numpy as np

HIGH, S, A = 1 << 192, 1 << 30, 1 << 34
TURN = 1 << 64
MAX_J = 14
FREQ_CAP = MAX_J*16**(MAX_J//2)


def root_table(bits):
    # Half-angle recursion from (0,1). All stored mesh values are floors.
    c, s = 0, HIGH
    for _ in range(2, bits):
        c, s = (isqrt(HIGH*(HIGH+c)//2), isqrt(HIGH*(HIGH-c)//2))
    x, y = HIGH, 0
    tab = []
    for _ in range(32768):
        tab.append((x*S//HIGH, y*S//HIGH))
        x, y = (x*c-y*s)//HIGH, (y*c+x*s)//HIGH
    assert max(abs(v) for row in tab for v in row) <= S+1
    return np.asarray(tab, dtype=np.int64).T.copy()


def phasors(u, hi, lo):
    # Unsigned wraparound implements arithmetic modulo one full turn.
    r = (u+np.uint64(1 << 33)) >> np.uint64(34)
    i, j = r >> np.uint64(15), r & np.uint64(32767)
    c, s, a, b = hi[0,i], hi[1,i], lo[0,j], lo[1,j]
    return (c*a-s*b) >> 26, (s*a+c*b) >> 26


def common_odd(bound):
    sieve = bytearray([1])*(bound+1)
    for n in range(2,isqrt(bound)+1):
        if sieve[n]:
            sieve[n*n::n] = bytes((bound-n*n)//n+1)
    powers = []
    for p in range(3,bound+1,2):
        if sieve[p]:
            v = p
            while v*p <= bound:
                v *= p
            powers.append(v)
    return prod(powers)


def grid():
    stop = 2**(MAX_J+1)
    Q = common_odd(8*stop)
    x, H = 0, 3
    raw, snap = [0], [0]
    for n in range(1,stop):
        # Authentic polynomial, verified against the four poles.
        r = F(120*n*n-89*n+16,(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))
        assert r == F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
        q, rem = divmod(Q, r.denominator)
        assert rem == 0
        x = (16*x+r.numerator*q) % Q
        raw.append((x << 64)//Q)
        if n <= 64:
            H = lcm(H,2*n-1)
        if n < 64:
            snap.append(((x*H//Q) << 64)//H)
        else:
            assert H >= TURN
            snap.append(raw[-1])
    return np.array(raw,dtype=np.uint64),np.array(snap,dtype=np.uint64)


def modes(j):
    for h in range(1,j+1):
        if h % 16 == 0:
            continue
        for d in range(1,j//2):
            for digits in product((-1,0,1),repeat=d-1):
                center = 1+sum(e*16**i for i,e in enumerate(digits,1))
                for sign in (-1,1):
                    yield (abs(h*(center+sign*16**d)), 2**(j-h))


def certify(j, arr, tables):
    B = 2**j
    spec = list(modes(j))
    assert all(0<k<FREQ_CAP and k % 16 for k,w in spec)
    total = 0
    for start in range(0,len(spec),16):
        batch = spec[start:start+16]
        ks = np.array([k for k,_ in batch],dtype=np.uint64)
        u = ks[:,None]*arr[None,:]
        xx, yy = phasors(u,*tables)
        for (k,w), x,y in zip(batch, xx.sum(axis=1), yy.sum(axis=1),strict=True):
            total += w*(int(x)**2+int(y)**2)
    center = F(total, B*(A*B)**2)
    weight = F(sum(w for k,w in spec),B)
    error = F(5,S)+F(2,A)+8*(F(1,2*S)+F(2*FREQ_CAP,TURN))
    radius = weight*(2*error+error**2)
    unit = 10**9
    lower = max(0,int((center-radius)*unit))
    upper = -((-((center+radius)*unit))//1)
    return dict(B=B,modes=len(spec),lock=str(weight),raw_shift_mean=str(weight/B),
                lower_nano=lower,upper_nano=upper)


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    assert 2*(S+1)**2 < 2**63
    assert ((2*(S+1)**2 >> 26)+1)*2**MAX_J < 2**63
    assert common_odd(511) == lcm(*range(1,512,2))
    tables = root_table(15),root_table(30)
    card = np.array([0,1<<62,1<<63,3<<62,TURN-1],dtype=np.uint64)
    x,y = phasors(card,*tables)
    assert max(abs(x-np.array([A,0,-A,0,A]))) <= 32
    assert max(abs(y-np.array([0,A,0,-A,0]))) <= 32
    raw,snap = grid()
    results = []
    for j in range(4,MAX_J+1):
        B = 2**j
        r = certify(j,raw[B:2*B],tables)
        if j < 6:
            v = certify(j,snap[B:2*B],tables)
            r['lower_nano'] = min(r['lower_nano'],v['lower_nano'])
            r['upper_nano'] = max(r['upper_nano'],v['upper_nano'])
        else:
            assert np.array_equal(snap[B:2*B],raw[B:2*B])
        assert r['upper_nano'] < F(r['lock'])*10**9
        results.append(r)
    print(json.dumps(dict(scope="both literal raw and cofactor IR-1 scores, finite shells only",
                          scale=10**9,max_clock=2**(MAX_J+1)-1,
                          frequency_bound_exclusive=FREQ_CAP,results=results),
                     sort_keys=True,indent=2))


if __name__ == '__main__':
    main()
