"""Exact finite sewing, dimensional and null-cost certificates."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import lcm, gcd, isqrt
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location(
    'pl_parent',Path(__file__).resolve().parent.parent/'principia_pascalis_long_range/probe.py')
pl=importlib.util.module_from_spec(spec)
spec.loader.exec_module(pl)


def sew(H,d,R,c,x,j,l,step=1):
    K=H*d
    return (16*d*x+c+step*j+K*l)%(16*R*K)


def unsew(H,d,R,c,y,step=1):
    K=H*d
    j=(y-c)*pow(step,-1,d)%d
    l=((y-c-step*j)//d)*pow(H,-1,16)%16
    x=((y-c-step*j-K*l)//(16*d))%(R*H)
    return x,j,l


def cofactor(H,d,c,k,j,step=1):
    return (16*d*k+c+step*j)%(H*d)


def integer_history(N):
    U=C=F()
    H=1
    for n in range(1,N+1):
        U=16*U+pl.r(n)
        K=lcm(H,3,2*n-1)
        Y=K*U//1
        q=F(Y,K)-16*C
        c=int(K*q)
        assert c==K*q
        X=H*C
        step=K//lcm(3,2*n-1)
        assert gcd(step,K//H)==1
        y=sew(H,K//H,16**(n-1),c,int(X),0,0,step)
        assert y==Y%(16**n*K)
        assert unsew(H,K//H,16**(n-1),c,y,step)==(int(X)%(16**(n-1)*H),0,0)
        k=int(X)%H
        kn=Y%K
        assert kn==cofactor(H,K//H,c,k,0,step)
        W=(16*(K//H)*k+c-kn)//K
        assert (c-kn)*pow(K,-1,16)%16==W%16
        assert -((kn-c)//(K//H))*pow(H,-1,16)%16==W%16
        yield n,H,K,c,int(X),Y,W
        H=K
        C=F(Y,K)


def poly(radices):
    c=[1]
    for p in radices:
        old=c
        c=old+[0]
        for i,x in enumerate(old):
            c[i+1]+=(p-1)*x
    return c


def powercount(n,p):
    k=0
    while n%p==0:
        k+=1
        n//=p
    return k


def rQ(n):
    h=2*n-1
    return F(2,4*n-3)+F(2,8*n-5)+F(1,2*h)-F(1,2*(8*n-1))


def raw_null(B,seed=F()):
    P=Q=seed
    out=[(P,Q)]
    for n in range(1,2*B):
        P=16*P+pl.r(n)
        Q=16*Q+rQ(n)
        out.append((P,Q))
    return out


def null_primary_check(B):
    rows=raw_null(B)
    marks=pl.births(B)
    for j,p,c in marks:
        for n in range(B,2*B):
            P,Q=rows[n]
            assert pl.primary(Q,p)==0
            expect=0 if n<j else c*pow(16,n-j,p)%p
            assert pl.primary(P-Q,p)==expect
    return len(marks)


def subset_product(ps):
    d=1
    for p in ps:
        d*=p
    return d


def upper_decade(x):
    if x==0:
        return None
    return pl.decade_upper(x)


def block_receipt(B):
    """Bound high-order history RMS under authentic raw Galois ensemble.

    Use the row exposure exactly, d=floor(m/2) in each pair.
    Squared bound includes the bad blocks without asserting cancellation.
    """
    h=B//4
    marks=pl.births(B)
    starts=sorted({B,2*B}|{j for j,_,_ in marks})
    weights=[]
    bad=F()
    low=F()
    for n in range(B,2*B):
        for m in range(n+h,2*B):
            ps=tuple(p for j,p,_ in marks if n<j<=m)
            low=max(low,pl.low_bound(ps,len(ps)//2))
    C=F(1,4)+low
    drift=F()
    for t,end in zip(starts,starts[1:]):
        w=sum(32*(2*B-m)*max(0,m-B-h+1) for m in range(t,end))
        w=F(w,B**3)
        ps=[p for j,p,_ in marks if j==t]
        if end-t>h or not ps:
            bad+=C*w
        else:
            weights.append(w)
            p=max(ps)
            drift+=w*(pl.bound((p,))+low)
    var=C*C*sum((w*w for w in weights),F())
    # Minkowski: ||A||_2 <= sqrt(var)+(drift+bad)
    squared=2*(var+(drift+bad)**2)
    # exact total exposure for all macro pairs
    W=F(sum(32*(2*B-m)*max(0,m-B-h+1) for m in range(B,2*B)),B**3)
    cap=(C*W)**2
    fractional=F(1)
    if marks:
        fractional=1/F(subset_product(p-1 for _,p,_ in marks))
    assert null_primary_check(B)==len(marks)
    return dict(B=B, birth_count=len(marks), max_block=max(y-x for x,y in zip(starts,starts[1:])),
                null_fixed_label_fraction_decade=upper_decade(fractional),
                pointwise_low_bound_decade=upper_decade(low),
                ensemble_high_rms_square_bound_ppb=pl.ceilppb(min(cap,squared)),
                block_variance_bound_ppb=pl.ceilppb(var),
                conditional_drift_bound_ppb=pl.ceilppb(drift),
                bad_exposure_bound_ppb=pl.ceilppb(bad))


def height_check(B):
    seed=pl.shadow(B)
    a=powercount(abs(seed.numerator),2)
    b=powercount(abs(seed.numerator),3)
    assert gcd(seed.denominator,6)==1
    assert seed.denominator*abs(seed)>=2**a*3**b
    # Compare with manufacture of a shadow smaller than 2*16^-B.
    assert seed.denominator > (2**a*3**b*16**B)//2
    return dict(B=B, v2=a,v3=b,seed_den_bits=seed.denominator.bit_length(),
                required_den_bits_lower=((2**a*3**b*16**B)//2).bit_length())


def common_detail(B):
    ps=[p for p in range(2*B-1,4*B-2) if pl.isprime(p) and p>=5]
    mass=F(1)
    for p in ps:
        mass*=F(p-1,p)
    assert 1-mass<=sum((F(1,p) for p in ps),F())
    price=sum((F(p*p-1,12) for p in ps),F())
    return dict(B=B,common_first_births=len(ps),selected_full_detail_ppb=pl.floors(mass),
                uniform_coset_normalized_force_minimum=str(price))


def receipt():
    marks=[]
    radices=[]
    for n,H,K,c,X,Y,W in integer_history(512):
        d=K//H
        if d>1:
            assert pl.isprime(d)
            radices.append(d)
        if n in (1,2,5,14,41,122,365,512):
            a=4*n
            b=powercount(K,3)
            assert a==powercount(16**n*K,2)
            assert b==radices.count(3)
            assert K==subset_product(radices)
            marks.append(dict(n=n,dyadic_depth=a,ternary_depth=b,
                odd_digit_count=len(radices),odd_dimension_bits=K.bit_length(),
                prime_birth=d,winding=W%16,
                lifted_dimension_bits=(16**n*K).bit_length()))
    return dict(native_sewing=marks,
                high_order_ensemble=[block_receipt(B) for B in (16,32,64,128,256)],
                common_selected_full_detail=[common_detail(B) for B in (16,32,64,128,256)],
                shadow_height=[height_check(B) for B in (16,32,64,128)])


if __name__=='__main__':
    print(json.dumps(receipt(),indent=2))
