"""Exact finite Hall flow on literal arithmetic cospans; no termination assumption."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import maximum_flow


def T(n):return (3*n+1)//2 if n&1 else n//2


def source_counts(m,s):
    G=3**s;out=Counter()
    for n in range(2**m,2**(m+1)):
        x=n;k=0
        for _ in range(m):
            k+=x&1;x=T(x)
        if k==s:
            assert G<=x<2*G and x%3
            out[x]+=1
    assert sum(out.values())==comb(m,s)
    return out


def paths(y,d):
    out={y};x=y
    for _ in range(d):x=T(x);out.add(x)
    return out


def sheet(m,s,depth,masses):
    G=3**s;Y=list(y for y in range(G,2*G) if y%3);U=len(Y);N=sum(masses.values())
    assert N*U<2**31  # SciPy's edge capacities are signed 32-bit internally.
    # One source per occupied endpoint, one target per possible unit cell.
    # Shared forward witness hubs avoid expanding the Cartesian products.
    A=list(masses);pt={y:paths(y,depth) for y in Y};hubs={x for v in pt.values() for x in v}
    ix={x:i+len(A)+len(Y)+2 for i,x in enumerate(sorted(hubs))};src=0;sink=1;offset=2+len(A)
    inf=N*U;rr=[];cc=[];vv=[]
    def add(i,j,c):rr.append(i);cc.append(j);vv.append(c)
    for i,y in enumerate(A,2):
        add(src,i,masses[y]*U)
        for w in pt[y]:add(i,ix[w],inf)
    for i,y in enumerate(Y,offset):
        add(i,sink,N)
        for w in pt[y]:add(ix[w],i,inf)
    size=len(A)+len(Y)+2+len(hubs)
    a=coo_matrix((np.array(vv,dtype=np.int64),(rr,cc)),shape=(size,size)).tocsr()
    f=maximum_flow(a,src,sink)
    value=int(f.flow_value);deficit=inf-value
    assert 0<=value<=inf
    # Extract exact residual-reachable min cut and independently check its capacity.
    res=(a-f.flow).tocsr();seen={src};stack=[src]
    while stack:
        i=stack.pop()
        for j,v in zip(res.indices[res.indptr[i]:res.indptr[i+1]],res.data[res.indptr[i]:res.indptr[i+1]]):
            if v>0 and j not in seen:seen.add(int(j));stack.append(int(j))
    assert sink not in seen
    cut=sum(c for i,j,c in zip(rr,cc,vv) if i in seen and j not in seen)
    assert cut==value
    selected=[y for i,y in enumerate(A,2) if i in seen];targets={y for i,y in enumerate(Y,offset) if i in seen}
    # The obstructing row subset's full neighborhood must fit the target cut.
    reach=set().union(*(pt[y] for y in selected)) if selected else set()
    neighbors={y for y in Y if pt[y]&reach}
    assert neighbors<=targets
    assert sum(masses[y]*U for y in selected)-N*len(targets)==deficit
    if depth==0:assert deficit==sum(max(0,masses[y]*U-N) for y in Y)
    return dict(m=m,s=s,depth=depth,N=N,U=U,occupied=len(A),hubs=len(hubs),edges=len(vv),overflow=str(Fraction(deficit,inf)),overflow_float=deficit/inf,cut_rows=len(selected),cut_targets=len(targets))


if __name__=='__main__':
    result=[]
    for m in (4,8,12,16,18):
        s=m//2;M=source_counts(m,s);prior=1
        for d in (0,1,2,4,8,12):
            row=sheet(m,s,d,M);assert row['overflow_float']<=prior+1e-15;prior=row['overflow_float'];result.append(row);print(json.dumps(row),flush=True)
    with open('sheet_python_receipt.json','w') as f:json.dump(result,f,indent=2)
