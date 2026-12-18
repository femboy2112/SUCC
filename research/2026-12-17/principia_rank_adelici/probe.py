"""Exact null-compatible rank matrix and common-carrier receipts."""
from fractions import Fraction as F
from math import gcd, lcm, isqrt
from itertools import product
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location(
    'va_parent',Path(__file__).resolve().parent.parent/'principia_vacui_adelici/probe.py')
va=importlib.util.module_from_spec(spec)
spec.loader.exec_module(va)
pl=va.pl


def bank(B):
    ps=tuple(p for p in range(max(5,B+1),2*B) if pl.isprime(p))
    M=1
    for p in ps:
        M*=p
    return ps,M


def literal(B):
    # Positive P and independent Q, all exact; selected anchor retained.
    U=C=F()
    H=1
    rows=[]
    for n in range(1,2*B+1):
        U=16*U+pl.r(n)
        H=lcm(H,3,2*n-1)
        C=F((H*U)//1,H)
        rows.append((U%1,C%1,U-C,H))
    return rows


def crt_marks(B,y,ps,M):
    return {(p+1)//2:(y*pow(pow(16,B-(p+1)//2,p)*(M//p),-1,p)%p,p)
            for p in ps}


def verify_shadow(B,y,ps,M):
    """Verify offset at B, exact null unchanged and unchanged full anchors."""
    marks=crt_marks(B,y,ps,M)
    X=F()
    rows=literal(B)
    for n,(P,Q) in enumerate(va.raw_null(B)):
        if not n:
            continue
        X=16*X
        if n in marks:
            j,p=marks[n]
            X+=F(j,p)
        H=rows[n-1][3]
        assert (P+X)-(Q+X)==P-Q
        assert H*X%1==0
        assert (H*(P+X)%1)/H==rows[n-1][2]
        if n>=B:
            assert X%1==F(y*pow(16,n-B,M)%M,M)
    return X


def floor_sum(n,m,a,b):
    """Sum floor((a*i+b)/m), 0<=i<n. Euclidean descent, signed a,b allowed."""
    assert n>=0 and m>0
    ans=0
    while True:
        qa,a=divmod(a,m)
        qb,b=divmod(b,m)
        ans+=qa*n*(n-1)//2+qb*n
        y=a*n+b
        if y<m:
            return ans
        n,b=divmod(y,m)
        m,a=a,m


def ceil(x):
    return -((-x)//1)


def rank_length(x,M,t):
    u=M*x
    j=u//1
    alpha=(u-j)/M
    return j, min(M,max(0,ceil(M*(t-alpha))))


def rank_intersection(M,A,c,L,R):
    return floor_sum(L,M,A,c)-floor_sum(L,M,A,c-R)


def rank_second(xs,M,t):
    """Exact mean squared rank discrepancy via pair counting, not samples."""
    N=len(xs)
    rows=[rank_length(x,M,t) for x in xs]
    c1=sum(L for j,L in rows)
    c2=c1
    for n,(j,L) in enumerate(rows):
        A=1
        for k,R in rows[n+1:]:
            A=16*A%M
            c2+=2*rank_intersection(M,A,k-A*j,L,R)
    return F(c2,M*N*N)-2*t*F(c1,M*N)+t*t


def green_second(xs,M):
    """Exact mean Green energy via Bernoulli multiplication."""
    N=len(xs)
    D=lcm(*(x.denominator for x in xs))
    r=[int(D*x) for x in xs]
    total=N*M*M*D*D
    for n,x in enumerate(r):
        A=1
        for y in r[n+1:]:
            A=16*A%M
            g=gcd(M,A-1)
            u=((M//g)*(x-y))%D
            total+=2*g*g*(6*u*u-6*u*D+D*D)
    return F(total,6*D*D*M*M*N*N)


def folded_action_mean(zs,M):
    """Exact all-label historical action using odd primitive multiplication."""
    B=len(zs)
    D=lcm(*(x.denominator for x in zs))
    rows=[[int(x*D)*a%D for a in (1,2,4,8)] for x in zs]
    coeff=[]
    A=1
    for d in range(B):
        gs=[[gcd(M,s-t*A) for t in (1,2,4,8)] for s in (1,2,4,8)]
        coeff.append([[(g*g,M//g) for g in row] for row in gs])
        A=A*16%M
    total=0
    for n in range(B):
        for m in range(n,B):
            weight=(B-m)*(1 if n==m else 2)
            acc=0
            for i,x in enumerate(rows[n]):
                for j,y in enumerate(rows[m]):
                    g2,mul=coeff[m-n][i][j]
                    u=(mul*(x-y))%D
                    acc+=g2*(D-4*min(u,D-u))
            total+=weight*acc
    return F(total,4*D*M*M*B**3)


def direct_green(xs):
    N=len(xs)
    D=lcm(*(x.denominator for x in xs))
    r=sorted(int(D*x) for x in xs)
    return F(1,6)+F(2*(N*sum(x*x for x in r)-sum(r)**2),N*N*D*D)-F(2*sum((2*i+1-N)*x for i,x in enumerate(r)),N*N*D)


def horizons(M):
    # Take K=16^L and ensure (1+16^L)K<M.
    K,L=1,0
    while (16*K+1)*16*K<M:
        K*=16
        L+=1
    return K,L


def signedrep(x,M):
    x%=M
    return x if 2*x<=M else x-M


def coefficient_bound(M,B):
    K,L=horizons(M)
    if not L:
        return F(1)
    blocks=(B+L-1)//L
    return min(F(1), F(8*blocks,15*B)+F(1,2*K))


def matrix_check(M,B):
    K,L=horizons(M)
    assert L>=1
    # rational majorant, exact centered representatives, ALL nonzero
    # characters for these calibration moduli.
    inv=pow(16,-1,M)
    for j in range(1,M):
        r=j
        vals=[]
        for _ in range(B):
            vals.append(abs(signedrep(r,M)))
            r=r*inv%M
        for start in range(0,B,L):
            small=[x for x in vals[start:start+L] if x<=K]
            assert sum((F(1,x) for x in small),F())<=F(16,15)
        assert sum((F(1,2*x) for x in vals),F())/B<=coefficient_bound(M,B)


def shadow_y(B,M):
    # Approximate the completed BBP endpoint with a source-only rational
    # prefix. N=3B+8 pays the real tail by the positive pole bound.
    N=3*B+8
    V=F()
    for n in range(1,N+1):
        V=16*V+pl.r(n)
    z=(V/16**(N-B))%1
    y=(-((M*z+F(1,2))//1))%M
    return y or 1


def arc_count(xs,t):
    return sum(min(x,1-x)<t/2 for x in xs)


def shifted(xs,M,y):
    return [(x+F(y*pow(16,n,M)%M,M))%1 for n,x in enumerate(xs)]


def low_bound(ps,d):
    # 1/product omitted times 2^|A|; exact truncated binomial polynomial.
    coeff=[1]
    den=1
    for p in ps:
        old=coeff
        coeff=old+[0]
        for j,x in enumerate(old):
            coeff[j+1]+=2*p*x
        den*=p
    return F(sum(coeff[:d+1]),den)


def order_receipt(B,ps,M):
    gmax=1
    max_count=0
    for h in range(1,4*B+4):
        g=gcd(M,pow(2,h,M)-1)
        gmax=max(gmax,g)
        max_count=max(max_count,sum(g%p==0 for p in ps))
    return gmax,max_count


def receipt():
    out=[]
    for B in (16,32,64,128,256):
        ps,M=bank(B)
        assert M>1
        rows=literal(B)[B-1:2*B-1]
        xs=[r[0] for r in rows]
        vs=[r[1] for r in rows]
        assert all(H%M==0 for _,_,_,H in rows)
        y=shadow_y(B,M)
        verify_shadow(B,y,ps,M)
        # Independent direct rational estimates, including full exact
        # all-label second moment for an exponentially large bank.
        r2=rank_second(xs,M,F(1,2))
        j2=green_second(vs,M)
        obs=direct_green(vs)
        shadow=shifted(vs,M,y)
        zs=pl.literal(B)[1][B:2*B]
        Amean=folded_action_mean(zs,M)
        Aactual=sum(map(sum,pl.action(zs)))
        Ashadow=sum(map(sum,pl.action(shifted(zs,M,y))))
        K,L=horizons(M)
        gmax,max_count=order_receipt(B,ps,M)
        low=low_bound(ps,len(ps)//2)
        out.append(dict(B=B,primes=len(ps),carrier_bits=M.bit_length(),
             block_length=L, max_resonant_common_primes=max_count,
             all_pair_projection_bound_decade=pl.decade_upper(F(gmax*gmax,4*M*M)),
             history_trace_deviation_decade=(pl.decade_upper(abs(Amean-F(B+1,2*B*B))) if Amean!=F(B+1,2*B*B) else None),
             uniform_offdiag_bound_ppb=pl.ceilppb(coefficient_bound(M,B)),
             selected_half_rank_ppb=pl.floors(F(sum(x<F(1,2) for x in xs),B)-F(1,2)),
             all_label_half_rank_mse_ppb=pl.ceilppb(r2),
             all_label_green_mean_ppb=pl.ceilppb(j2),
             all_label_history_mean_ppb=pl.ceilppb(Amean),
             literal_history_ppb=pl.floors(Aactual),
             shadow_history_ppb=pl.floors(Ashadow),
             literal_green_ppb=pl.floors(obs),
             locked_arc_literal_excess_ppb=pl.floors(F(arc_count(vs,F(1,8)),B)-F(1,8)),
             locked_arc_shadow_excess_ppb=pl.floors(F(arc_count(shadow,F(1,8)),B)-F(1,8)),
             low_half_order_bound_decade=pl.decade_upper(low),
             shadow_green_ppb=pl.floors(direct_green(shadow))))
    return out


if __name__=='__main__':
    print(json.dumps(receipt(),indent=2))
