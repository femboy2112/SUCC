"""Independent finite harmonic sheet: direct neighborhood masks, SciPy flow and subset transforms."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import isqrt
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import maximum_flow

B=2**29
A=2**40

def T(n):
    return (3*n+1)//2 if n%2 else n//2

def path(n,d):
    a=[n]
    for _ in range(d):a.append(T(a[-1]))
    return a

def weights(H):
    w=[A//n for n in range(1,H+1)];S=sum(w)
    p=[v*B//S for v in w]
    R=B-sum(p)
    assert 0<=R<H
    p=[v+(i<R) for i,v in enumerate(p)]
    assert sum(p)==B and min(p)>0
    return p

def grouped_sheet(H,d):
    K=isqrt(H);P,Q=weights(H),weights(K)
    hubs=defaultdict(int)
    for j in range(K):
        for v in path(j+1,d):hubs[v]|=1<<j
    groups=Counter()
    for i,p in enumerate(P):
        mask=0
        for v in path(i+1,d):mask|=hubs.get(v,0)
        groups[mask]+=p
    assert sum(groups.values())==B
    return groups,Q

def flow(groups,Q,c):
    a,b=c.numerator,c.denominator
    cap=b*B
    assert cap<2**31 and a*max(Q)<2**31
    rows=[(m,p) for m,p in groups.items() if m];offset=2+len(rows)
    ii=[];jj=[];vv=[]
    def edge(i,j,v):ii.append(i);jj.append(j);vv.append(v)
    for i,(mask,p) in enumerate(rows,2):
        edge(0,i,b*p)
        while mask:
            bit=mask&-mask;edge(i,offset+bit.bit_length()-1,cap);mask^=bit
    for j,q in enumerate(Q):edge(offset+j,1,a*q)
    N=offset+len(Q)
    mat=coo_matrix((np.array(vv,dtype=np.int64),(ii,jj)),shape=(N,N)).tocsr()
    f=maximum_flow(mat,0,1)
    res=(mat-f.flow).tocsr();seen={0};stack=[0]
    while stack:
        i=stack.pop()
        for j,v in zip(res.indices[res.indptr[i]:res.indptr[i+1]],res.data[res.indptr[i]:res.indptr[i+1]]):
            if v>0 and j not in seen:seen.add(int(j));stack.append(int(j))
    assert 1 not in seen
    cut=sum(v for i,j,v in zip(ii,jj,vv) if i in seen and j not in seen)
    assert cut==int(f.flow_value)
    D=cap-cut
    assert D>=b*groups.get(0,0)
    return D,len(vv)

def subset_pressures(groups,Q,cs):
    K=len(Q);size=1<<K
    mass=[groups.get(mask,0) for mask in range(size)]
    for j in range(K):
        bit=1<<j
        for mask in range(size):
            if mask&bit:mass[mask]+=mass[mask^bit]
    capacity=[0]*size
    for mask in range(1,size):
        bit=mask&-mask;capacity[mask]=capacity[mask^bit]+Q[bit.bit_length()-1]
    return [max(c.denominator*p-c.numerator*q for p,q in zip(mass,capacity)) for c in cs]

if __name__=='__main__':
    rows=[];edges=0;cut_checks=0;subset_checks=0
    for H in (64,256,1024,4096,16384):
        for d in (0,16,32,64):
            G,Q=grouped_sheet(H,d)
            cs=list(map(F,(1,2,4))) if H<16384 or d in (0,64) else [F(1)]
            vals=[]
            for c in cs:
                D,n=flow(G,Q,c);vals.append(D);edges+=n;cut_checks+=1
            if len(Q)<=16:
                assert vals==subset_pressures(G,Q,cs)
                subset_checks+=len(cs)
            rows.append(dict(H=H,d=d,empty=G.get(0,0),pressures=[[str(c),v] for c,v in zip(cs,vals)],groups=len(G)))
    print(json.dumps(dict(rows=rows,cut_checks=cut_checks,subset_checks=subset_checks,edges=edges),indent=2))
