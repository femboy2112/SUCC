"""Exact Green and temporal recursion receipts, no float estimates."""
from fractions import Fraction as F
from math import lcm
from itertools import product
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location('wc_parent',
    Path(__file__).resolve().parent.parent/'principia_clausurae_holographicae/probe.py')
wc=importlib.util.module_from_spec(spec)
spec.loader.exec_module(wc)
do=wc.do; hi=wc.hi; ar=wc.ar; pl=wc.pl
E=(1,2,4,8)
SCALE=10**9


def folded_gram(xs):
    D=lcm(*(x.denominator for x in xs))
    rows=[[s*int(x*D)%D for s in E] for x in xs]
    B=len(xs); G=[[0]*B for _ in range(B)]
    for n,row in enumerate(rows):
        for m in range(n,B):
            g=0
            for a,b in product(row,rows[m]):
                x=(a-b)%D
                g+=D-4*min(x,D-x)
            G[n][m]=G[m][n]=g
    return G,4*D


def partition(B,L):
    blocks=[(0,B)]
    for _ in range(L):
        nxt=[]
        for a,b in blocks:
            if b-a<=1:
                nxt.append((a,b))
            else:
                c=(a+b)//2
                nxt.extend(((a,c),(c,b)))
        blocks=nxt
    return blocks


def sums(G):
    B=len(G)
    P=[[0]*(B+1) for _ in range(B+1)]
    for i in range(B):
        for j in range(B):
            P[i+1][j+1]=G[i][j]+P[i][j+1]+P[i+1][j]-P[i][j]
    return P


def rect(P,a,b,c,d):
    return P[b][d]-P[a][d]-P[b][c]+P[a][c]


def meanenergy(P,D,a,b):
    return F(rect(P,a,b,a,b),D*(b-a)**2)


def gram_action(P,D):
    B=len(P)-1
    return F(sum(P[j][j] for j in range(1,B+1)),D*B**3)


def temporal(P,D,L):
    B=len(P)-1
    blocks=partition(B,L)
    residual=coarse=F()
    residual_input=sum(P[i+1][i+1]-P[i][i+1]-P[i+1][i]+P[i][i] for i in range(B))
    projected_input=F()
    for a,b in blocks:
        n=b-a
        block=rect(P,a,b,a,b)
        before=P[a][a]
        bridge=rect(P,0,a,a,b)
        projected_input+=F(block,n)
        for j in range(1,n+1):
            x=F(j,n)
            r=rect(P,a,a+j,a,a+j)-2*x*rect(P,a,a+j,a,b)+x*x*block
            residual+=r
            coarse+=before+2*x*bridge+x*x*block
    residual/=D*B**3
    coarse/=D*B**3
    rin=(F(residual_input)-projected_input)/(D*B)
    assert rin>=0 and residual>=0 and coarse>=0
    ell=max(b-a for a,b in blocks)
    assert residual<=F(ell,B)**2*rin
    return coarse,residual,rin,ell


def squared_root_gap_leq(a,b,c):
    return a+b<=c or (a+b-c)**2<=4*a*b


def radial(xs,depth=5):
    # Use I=[B,2B-1) and its exact one-clock advance inside the shell.
    vals=[]
    ell=len(xs)-1
    for l in range(depth+1):
        source=[(16**l*x)%1 for x in xs[:-1]]
        child=[(16**(l+1)*x)%1 for x in xs[:-1]]
        target=[(16**l*x)%1 for x in xs[1:]]
        up=ar.direct_green(source)/16**(2*l)
        nxt=ar.direct_green(child)/16**(2*(l+1))
        d=max(min((a-b)%1,(b-a)%1) for a,b in zip(child,target))
        # (sqrt(2d)+2/(sqrt(6)ell))² <=4d+4/(3ell²).
        c=(4*d+F(4,3*ell*ell))/16**(2*(l+1))
        assert squared_root_gap_leq(nxt,up/256,c)
        vals.append(dict(depth=l,
            inherited_energy_upper_decade=pl.decade_upper(up) if up else None,
            contraction_defect_squared_upper_decade=pl.decade_upper(c),
            inherited_energy_floor_ppb=pl.floors(up)))
    return vals


def late_birth(B):
    N=2*B
    p=max(p for p in range(2*B+1,4*B) if pl.isprime(p))
    t=(p+1)//2; L=N-t+1
    raw=wc.history(B)
    other=wc.history(B,{t:(p//2,p)})
    z=[(raw[7][n+1]/16)%1 for n in range(B,N)]
    zm=[(other[7][n+1]/16)%1 for n in range(B,N)]
    assert z[:B-L]==zm[:B-L]
    for n in range(1,N+1):
        H=lcm(3,*(2*j-1 for j in range(1,n+1)))
        assert ((other[6][n]-raw[6][n])*H).denominator==1
    diff=abs(wc.action(z)-wc.action(zm))
    bound=F(8*L*(L+1),B**2)
    assert diff<=bound
    return dict(prime=p,birth=t,affected_clocks=L,
                action_change_upper_ppb=pl.ceilppb(diff),
                causal_exposure_bound_upper_ppb=pl.ceilppb(bound))


def record(xs):
    G,D=folded_gram(xs)
    P=sums(G);B=len(G)
    mid=B//2
    left=meanenergy(P,D,0,mid);right=meanenergy(P,D,mid,B)
    root=meanenergy(P,D,0,B)
    alpha=F(mid,B)
    defect=root-alpha**2*left-(1-alpha)**2*right
    direct=2*F(rect(P,0,mid,mid,B),D*B*B)
    assert defect==direct
    f=gram_action(P,D)
    levels=[]
    for L in (0,1,2,3,4):
        coarse,resid,rin,ell=temporal(P,D,L)
        assert squared_root_gap_leq(f,coarse,resid)
        levels.append(dict(level=L,max_block=ell,
          coarse_action_floor_ppb=pl.floors(coarse),
          detail_action_upper_ppb=pl.ceilppb(resid),
          rigorous_detail_contraction_bound_upper_ppb=pl.ceilppb(F(ell,B)**2*rin)))
    return dict(full_action_floor_ppb=pl.floors(f),
      root_energy_floor_ppb=pl.floors(root),left_energy_floor_ppb=pl.floors(left),
      right_energy_floor_ppb=pl.floors(right),
      recursive_mixed_defect_floor_ppb=pl.floors(defect),
      temporal_levels=levels,radial_levels=radial(xs,4))


def receipt():
    out=[]
    for B in (16,32,64,128,256):
        ps,M,z,shadow=hi.phase_rows(B)
        poles=wc.isolated(2*B)
        bounds=wc.low_polynomial(16**B,poles)
        d=max((i for i,x in enumerate(bounds) if x<=F(1,10**6)),default=-1)
        out.append(dict(B=B,isolated_primes=len(poles),
           low_order_recursive_defect_certified_below_1e_minus_6=d,
           whole_word_reference_tv_upper_decade=pl.decade_upper(wc.tv_bound(16**B,poles)),
           late_birth=late_birth(B),literal=record(z),null_preserving_shadow=record(shadow)))
    return out


if __name__=='__main__':
    print(json.dumps(receipt(),indent=2))
