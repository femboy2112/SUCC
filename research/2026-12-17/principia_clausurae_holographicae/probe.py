"""Exact zero-root winding screen and reference capacity receipts."""
from fractions import Fraction as F
from math import lcm,prod,comb
from itertools import product,combinations
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location('do_parent',
    Path(__file__).resolve().parent.parent/'principia_rigoris_obscuri/probe.py')
do=importlib.util.module_from_spec(spec)
spec.loader.exec_module(do)
hi=do.hi; ar=do.ar; pl=do.pl
E=(1,2,4,8)
SCALE=10**9


def raw_conductor(N):
    return lcm(*(p for j in range(1,N+1) for p in (8*j-7,8*j-3,2*j-1,4*j-1)))


def isolated(N):
    return tuple(p for p in range(4*N+1,8*N-2) if p%4==1 and pl.isprime(p))


def pole(p):
    return ((p+7)//8,4) if p%8==1 else ((p+3)//8,-1)


def history(B,marks=None):
    N=2*B
    D=raw_conductor(N)
    U=F(); H=1
    raw=[U]; cofactor=[U]
    a=0
    for j in range(1,N+1):
        r=pl.r(j)
        if marks and j in marks:
            k,p=marks[j]; r+=F(k,p)
        assert (D*r).denominator==1
        U=16*U+r
        H=lcm(H,3,2*j-1)
        C=F((H*U)//1,H)
        raw.append(U);cofactor.append(C)
        if j>B:
            a=(16*a+int(D*r))%16**B
    A=int(D*U); R=16**B
    assert (D*U).denominator==1 and A%R==a
    k=A%D; m=(A-k)//D
    w=(a-k)*pow(D,-1,R)%R
    assert w==m%R and m==U//1==cofactor[-1]//1
    return D,A,a,k,w,m,raw,cofactor


def word_rows(B,w):
    return [F(w%16**r,16**r) for r in range(B,0,-1)]


def action(xs):
    B=len(xs)
    D=lcm(*(x.denominator for x in xs))
    cuts=[[s*int(x*D)%D for s in E] for x in xs]
    total=0
    for n,row in enumerate(cuts):
        for m in range(n,B):
            exposure=(1 if n==m else 2)*(B-m)
            for u,v in product(row,cuts[m]):
                d=(u-v)%D
                total+=exposure*(D-4*min(d,D-d))
    return F(total,4*D*B**3)


def transport(B,data):
    D,A,a,k,w,m,raw,cofactor=data
    N=2*B
    z=[(cofactor[n+1]/16)%1 for n in range(B,N)]
    W=word_rows(B,w)
    err=[]
    for n in range(B,N):
        r=N-n
        tail=sum((pl.r(j)/16**(j-n) for j in range(n+2,N+1)),F())
        anchor=(raw[n+1]-cofactor[n+1])/16
        frac=(raw[N]%1)/16**r
        assert F(m,16**r)-cofactor[n+1]/16==tail+anchor-frac
        err.append(tail+anchor+frac)
    bound=F(120,B**3)*sum(e*sum(N-max(n,j) for j in range(B,N))
                              for n,e in zip(range(B,N),err))
    act=action(z); word=action(W)
    assert abs(act-word)<=bound
    return dict(full_action_floor_ppb=pl.floors(act),
                winding_action_floor_ppb=pl.floors(word),
                actual_transfer_error_upper_ppb=pl.ceilppb(abs(act-word)),
                rigorous_transfer_bound_upper_ppb=pl.ceilppb(bound))


def crt(congs):
    a=0; m=1
    for b,n in congs:
        a+=m*((b-a)*pow(m,-1,n)%n)
        m*=n
    return a,m


def winding_count(R,D0,ps,k0,a,v):
    """Exact inclusion-exclusion for the unit-conditioned word bank."""
    M=prod(ps)
    D=D0*M
    # w = (a-k0-D0*j)/D mod R.
    jv=(a-k0-D*v)*pow(D0,-1,R)%R
    count=0
    for i in range(len(ps)+1):
        for T in combinations(ps,i):
            congs=[(jv,R)]+[(-k0*pow(D0,-1,p)%p,p) for p in T]
            j,g=crt(congs)
            count+=(-1)**i*(0 if j>=M else 1+(M-1-j)//g)
    return count


def tv_bound(R,ps):
    return min(F(1),F(R*2**len(ps),2*prod(p-1 for p in ps)))


def low_bound(R,ps):
    m=len(ps); d=m//4
    return sum(comb(m,j)*2**j*4*tv_bound(R,ps[:m-j]) for j in range(d+1))


def low_polynomial(R,ps):
    coeff=[1]
    for p in ps:
        old=coeff
        coeff=old+[0]
        for j,x in enumerate(old):
            coeff[j+1]+=(p-1)*x
    running=0
    scale=F(2*R*2**len(ps),prod(p-1 for p in ps))
    bounds=[]
    for c in coeff:
        running+=c
        bounds.append(scale*running)
    return bounds


def tail_receipt(n,T=32):
    # Exact lower and upper endpoint for virtual tail of all future forces.
    s=sum((pl.r(n+j)/16**j for j in range(1,T+1)),F())
    remainder=F(1,15*16**T*(n+T+1)**2)
    return pl.floors(n*n*s),pl.ceilppb(n*n*(s+remainder))


def receipt():
    out=[]
    for B in (16,32,64,128,256):
        N=2*B; R=16**B
        raw=history(B); D,A,a,k,w,m,_,_=raw
        ps=isolated(N); M=prod(ps)
        for p in ps:
            j,c=pole(p)
            assert D%p==0 and (D//p)%p!=0
            assert A%p==(D//p)*c*pow(16,N-j,p)%p!=0
        common,Mcom=ar.bank(B)
        y=ar.shadow_y(B,Mcom)
        ar.verify_shadow(B,y,common,Mcom)
        marks=ar.crt_marks(B,y,common,Mcom)
        alt=history(B,marks)
        assert alt[2]==a
        assert all((alt[1]-A)%p==0 for p in ps)
        assert alt[3]!=k
        assert all((alt[6][i]-raw[6][i])*
                   lcm(3,*(2*j-1 for j in range(1,i+1)))%1==0
                   for i in range(1,N+1))
        lo,up=tail_receipt(B)
        t=tv_bound(R,ps)
        poly=low_polynomial(R,ps)
        low=min(low_bound(R,ps),poly[len(ps)//4])
        certified=max((i for i,x in enumerate(poly) if x<=F(1,10**6)),default=-1)
        out.append(dict(B=B,isolated_primes=len(ps),bank_bits=M.bit_length(),
            winding_bits=4*B,raw_conductor_bits=D.bit_length(),
            whole_word_reference_tv_upper_decade=pl.decade_upper(t),
            low_quarter_order_winding_bound_upper_decade=pl.decade_upper(low),
            max_order_certified_pointwise_below_1e_minus_6=certified,
            fixed_order_four_bound_upper_decade=pl.decade_upper(poly[min(4,len(ps))]),
            uniform_winding_action_exact_ppb_floor=pl.floors(F(B+1,2*B*B)),
            scaled_virtual_tail_lower_ppb=lo,scaled_virtual_tail_upper_ppb=up,
            shadow_same_recent_binary_report=(alt[2]==a),
            shadow_same_isolated_prime_marks=all((alt[1]-A)%p==0 for p in ps),
            shadow_same_full_odd_report=(alt[3]==k),
            shadow_same_winding_word=(alt[4]==w),
            literal=transport(B,raw),null_preserving_shadow=transport(B,alt)))
    return out


if __name__=='__main__':
    print(json.dumps(receipt(),indent=2))
