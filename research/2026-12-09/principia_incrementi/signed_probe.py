"""HR-3 signed counts for every eligible old prime in finite banks.

No transcendental quantities enter these integer numerators. The zero
integer winding comparison keeps the same terminal primary charge.
"""
from fractions import Fraction as F
from math import isqrt
import json

from mixed_probe import LANES, check, checks


def sieve(n):
    flags = bytearray([1])*(n+1)
    for d in range(2, isqrt(n)+1):
        if flags[d]:
            flags[d*d::d] = bytes((n-d*d)//d+1)
    return [p for p in range(2, n+1) if flags[p]]


def bank(B):
    R = F()
    for n in range(1, 2*B+2):
        R = 16*R+sum(F(c,8*n-8+j) for c,j in LANES)
        if n == B:
            old = R.denominator
    A,q = R.numerator,R.denominator
    odd = q
    for p in (3,5):
        while odd % p == 0:
            odd //= p
    Q = q//odd
    primes = [p for p in sieve(8*B) if B < p and p*p > 8*(2*B+1)
              and old % p == q % p == 0 and q % (p*p)
              and all(pow(16,j,p) != 1 for j in range(1,isqrt(isqrt(B))+1)
                      if j**4 < B)]
    return A,q,Q,primes


def scores_for_tape(X, F2, m):
    signed = [0]*m
    counts = [0]*m
    for a,v in zip(X,F2,strict=True):
        j = (a//2+(v+1)//2) % m
        signed[j] += (-1)**(a % 2)
        counts[j] += 1
    v = sum(map(abs,signed))
    r = sum(c > 0 for c in counts)
    g = sum(F(x*x,c) for x,c in zip(signed,counts) if c)
    # Count ordered distinct pairs by sign. Never square a rounded float.
    off = F()
    for x,c in zip(signed,counts):
        if c:
            p,n = (c+x)//2, (c-x)//2
            off += F(p*(p-1)+n*(n-1)-2*p*n,c)
    check(g == r+off and v*v <= len(X)*g and g <= v, "collision split")
    return v, g/len(X), off/len(X)


def run(B):
    A,q,Q,primes = bank(B)
    full = 16**B
    levels = (4,16,64)
    scores = {m:[[],[]] for m in levels}
    pairs = {m:[[],[]] for m in levels}
    for p in primes:
        D = Q*p
        c = (A*pow(q//D,-1,D)) % D
        z = (A-c*(q//D))//q
        w0 = c*pow(D,-1,full) % full
        w = (w0+z) % full
        check(c % p and (w*D-z*D-c) % full == 0 and (w0*D-c) % full == 0,
              "authenticated word and mutation")
        x, inv = c, pow(16,-1,D)
        X, Y, Z = [], [], []
        # Top seven bits of the suffix give both shifted and unshifted
        # bins at all the tested scales. Pad with zeros at short t.
        for t in range(1,B+1):
            x = x*inv % D
            X.append(128*x//D)
            shift = 4*t-7
            Y.append(((w >> shift) if shift>=0 else (w << -shift)) & 127)
            Z.append(((w0 >> shift) if shift>=0 else (w0 << -shift)) & 127)
            if t in (1,2,B//2,B):
                den = 16**t
                check(X[-1] == 128*(c*pow(16,-t,D) % D)//D
                      and Y[-1] == 128*(w % den)//den
                      and Z[-1] == 128*(w0 % den)//den, "direct extraction")
        for m in levels:
            step = 64//m
            u = [a//step for a in X]
            for i,tape in enumerate((Y,Z)):
                value, g, off = scores_for_tape(u, [a//step for a in tape], m)
                check(0 <= value <= B and (B-value)%2 == 0, "count parity")
                if i:
                    # t with 16^t > 2mD have an unchanged ideal lock reading,
                    # since the terminal shift is below the odd-grid margin.
                    n = 0
                    while 16**(n+1) <= 2*m*D:
                        n += 1
                    check(value >= B-2*n, "zero winding floor")
                scores[m][i].append(value)
                pairs[m][i].append((g,off))

    def stats(values):
        a = sorted(values)
        return dict(minimum=a[0],middle=[a[(len(a)-1)//2],a[len(a)//2]],maximum=a[-1])

    def collision(m,i):
        g,off = zip(*pairs[m][i],strict=True)
        # Order statistics commute with a monotone integer floor.
        return dict(G=stats([x*10**12//1 for x in g]),
                    off=stats([x*10**12//1 for x in off]))

    return dict(B=B,Q=Q,count=len(primes),p_min=primes[0],p_max=primes[-1],
                levels=[dict(M=m,actual=stats(x),zero_winding=stats(y),
                             selected_pairs=collision(m,0),locked_pairs=collision(m,1))
                        for m,(x,y) in scores.items()])


if __name__ == "__main__":
    check(scores_for_tape(list(range(32)),[(-a-1)%32 for a in range(32)],16)[:2] == (32,1),
          "locked null phase")
    check(scores_for_tape([a for a in range(32) for _ in range(32)],
                          list(range(32))*32,16)[:2] == (0,0),
          "independent uniform")
    banks = [run(B) for B in (128,512,1024,2048)]
    print(json.dumps(dict(banks=banks,checks=checks,
                          scope="HR-3 numerator, divide by B. Full CH-1 finite "
                          "bank with gamma=1/4. Central order statistics retained. G and off floored in 1e-12."),
                     sort_keys=True,indent=2))
