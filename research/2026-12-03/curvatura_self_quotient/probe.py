"""Curvatura III: exact tent/portal recursion and authentic BBP controls.
Standalone Python 3.10+, no external digits or floating-point decisions.
"""
from fractions import Fraction as F
from itertools import product
from math import lcm, prod, isqrt
from random import Random
from collections import deque, Counter
import json


def tent_sum(xs, D, K):
    """Sum (D-K*distance)_+ over all ordered pairs; D>0, K>=2."""
    a=sorted(xs); N=len(a); ext=a+[x+D for x in a]; P=[0]
    for x in ext: P.append(P[-1]+x)
    total=N*D; j=1
    for i,x in enumerate(a):
        j=max(j,i+1)
        while j<i+N and K*(ext[j]-x)<D: j+=1
        k=j-i-1
        total+=2*(k*D-K*(P[j]-P[i+1]-k*x))
    return total


def slow(xs,D,K):
    return sum(max(0,D-K*min(abs(x-y),D-abs(x-y))) for x in xs for y in xs)


def g(x,D,K):
    x%=D; return max(0,D-K*min(x,D-x))


def synthetic():
    point_checks=stationary=quotients=origin_checks=0
    rng=Random(20261203)
    for D in range(2,18):
        for b in (2,4,16):
            for _ in range(16):
                xs=[rng.randrange(D) for _ in range(1+rng.randrange(9))]
                for m in range(4):
                    K=2*b**m; J=tent_sum(xs,D,K)
                    assert J==slow(xs,D,K)
                    assert b*tent_sum(xs,D,K*b)>=J
                    direct=sum(g(b*(x-y),D,K)-g(x-y,D,K*b) for x in xs for y in xs)
                    assert direct>=0
                    assert direct==tent_sum([b*x%D for x in xs],D,K)-tent_sum(xs,D,K*b)
                    point_checks+=1
    for D in range(3,64,2):
        for b in (2,4,16):
            for x in range(D):
                xs=[x]; y=b*x%D
                while y!=x: xs.append(y); y=b*y%D
                assert sorted(xs)==sorted(b*y%D for y in xs)
                J=[tent_sum(xs,D,2*b**m) for m in range(5)]
                P=[tent_sum([b*y%D for y in xs],D,2*b**m)-J[m+1] for m in range(4)]
                assert all(P[m]==J[m]-J[m+1]>=0 for m in range(4))
                assert J[0]==sum(P)+J[-1]
                assert b*J[1]>J[0]  # finite invariant orbit cannot be Haar
                for z in (F(1,2),F(3,2),F(2)):
                    I=sum(z**m*J[m] for m in range(4)); A=sum(z**m*P[m] for m in range(4))
                    assert (1-z)*I==J[0]-z*A-z**4*J[4]
                    quotients+=1
                stationary+=1
    # Method-separated origin averaging: exact cell masses on each open interval.
    for D,b,m in product(range(2,10),(2,4),(0,1)):
        for _ in range(4):
            xs=[rng.randrange(D) for _ in range(1+rng.randrange(9))]; N=len(xs)
            K=2*b**m; L=lcm(D,b*K); sums=[0,0]; residual=F(0)
            for t in range(L):
                a=[(2*L*x//D-(2*t+1))%(2*L) for x in xs]
                c=Counter(K*x//(2*L) for x in a); f=Counter(b*K*x//(2*L) for x in a)
                sums[0]+=sum(v*v for v in c.values()); sums[1]+=sum(v*v for v in f.values())
                residual+=b*sum((F(f[i*b+j])-F(v,b))**2 for i,v in c.items() for j in range(b))
            J=F(tent_sum(xs,D,K),D*N*N); J1=F(tent_sum(xs,D,b*K),D*N*N)
            assert (J,J1)==tuple(F(v,L*N*N) for v in sums)
            assert b*J1-J==residual/(L*N*N); origin_checks+=1
    # Equality at a single scale is not sufficient without invariance.
    for b in (2,4,16):
        D=2*b; xs=list(range(D))
        assert b*tent_sum(xs,D,2*b)==tent_sum(xs,D,2)
        assert len(set(b*x%D for x in xs))==2<D
    # Periodic de Bruijn binary 0011: balanced 2-words but positive averaged gap.
    assert 2*tent_sum([3,6,12,9],15,4)>tent_sum([3,6,12,9],15,2)
    # Locked orbit: zero portal flux, full trapped mass.
    assert tent_sum([0,0,0],7,32)==63
    assert tent_sum([0,0,0],7,32)-tent_sum([0,0,0],7,512)==0
    # Distinct raw points can converge to a locked weak limit.
    for D in (101,10001):
        assert F(tent_sum([0,1],D,32),4*D)==1-F(16,D)
    return dict(point_portal_checks=point_checks,stationary_orbit_models=stationary,finite_resolvent_checks=quotients,translated_partition_checks=origin_checks)


def r(n): return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
def reduced(n): return F(120*n*n-89*n+16,(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))
def tail_pair_bound(i,j,d):
    return F(384*d*(j-i),prod(8*i+k for k in range(1,5)))
def shift_bound(B,N,p,d):
    return F(384*d*p*(N*N-1),3*N*prod(8*B+k for k in range(1,5)))
def interval(x,scale=10**6):
    a=x.numerator*scale; k,s=divmod(a,x.denominator)
    return [k,k+(s!=0)]


def prime_sieve(n):
    a=bytearray(b'\x01')*(n+1); a[:2]=b'\x00\x00'
    for p in range(2,isqrt(n)+1):
        if a[p]: a[p*p:n+1:p]=b'\x00'*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if a[p]]


def source():
    # Same fixtures as the initial timed-out exact big-integer pair probe.
    d=16; Bs=(64,256,1024,4096,8192); end=2*max(Bs)+d+4; Q=2**80
    rs=[F(0)]+[r(n) for n in range(1,end+1)]
    assert all(rs[n]==reduced(n) and rs[n].denominator%2 for n in range(1,end+1))
    D=lcm(*(x.denominator for x in rs)); x=0; buf=deque([0]); small=F(0)
    raw={}; grids={p:[] for p in (0,1,4)}; previous=deque(maxlen=5)
    recurrence_checks=0; Gtot={}; prevG={}
    pairs=[(B,B+o*B//4) for B,o in product((32,64,128,256),(1,2,3))]
    keep=set(range(64,133))|{n for pair in pairs for n in pair}
    needed={p:{n:(B,j,len(range(B,2*B,p))) for B in Bs for j,n in enumerate(range(B,2*B,p))} for p in (1,4)}
    # Only O(1) large residues are retained, plus selected exact witnesses.
    for n,f in enumerate(rs[1:],1):
        x=(16*x+f.numerator*(D//f.denominator))%D
        if n<=128:
            small=(16*small+reduced(n))%1
            assert small.numerator*D==x*small.denominator
        buf.append(x)
        if n<d: continue
        t=n-d; y=(x-buf.popleft())%D
        if t in keep: raw[t]=y
        for p in grids: grids[p].append(((16**p*y)%D)*Q//D)
        previous.append(y)
        for p in (1,4):
            start=t-p
            if start not in needed[p]: continue
            B,j,N=needed[p][start]
            h=sum(16**(p-k)*(rs[start+d+k]-rs[start+k]) for k in range(1,p+1))
            assert h<0 and D%h.denominator==0
            G=h.numerator*(D//h.denominator)
            assert (16**p*previous[-p-1]+G)%D==y
            key=(B,p)
            if j: assert prevG[key]<G
            prevG[key]=G
            Gtot[key]=Gtot.get(key,0)+2*(2*j-N+1)*G
            recurrence_checks+=1
    tail_checks=0
    for i,lag,d0 in product((17,97,257),(1,7,29),(1,16,31)):
        j=i+lag
        h=sum((r(i+k)-r(i+d0+k)-r(j+k)+r(j+d0+k))/16**k for k in range(1,10))
        assert 0<h<tail_pair_bound(i,j,d0); tail_checks+=1
    out=[]; slow_checks=0; exact_enclosures=0
    for B,p in product(Bs,(1,4)):
        b=16**p; I=list(range(B,2*B,p)); N=len(I)
        a=[grids[0][n] for n in I]; a1=[grids[0][n+p] for n in I]; mul=[grids[p][n] for n in I]
        gdiff=F(Gtot[B,p],N*N*D); eps=shift_bound(B,N,p,d)
        assert 0<=gdiff<=b*eps
        for m in range(3):
            K=2*b**m; norm=N*N*Q
            J=F(tent_sum(a,Q,K),norm); J1=F(tent_sum(a,Q,K*b),norm)
            Jmul=F(tent_sum(mul,Q,K),norm); Jnext=F(tent_sum(a1,Q,K),norm)
            # Grid flooring errors in a pair difference are <1/Q, not 2/Q.
            e=F(K,Q); e1=F(K*b,Q); P=Jmul-J1; E=F(2,N)+K*b*eps
            assert P>=-e-e1 and J>=J1>=F(1,N) and b*J1>=J
            assert abs(Jmul-Jnext)<=K*gdiff+2*e
            assert abs(Jnext-J)<=F(2,N)+2*e
            assert abs(P+J1-J)<=E+2*e
            assert J>=F(1,8*b**m)
            if B<=256:
                for values in (a,mul,a1): assert tent_sum(values,Q,K)==slow(values,Q,K); slow_checks+=1
            if B==64:
                for values,raw_values,K0 in ((a,[raw[n] for n in I],K),(a,[raw[n] for n in I],K*b),(mul,[b*raw[n]%D for n in I],K),(a1,[raw[n+p] for n in I],K)):
                    approx=F(tent_sum(values,Q,K0),norm)
                    exact=F(tent_sum(raw_values,D,K0),N*N*D)
                    assert abs(exact-approx)<=F(K0,Q)
                    exact_enclosures+=1
            # Certified micro-unit intervals for actual raw values, not float estimates.
            lo=max(F(1,N),J-e); hi=min(F(1),J+e)
            surv_lo=max(F(1,N),J1-e1)/hi; surv_hi=min(F(1),(J1+e1)/lo)
            port_lo=max(F(0),P-e-e1)/hi; port_hi=(P+e+e1)/lo
            gap=b*J1-J; gaperr=b*e1+e; diag=F(b-1,N)
            out.append(dict(B=B,p=p,m=m,N=N,gap_micro=[interval(max(F(0),gap-gaperr))[0],interval(gap+gaperr)[1]],offdiag_gap_micro=[interval((gap-gaperr-diag)*N/(N-1))[0],interval((gap+gaperr-diag)*N/(N-1))[1]],J_micro=[interval(lo)[0],interval(hi)[1]],survival_micro=[interval(surv_lo)[0],interval(surv_hi)[1]],portal_micro=[interval(port_lo)[0],interval(port_hi)[1]],balance_error_micro_upper=interval(abs(P+J1-J)+2*e)[1],diagonal_micro=interval(F(1,N))))
    ps=prime_sieve(end*8); witnesses=0
    for i,j in pairs:
        A=(raw[j]-raw[i])%D
        for P in ps:
            if not (8*(i+d)<P<=8*(j+d)-7 and P%4==1 and (16**d-1)%P): continue
            t=(P+7)//8 if P%8==1 else (P+3)//8
            c=4 if P%8==1 else -1
            v=c*pow(16,j+d-t,P)
            if t<=j: v-=c*pow(16,j-t,P)
            assert D%P==0 and D%(P*P)!=0
            inv=pow(D//P,-1,P)
            assert A*inv%P==v%P!=0
            for k in (0,1,15): assert (16*A-k*D)*inv%P==16*v%P
            witnesses+=1
    return dict(source_terms=end,denominator_bits=D.bit_length(),grid_bits=80,fraction_replay=128,tail_partial_checks=tail_checks,source_recurrences=recurrence_checks,slow_tent_checks=slow_checks,raw_enclosure_checks=exact_enclosures,prime_pair_models=len(pairs),prime_witnesses=witnesses,rows=out)


if __name__=='__main__':
    print(json.dumps({**synthetic(),**source()},indent=2))
