"""Independent ordinary-clock patch oracle. Python 3 standard library."""
from collections import Counter
from hashlib import sha1
from pathlib import Path
import json


def orbit(n):
    out = [n]
    while n != 1:
        n = 3*n+1 if n & 1 else n//2
        out.append(n)
        assert len(out) < 100000
    return out


def block(n):
    # Literal shortened clock; never uses valuation or the affine compiler.
    r = s = 0
    while n & 1:
        r += 1
        n = (3*n+1)//2
    while not n & 1:
        s += 1
        n //= 2
    return r, s, n


def run():
    paths = {n: orbit(n) for n in range(1, 1001)}
    old = set().union(*map(set, [paths[n] for n in range(1, 27)]))
    new = set(paths[27])-old
    owners = {x: min(n for n in range(1, 32) if x in paths[n])
              for x in set().union(*(set(paths[n]) for n in range(1, 32)))}
    assert len(old) == 45 and len(new) == 95 and owners[31] == 27
    assert paths[27][5:] == paths[31]
    first = next(j for j, x in enumerate(paths[27]) if x in old)
    assert first == 95 and paths[27][first] == 46
    counts = Counter(owners.values())
    assert counts[27] == 95 and counts[31] == 0
    # Fresh holdout: aperture above the JS bank, all odd seeds in a new slab.
    hits = 0
    for n in range(131073, 262144, 2):
        r, s, m = block(n)
        a, b, y = block(m)
        assert ((r,s,a,b) == (2,1,5,1)) == (n % 1024 == 27)
        if (r,s,a,b) == (2,1,5,1):
            assert 512*y == 2187*n+2903
            hits += 1
    # Independent brute force on small cyclic groups, no exponent lifting.
    exponents = []
    for L in range(1, 9):
        mod = 2**(L+5)
        q0 = 1 if L & 1 else 3
        target = (q0*2**(L+3)-13) % mod
        choices = [k for k in range(1, 2**(L+3)+1)
                   if pow(3,k+2,mod) == target]
        assert len(choices) == 1
        k, = choices
        assert k % 4 == 3
        r,s,m = block(3**k)
        a,b,y = block(m)
        assert (r,s,a,b) == (2,1,L,1)
        exponents.append([L,k])
    return dict(old=len(old),new=len(new),owner31=owners[31],first_join=first,
                peak=max(paths[27]),odd_new=sum(x%2 for x in new),
                fresh_odd_sources=65536,fresh_resonance_hits=hits,
                prime_power_bruteforce=exponents)


if __name__ == '__main__':
    data = Path(__file__).read_bytes()
    print(json.dumps(dict(blob=sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest(),**run()),indent=2))
