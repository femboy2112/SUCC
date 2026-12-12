"""Independent finite validation of the wavefront and same-lane certificates."""
from itertools import combinations


def A(n):
    p = 3*n+1
    k = (p & -p).bit_length()-1
    return p >> k, k


def graph(H):
    adj = {n: [] for n in range(1,H+1,2)}
    ports = set()
    for n in adj:
        y,_ = A(n)
        if y > H:
            ports.add(n)
        else:
            adj[n].append(y)
            adj[y].append(n)
    seen = set()
    sizes = []
    root_size = 0
    for n in adj:
        if n in seen:
            continue
        stack = [n]
        part = {n}
        seen.add(n)
        while stack:
            for y in adj[stack.pop()]:
                if y not in seen:
                    seen.add(y)
                    part.add(y)
                    stack.append(y)
        exits = part & ports
        assert len(exits) <= 1
        if n == 1:
            assert not exits
            root_size = len(part)
        sizes.append((len(part),len(exits)))
    assert len(ports) == sum(p for _,p in sizes)
    assert len(ports) == sum(3*n+1 > 2*H for n in range(3,H+1,4))
    return len(ports),len(sizes),root_size

rows = {H: graph(H) for H in (31,127,511,2047,8191,32767)}
assert list(rows.values()) == [(3,4,12),(11,12,38),(43,44,110),(171,172,408),(683,684,2501),(2731,2732,9794)]
relay = 0
for x in range(1,2048,2):
    w = []
    y = x
    for m in range(1,x.bit_length()+6):
        y,k = A(y)
        w.append(k)
        if x+1 > 2**(m+1):
            continue
        K = sum(w)
        B = sum(3**(m-i-1)*2**sum(w[:i]) for i in range(m))
        r = (B*pow(2**K,-1,3**m))%3**m
        assert y == (r if r%2 else r+3**m)
        assert (r == 1) == (y == 1)
        relay += 1

# Enumerate by chronological compositions, not reverse recursion.
covered = set()
counts = []
words = accepted = checks = 0
for s in range(2,13):
    G = 3**s
    base = 3**(s-2)
    period = 3*base
    covered = {j+t*base for j in covered for t in range(3)}
    Kmax = (3**(s-1)).bit_length()
    for K in range(s,Kmax+1):
        P = 2**K
        for cuts in combinations(range(1,K),s-1):
            starts = (0,)+cuts
            w = tuple(b-a for a,b in zip(starts,cuts+(K,)))
            if w[-1] < 3 or w[-1]%2 == 0 or w[-1]%6 == 1:
                continue
            words += 1
            D = sum(3**(s-i-1)*2**a for i,a in enumerate(starts))
            rho = D*pow(P,-1,G)%G
            if rho%9 != 5:
                continue
            j0 = ((rho-5)//9*pow(2,-1,base))%base
            for j in (j0,j0+base,j0+2*base):
                n = 12*j+3
                x = (P*(18*j+5)-D)//G
                if not 0 < x < n or x%12 != 3:
                    continue
                accepted += 1
                for t in (2,23):
                    z = x+6*P*t
                    assert z < n+12*period*t and z%12 == 3
                    for a in w:
                        z,k = A(z)
                        assert k == a
                        checks += 1
                    assert z == 18*(j+period*t)+5
                covered.add(j)
    counts.append(len(covered))
assert counts == [0,0,0,0,0,1,10,38,154,508,1736]
assert words == 2062 and accepted == 402 and relay == 7167
print(dict(wavefront=rows,relay=relay,words=words,accepted=accepted,holdout_steps=checks,covered=counts,period=177147))
