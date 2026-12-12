"""Exact cross-check of the merged vs SORTITIONIS five-lane vacuum layouts.
No module import, no asymptotic inference from the finite replay.
"""
from fractions import Fraction as Q
from itertools import product
from collections import Counter


def var(p):
    return p*(1-p)


counts=Counter()
for m in range(2,6):
    for a in product(range(6),repeat=m):
        ps=[Q(x,5) for x in a]
        assert sum(map(var,ps))>=var(sum(ps)%1)
        counts['finite variance extremum controls']+=1

for k in range(1,129):
    merged=Q(0); split=Q(0); mean=Q(0); mean2=Q(0)
    for n in range(1,k+1):
        r=Q(4,8*n-7)-Q(2,8*n-4)-Q(1,8*n-3)-Q(1,8*n-2)
        cells=[]
        for j,c in enumerate((4,4,4,2,1)):
            d=(8*n-7+j)*(8*n-6+j)
            cells.extend([Q(pow(16,k-n,d),d)]*c)
        p=(16**(k-n)*r)%1
        assert sum(cells)%1==p
        assert sum(map(var,cells))>=var(p)
        merged+=var(p); split+=sum(map(var,cells))
        mean+=p; mean2+=sum(cells)
        counts['literal merged/split boundary comparisons']+=1
    assert mean%1==mean2%1 and split>=merged
    counts['whole-clock phase/variance comparisons']+=1
print(dict(sorted(counts.items())))
