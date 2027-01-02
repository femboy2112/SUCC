"""Exact finite mobility, carried-depth and rank-gap calibration."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import gcd, prod
import json, random

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def rk(M,p=None,n=None):
    A=[list(map(Q,row)) if p is None else [x%p for x in row] for row in M]
    if not A:return 0
    k=0
    for j in range(len(A[0])):
        i=next((i for i in range(k,len(A)) if A[i][j]),None)
        if i is None:continue
        A[k],A[i]=A[i],A[k];v=A[k][j];inv=1/v if p is None else pow(v,-1,p)
        A[k]=[(x*inv if p is None else x*inv%p) for x in A[k]]
        for i in range(k+1,len(A)):
            v=A[i][j]
            if v:A[i]=[(x-v*y if p is None else (x-v*y)%p) for x,y in zip(A[i],A[k])]
        k+=1
        if k==len(A):break
    return k

def det(M):
    n=len(M)
    return sum((-1)**sum(t[i]>t[j] for i in range(n) for j in range(i+1,n))*prod(M[i][t[i]] for i in range(n)) for t in permutations(range(n)))
def invariant_factors(M,n):
    old=1;ds=[]
    for k in range(1,min(len(M),n)+1):
        g=0
        for rows in combinations(range(len(M)),k):
            for cols in combinations(range(n),k):
                g=gcd(g,abs(det([[M[i][j] for j in cols] for i in rows])))
        if not g:break
        assert g%old==0
        ds.append(g//old);old=g
    return ds

def vp(v,p):
    k=0
    while v%p==0:v//=p;k+=1
    return k

def kdim(M,n,p,m):
    d=invariant_factors(M,n)
    return m*(n-len(d))+sum(min(m,vp(v,p)) for v in d)
def kronvec(a,b):return [x*y for x in a for y in b]
def tensor(vs):
    r=[1]
    for v in vs:r=kronvec(r,v)
    return r

def run():
    rng=random.Random(20270101)
    tests=0;rows=0;field=0
    for n in range(1,4):
        for j in range(20):
            D=[[rng.randrange(-4,5) for _ in range(n)] for _ in range(j%3)]
            T=[[rng.randrange(-4,5) for _ in range(n)] for _ in range(1+j%2)]
            for p,m in ((2,1),(2,2),(2,3),(3,1),(3,2),(5,1)):
                mod=p**m
                K=[z for z in product(range(mod),repeat=n) if all(dot(d,z)%mod==0 for d in D)]
                image={tuple(dot(t,z)%mod for t in T) for z in K}
                assert len(K)==p**kdim(D,n,p,m)
                assert len(image)==p**(kdim(D,n,p,m)-kdim(D+T,n,p,m))
                if m==1:
                    assert len(image)==p**(rk(D+T,p)-rk(D,p));field+=1
                tests+=1;rows+=mod**n
    # Native reflected endpoint and actual R=1/2*3/2=3/4 norm constraint.
    rail_lifts=0
    for h,g,j in product(range(1,9),repeat=3):
        P,H,C=2**(g+j),3**h,2**g-1
        mu=(P-C)*pow(H,-1,2*P)%(2*P);nu=(H*mu+C)//P
        for a in (0,1,2,31,257):
            u,w=mu+2*P*a,nu+2*H*a
            assert P*w==H*u+C and u%2==w%2==1 and Q(u-mu,2*P)==Q(w-nu,2*H)==a
            assert 3**h*u-1==2**g*(2**j*w-1)
            rail_lifts+=1
    norm_rows=0
    for p in (2,3,5,7,11,17,31):
        m=p
        colors={(a,b) for a,b in product(range(m),repeat=2) if (b-2*a)%m==0}
        assert {((-a)%m,(b-a)%m) for a,b in colors}=={((-a)%m,a) for a in range(m)}
        norm_rows+=m*m
    # Higher-depth target p1*p2^(ell^k) with p1 fixed, on non-ell prime lanes.
    delayed=[]
    for p,k,m in product((2,3,5),(1,2,3),range(1,6)):
        v=kdim([[1,0]],2,p,m)-kdim([[1,0],[1,p**k]],2,p,m)
        assert v==max(0,m-k)
        if m<=3:
            assert len({p**k*z%(p**m) for z in range(p**m)})==p**v
        delayed.append([p,k,m,v])
    # A common integer unimodular chart on each sensor, not division by |colors|.
    sensor_cases=0;passive_columns=0;active_columns=0
    for sizes in ((2,2),(2,3),(3,3),(2,2,2),(2,3,2)):
        for ps in product(*(range(1,d) for d in sizes)):
            cols=[];qrows=[]
            for d,r in zip(sizes,ps):
                # V=Z^d; first r columns of lower triangular unit matrix
                # are passive; inverse lower bidiagonal.
                U=[[int(i>=j) for j in range(d)] for i in range(d)]
                V=[[int(i==j)-int(i==j+1) for j in range(d)] for i in range(d)]
                assert all(dot(U[i],[V[k][j] for k in range(d)])==int(i==j) for i in range(d) for j in range(d))
                cols.append(list(map(list,zip(*U))))
                qrows.append(V[r:])
            J=[];active=[]
            for ix in product(*(range(d) for d in sizes)):
                col=tensor([cols[i][k] for i,k in enumerate(ix)])
                (J if any(k<r for k,r in zip(ix,ps)) else active).append(col)
            Delta=[tensor(vs) for vs in product(*qrows)]
            assert len(J)==prod(sizes)-prod(d-r for d,r in zip(sizes,ps))
            assert all(dot(row,col)==0 for row in Delta for col in J)
            assert [[dot(row,col) for col in active] for row in Delta]==[[int(i==j) for j in range(len(active))] for i in range(len(active))]
            for p in (None,2,3,5):
                assert rk(J,p)==len(J) and rk(Delta,p)==len(active)
            sensor_cases+=1; passive_columns+=len(J);active_columns+=len(active)
    # Color correlation: independent two axes vs diagonal same-source incidence.
    correlations=0
    for p in (2,3,5,7,11):
        full=set(product(range(p),repeat=2));locked={(z,z) for z in range(p)}
        assert len(full)==p*p and len(locked)==p and len(full-locked)==p*p-p
        correlations+=len(full)
    # Rank-gap bound by exact block observables; compute quotient rank via stacked blocks.
    block_cases=0;sharp=0
    for j in range(200):
        a,b,c,d=2,3,2,2
        E=[[rng.randrange(-3,4) for _ in range(b)] for _ in range(a)]
        S=[[rng.randrange(-3,4) for _ in range(b)] for _ in range(c)]
        J=[[rng.randrange(-3,4) for _ in range(d)] for _ in range(c)]
        B=[row+[0]*d for row in E]+[s+z for s,z in zip(S,J)]
        rE,rJ,rB=map(rk,(E,J,B));gap=rB-rE-rJ
        for p in (2,3,5,7):
            e,jj,bb=[rk(x,p) for x in (E,J,B)]
            got=bb-e-jj; bound=gap+(rE-e)+(rJ-jj)
            assert 0<=got<=bound
            block_cases+=1
    for p in (2,3,5,7,11,13):
        # E and J may both lose a pivot. The two losses can fully
        # account for two phantom active directions.
        E=[[p,0]]; S=[[1,0],[0,1]]; J=[[0],[p]]
        B=[E[0]+[0]]+[s+j for s,j in zip(S,J)]
        assert rk(B)-rk(E)-rk(J)==0
        assert rk(B,p)-rk(E,p)-rk(J,p)==2
        sharp+=1
    return dict(mobility_cases=tests,enumerated_color_rows=rows,residue_rank_cases=field,
                native_rail_lifts=rail_lifts,reflected_norm_rows=norm_rows,
                higher_depth_cases=len(delayed),higher_depth_examples=delayed,
                split_sensor_cases=sensor_cases,passive_columns=passive_columns,
                active_columns=active_columns,correlated_color_grid_rows=correlations,
                block_rank_cases=block_cases,sharp_deficit_controls=sharp,
                scope="Exact finite matrices, not mixed-period comparison, actual analytic zero lift, or transcendence.")
if __name__=='__main__': print(json.dumps(run(),indent=2,sort_keys=True))
