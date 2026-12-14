"""Independent exact Fraction replay of the source-radius inequalities and toy sheets.
Uses coarse rational upper bounds explicitly checked against carry_eta_receipt.json.
No nontrivial zero positions; synthetic spectral controls only.
"""
from fractions import Fraction as Q
from math import comb
import json

A=Q(9,4)
upper=[Q(23023,10**6),Q(82201,10**9),Q(707709,10**12),Q(7231849,10**15),Q(7793485,10**17)]
L=2
bounds=[]
for r,T in enumerate([32,160,190,197,198],1):
    lower=A**(r-1)*(1-Q(r*r,2*L))/T**r
    assert lower>upper[r-1]
    bounds.append(dict(power=r,prior=L,excluded_through=T,margin=str(lower-upper[r-1])))
    L=T
assert 2*A**2*(1-Q(9,2*L))/240**3>upper[2]
assert Q(25600,25599)<Q(50001,50000)**2
assert Q(32,479)<Q(67,1000) and Q(288,454571)<Q(1,1500)
assert 23*Q(67,1000)<Q(157,100) and 2355*Q(1,1500)==Q(157,100)

def cmul(z,w):
    return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])

def cpow(z,n):
    v=(1,0)
    while n:
        if n&1:v=cmul(v,z)
        z=cmul(z,z);n//=2
    return v

# Direct signed moment differences, independent of the JS binomial construction.
models={
    'complex':[((Q(1,2),Q(3,8)),Q(1,2)),((Q(1,2),Q(-3,8)),Q(1,2))],
    'signed_real':[((Q(1,5),Q(0)),Q(2)),((Q(4,5),Q(0)),Q(-1))],
    'phase_cancel':[((Q(-1,2),Q(0)),Q(1,2)),((Q(3,2),Q(0)),Q(1,2))],
    'passive':[((Q(2,5),Q(0)),Q(1))],
}
count=0;thin=0;sign_tests=0
for name,atoms in models.items():
    h=[sum((weight*cpow(x,r)[0] for x,weight in atoms),Q()) for r in range(41)]
    old=None
    for m in range(41):
        row=[comb(m,k)*sum(((-1)**j*comb(m-k,j)*h[k+j] for j in range(m-k+1)),Q()) for k in range(m+1)]
        for k,v in enumerate(row):
            direct=comb(m,k)*sum((weight*cmul(cpow(x,k),cpow((1-x[0],-x[1]),m-k))[0] for x,weight in atoms),Q())
            assert v==direct;count+=1
        assert sum(row)==1
        C=sum(map(abs,row))
        if old is not None:
            assert C>=sum(map(abs,old))
            assert old==[Q(m-k,m)*row[k]+Q(k+1,m)*row[k+1] for k in range(m)];thin+=m
        if name=='complex':
            assert (Q(5,4)**m-Q(7,20)**m)/2<=C<=Q(5,4)**m
        elif name=='passive':assert C==1
        elif name=='signed_real':assert C<=3
        else:assert sum((-1)**k*row[k] for k in range(m+1))==(0 if m%2 else 2**m)
        # Explicit positive and negative mass at depth zero and one.
        if m:
            for l in (0,1):
                P=[Q(0)]*(l+1);N=[Q(0)]*(l+1)
                for k,v in enumerate(row):
                    for j in range(l+1):
                        if j>k or l-j>m-k:continue
                        (P if v>=0 else N)[j]+=abs(v)*Q(comb(k,j)*comb(m-k,l-j),comb(m,l))
                assert sum(P)+sum(N)==C
                assert sum(P)-sum(N)==1
                net=sum(abs(p-n) for p,n in zip(P,N))
                assert sum(max(p,n) for p,n in zip(P,N))==(C+net)/2
                sign_tests+=1
        old=row

# Hostile rational strip modes at the edges of the proved rectangle.
# w=(d+4 i t)/16; x=576/(576-(d+4 i t)^2). Work in integer numerator coordinates.
phase_checks=0
for d in (1,2,4,8):
    for t in (62,64,100,300):
        br=576-d*d+16*t*t;bi=-8*d*t
        den=br*br+bi*bi
        x=(576*br,-576*bi);y=(den-x[0],-x[1])
        for n,k in ((0,0),(0,2355),(1,2355),(11,1200),(22,0),(22,1),(22,2355),(0,100)):
            assert cmul(cpow(x,n+1),cpow(y,k))[0]>0
            phase_checks+=1

print(json.dumps(dict(bounds=bounds,offcritical_D=240,rectangle_entries=23*2356,independent_moment_cells=count,thinning_cells=thin,sign_prediction_cases=sign_tests,synthetic_strip_edge_checks=phase_checks),indent=2))
