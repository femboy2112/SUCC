"""Compare rational shadow swaps to backward integer counts without using the phase chart."""
from collections import Counter
from fractions import Fraction
from itertools import product

def I(x,b): return (2*x-1)/3 if b else 2*x

def T(y): return (3*y+1)//2 if y%2 else y//2

integral = [set(), {4}]
for _ in range(17):
    old = integral[-1]
    integral.append({2*y for y in old} | {(2*y-1)//3 for y in old if y%3==2})

checks = Counter()
for m in range(1, 17):
    observed=[set(),set()]
    for w in product((0,1),repeat=m):
        x=Fraction(2-w[-1])
        for b in reversed(w):
            x=I(x,b)
        D=x.denominator
        if D==1:continue
        a=x.numerator
        for extra in (0,1,2,3,7):
            ell=max(m+extra,abs(a).bit_length())
            Q=2**ell
            n=a*pow(D,-1,Q)%Q
            y=n
            for _ in range(ell): y=T(y)
            if y not in (1,2): continue
            assert y==2 and ell-m in (0,1)
            if m<=9:
                checks['events']+=1
                checks['unique']+=int(n not in observed[ell-m])
            observed[ell-m].add(n)
    expect_A={2 if m%2==0 else 1}.union(*integral[m%2:m:2])
    expect_B=integral[m+1]-{2**(m+2)}
    assert observed==[expect_A, expect_B]
    print(m,len(expect_A),len(expect_B))
print(dict(checks))
