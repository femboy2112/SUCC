"""Exact geometry-first complementary seed/CRT calibration, not a normality test."""
import gzip
import hashlib
import importlib.util
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)
from observational_succ.duck_bbp import forcing, tail_interval
sp = importlib.util.spec_from_file_location("pa", HERE.parent / "principia_praevalentiae_arithmeticae" / "probe.py")
pa = importlib.util.module_from_spec(sp)
sp.loader.exec_module(pa)
cs = pa.cs
b = 16


def ceildiv(a, d):
    return -(-a // d)


def sqrtceil(a):
    x = math.isqrt(a)
    return x + (x*x != a)


def circle(n):
    """Unit-radius Euclidean circumference bracket, no BBP, pi or trig input."""
    if type(n) is not int or n < 0:
        raise ValueError("n must be a nonnegative integer")
    P = 3*n+20
    S = 1 << P
    a = d = S
    m = 4
    for _ in range(n):
        a = S*a // (S+sqrtceil(S*S+a*a))
        d = ceildiv(S*d, S+math.isqrt(S*S+d*d))
        m *= 2
        assert 0 < a <= d <= S and d-a <= 8
    low = F(2*m*a, sqrtceil(S*S+a*a))
    high = F(2*m*d, S)
    assert 0 < high-low < F(5, 4**n)
    return dict(n=n, bits=P, sides=m, tangent=[F(a,S),F(d,S)],
                circumference=[low,high], normalized=[low/32,high/32])


def normalize(n):
    return circle(n)["normalized"]


def signed_source(J):
    a, upper = tail_interval(0, J)
    delta = upper-a
    c1,c2 = cs.correction(J)
    return a, upper, delta, a+delta*max(F(),1-c1), a+delta*min(F(1),1-c1+c2)


def envelope(J):
    """ES protected packet at cut J; reconstruct from effective original poles."""
    L = math.lcm(*(d for u in range(1,J+1) for d in (8*u-7,2*u-1,8*u-3,4*u-1)),
                 *(15*d for d in (8*J+1,2*J+1,8*J+5,4*J+3)))
    pmarks=[]
    for p in pa.primes(8*J):
        if p<=5: continue
        if p%4==1 and 2*(J+1)<p<=8*J:
            t,c=pa.birth(p)
        elif p%4==3 and 3*p>8*J+6 and p<=4*J:
            t,c=(p+1)//4,F(-1,2)
        else: continue
        assert t<=J and L%p==0 and L%(p*p)!=0
        c=F(c)
        # Verify the ORIGINAL signed pole lanes through the tail-correction tick.
        hits=[]
        for u in range(1,J+2):
            for d,w in ((8*u-7,F(4)),(2*u-1,F(-1,2)),(8*u-3,F(-1)),(4*u-1,F(-1,2))):
                if d%p==0:
                    hits.append((u,d,w))
        assert hits==[(t,p,c)]
        residue=c.numerator*pow(c.denominator,-1,p)*pow(pow(b,t,p),-1,p)%p
        pmarks.append(dict(p=p,t=t,c=c,residue=residue))
    P=math.prod(z["p"] for z in pmarks)
    M=L//P
    assert L==P*M and math.gcd(P,M)==1 and M%2
    return L,P,M,pmarks


def dyadic(J):
    D=b**J
    u=0
    for t in range(1,J+1):
        r=forcing(t)
        u=(b*u+r.numerator*pow(r.denominator,-1,D))%D
    r=forcing(J+1)/15
    u=(u+r.numerator*pow(r.denominator,-1,D))%D
    return F(u,D)


def lattice_interval(lo,hi,base,M):
    assert lo<=hi and M>=1
    return [cs.ceil(M*(lo-base)),cs.floor(M*(hi-base))]


def decode(J):
    L,P,M,marks=envelope(J)
    tw=dyadic(J)
    base=(tw+sum((F(z["residue"],z["p"]) for z in marks),F()))%1
    # Independent circle geometry to the natural chronology scale, not a BBP prefix.
    n=2*J+(J+1).bit_length()+8
    geom=circle(n)
    gl,gh=geom["normalized"]
    delta=forcing(J+1)/F(15*b**J)
    c1,c2=cs.correction(J)
    lo=gl+delta*max(F(),c1-c2)
    hi=gh+delta*min(F(1),c1)
    z0,z1=lattice_interval(lo,hi,base,M)
    assert z0==z1 and hi-lo<F(1,M)
    decoded=base+F(z0,M)
    # Direct source audit ONLY after decoding, including every original lane.
    a,upper,_,src_lo,src_hi=signed_source(J)
    assert decoded==upper and gl<=src_hi and src_lo<=gh
    assert F(pa.cs.gi.crt(upper)[1],pa.cs.gi.crt(upper)[0])==tw
    for z in marks:
        assert pa.primary(upper,z["p"])==z["residue"]
    lanes=[]
    for off,w in ((1,4),(4,-2),(5,-1),(6,-1)):
        partial=sum((F(w,(8*(t-1)+off)*b**t) for t in range(1,J+1)),F())
        upper_add=F(w,(8*J+off)*15*b**J)
        lanes.append(dict(offset=off,weight=w,partial=partial,upper_add=upper_add))
    assert sum(z["partial"] for z in lanes)==a
    assert sum(z["upper_add"] for z in lanes)==delta
    # The unwrapped candidate +1/M is excluded, not merely mod 1.
    assert not lo<=decoded+F(1,M)<=hi
    assert not lo<=decoded-F(1,M)<=hi
    shift_range=lattice_interval(gl-src_hi,gh-src_lo,F(),M)
    assert shift_range==[0,0]
    return dict(J=J,L=L,P=P,M=M,marks=marks,dyadic=tw,base=base,geometry=geom,
                gamma=[c1,c2],delta=delta,screen=[lo,hi],lattice=[z0,z1],selected=decoded,
                direct_audit=upper,source=[src_lo,src_hi],shift_range=shift_range,
                lanes=lanes,complementary_lift=decoded-base,
                rejected=[decoded-F(1,M),decoded+F(1,M)])


def nearzero(B,k):
    cuts=pa.cut_schedule(B,k)
    pp=pa.prime_band(B,k,cuts)
    J=cuts[B]
    primes=[p for p in pa.primes(8*J-3) if p>2 and p not in pp and
            (p%4==1 or (p%4==3 and p<=4*J-1))]
    Q=math.prod(primes)
    raw=math.lcm(*(d for t in range(1,J+1) for d in (8*t-7,2*t-1,8*t-3,4*t-1)))
    assert raw%Q==0 and math.gcd(Q,2*math.prod(pp))==1
    m=b**k-1
    # Geometric reference is independent of source prefix. Round down to a
    # radix-terminating target at depth T, then down to a seed in raw envelope.
    n=(Q.bit_length()+1)//2+8
    geom=circle(n)
    gl,gh=geom["normalized"]
    assert gh-gl<F(1,Q)
    T=B+ceildiv(8*B.bit_length(),4)+k+8
    assert B<T<2*B
    target=F(cs.floor(b**T*gl),b**T)
    seed=F(cs.floor(Q*(target-gh)),Q)
    assert seed<0 and -seed < F(1,b**T)+F(2,Q)
    # All possible actual source values inside geometry bracket give the lock.
    assert max(abs(gl+seed-target),abs(gh+seed-target))<F(2,Q)
    M=cs.power_floor(B)[1]
    rho=F(1,M)
    lock=F(2*m*b**(2*B),Q)+F(64,B*B)
    assert lock<rho
    a,up,delta,lo,hi=signed_source(J)
    # A certified lower margin on the entry upper signed endpoint.
    # Derived analytically in PC-04, not dependent on source deep audit.
    margin=delta*F(15,16*(8*J+1)**3)
    assert -seed < margin
    assert lo+seed<=gl<=gh<=hi+seed
    shifts=lattice_interval(gl-hi,gh-lo,F(),Q)
    assert shifts[0]<=seed*Q<=shifts[1] and shifts[0]<=0<=shifts[1]
    assert m*b**B*(-seed) < F(1,B*B)
    # Full independent BBP audit; no digits used to choose seed or target.
    depth=max(2*B+k+24,ceildiv(Q.bit_length(),4)+5)
    aa,az=tail_interval(0,depth)
    assert gl<=aa<=az<=gh
    anchors=[]
    for j in (T,T+1,(T+2*B)//2,2*B-1):
        cut=cuts[j]
        _,u,_,l,h=signed_source(cut)
        for i in sorted({T,max(T,j-1)}-{j}):
            q=m*(b**j-b**i)
            x=q*u;y=x+q*seed
            assert cs.gi.crt(x)[:2]==cs.gi.crt(y)[:2]
            for p in pp:
                assert pa.primary(x,p)==pa.primary(y,p)==pa.R(p,m,i,j)
            interval=[q*(l+seed),q*(h+seed)]
            assert cs.contacts(*interval,rho)==(1,1)
            anchors.append(dict(i=i,j=j,J=cut,q=q,raw=x,mutated=y,
                                crt_original=cs.gi.crt(x),crt_mutated=cs.gi.crt(y),
                                primary=[pa.primary(x,p) for p in pp],interval=interval))
    suffix=2*B-T
    return dict(B=B,k=k,J=J,T=T,Q=Q,Q_primes=primes,active=pp,seed=seed,target=target,
                geometry=geom,source_entry=[lo,hi],entry_margin=margin,entry_shift_range=shifts,
                source_deep=[aa,az],fine_depth=depth,lock_bound=lock,radius=rho,
                nearzero_bound=F(1,b**T)+F(2,Q),amplified_entry=m*b**B*(-seed),
                certain_suffix_pairs=suffix*(suffix-1)//2,anchors=anchors)


def main():
    return dict(scope="independently calibrated one-turn raw origin; wrong-seed controls explicitly marked",
                polygons=[circle(n) for n in (0,8,32,128)],
                decoded=[decode(j) for j in (64,128,256,73,193,511)],
                hostile=[nearzero(512,1),nearzero(768,2)],
                )
def encode(x):
    return json.dumps(x,default=str,sort_keys=True,separators=(",",":"))


if __name__=="__main__":
    print(encode(main()))
