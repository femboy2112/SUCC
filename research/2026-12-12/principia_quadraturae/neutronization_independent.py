"""Exact inverse-valuation implementation and native residue-cylinder validation."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from math import fsum, log2
import json


def v2(x):
    assert x > 0
    return (x & -x).bit_length()-1


def T(n):
    return (3*n+1)//2 if n & 1 else n//2


def C(r):
    y=3*r+1
    return y >> v2(y)


def core(n):
    a=v2(n);u=n>>a;k=v2(3*u+1);k0=1+(k%2==0)
    j=(k-k0)//2
    y=C(u);r=((y<<k0)-1)//3
    assert 3*r+1==y<<k0
    return r,a,j


def F(r):
    return core(C(r))[0]


def reduced_report(r,d):
    gaps=[]
    for _ in range(d):
        k=v2(3*r+1);z,_,j=core(C(r));gaps.append(k+2*j);r=z
    return tuple(gaps),r


def primitive(r):
    return r%8 in (1,3,7)


def check_cylinder(word):
    # Read backwards: each effective cost b determines k in {1,2} and j.
    # For each final primitive residue mod 8 construct the unique source residue
    # modulo 2^(3+sum b) by modular affine inverse; no forward scan is needed.
    M=2**(3+sum(word));rows=[]
    for end in (1,3,7):
        z=end;mod=8
        for b in word[::-1]:
            k=1+(b%2==0);j=(b-k)//2
            # r = [2^k(4^j*z+(4^j-1)/3)-1]/3.
            mod*=2**b
            z=(2**b*z+2**k*((4**j-1)//3)-1)*pow(3,-1,mod)%mod
        assert mod==M and primitive(z) and z>0
        rows.append(z)
        for h in (0,1,37):
            got,last=reduced_report(z+M*h,len(word))
            assert got==word and last%8==end
    assert len(set(rows))==3
    return set(rows)


counts=Counter();profiles=[]
for n in range(1,65537):
    r,a,j=core(n);u=n>>a
    assert primitive(r) and n==2**a*(4**j*r+(4**j-1)//3)
    assert C(u)==C(r) and r<=n
    assert core(T(n))[0]==(F(r) if n&1 else r)
    y=u;x=r;k=a
    for d in range(1,5):
        k+=v2(3*y+1);y=C(y)
        assert y==C(x) and k<=n.bit_length()-1+2*d
        x=F(x);counts['clock']+=1
    counts['normal']+=1

# Complete binary-cylinder enumeration for all effective gap words with total
# cost <= 10, through at most four steps; separate forward exhaustion.
for d in range(1,5):
    for word in product(range(1,8),repeat=d):
        if sum(word)>10:continue
        M=2**(3+sum(word));want=check_cylinder(word)
        got={r for r in range(1,M,2) if primitive(r) and reduced_report(r,d)[0]==word}
        assert got==want
        counts['cylinders']+=1;counts['cylinder_sources']+=3*(M//8)
        counts['lift_holdouts']+=9

for d in range(1,11):
    M=2**(d+3);actual=[]
    for r in range(1,M,2):
        if not primitive(r):continue
        x=r;good=True
        for _ in range(d):
            y=F(x)
            if y<=x:good=False;break
            x=y
        if good:actual.append(r)
        counts['growth']+=1
    assert len(actual)==3

for H in (1,2,3,4,7,8,16,32,64,128,256,512):
    hh=sum((Q(1,n) for n in range(1,H+1)),Q(0));ss=sum((Q(1,n) for n in range(1,H+1) if primitive(n)),Q(0))
    Z=Q(8,3)*ss;tv=Q(0)
    for n in range(1,H+1):
        r,a,j=core(n)
        actual=Q(1,n)/hh;ref=Q(3,8*r*2**(a+2*j))/ss
        assert actual*hh<=ref*Z
        tv+=max(Q(0),actual-ref);counts['harmonic']+=1
    assert 0<=Z-hh<=Q(7,3) and tv<=1-hh/Z
    profiles.append(dict(H=H,tv=str(tv),bound=str(1-hh/Z)))

# Exact finite weighted-Hall calibration, using aggregated component labels for
# glued sheets. Original direct clock sets and F-sets are checked pointwise
# before aggregation; no known terminal-component assumption.
for H,K in ((16,4),(32,8),(64,8),(128,16)):
    p=[Q(1,n) for n in range(1,H+1)];q=[Q(1,n) for n in range(1,K+1)];P=sum(p);Qtot=sum(q)
    p=[x/P for x in p];q=[x/Qtot for x in q]
    paths=[];folded=[]
    for n in range(1,H+1):
        x=n>>v2(n);r=core(n)[0];a=[x];b=[r]
        for _ in range(5):x=C(x);r=F(r);a.append(x);b.append(r)
        paths.append(a);folded.append(b)
    for d in range(5):
        for i in range(H):
            for j in range(K):
                direct=bool(set(paths[i][:d+1])&set(paths[j][:d+1]))
                converted=bool(set(folded[i][:d+1])&set(folded[j][:d+1]))
                lift=bool(set(paths[i][:d+2])&set(paths[j][:d+2]))
                assert not direct or converted
                assert not converted or lift
                counts['meeting']+=2

print(json.dumps(dict(counts=counts,profiles=profiles),indent=2))
