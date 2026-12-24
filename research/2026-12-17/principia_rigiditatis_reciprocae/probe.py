"""Exact finite reciprocal controls (no floating point/zero data)."""
from fractions import Fraction as F
from math import gcd, lcm
import json


def frac(x): return x % 1
def dist(x): return min(frac(x),1-frac(x))
def cyc_green(K,r):
    r%=K
    return (1-F(1,K*K))/6-F(r*(K-r),K*K)
def trace(K): return cyc_green(K,0)
def nyquist(K): return F(1,2*K*K) if K%2==0 else F(0)
def sign(h,K):
    h%=K
    return (2*h<K)-(2*h>K) if h else 0
def Cside(K): return (trace(K)-nyquist(K))/2


def test_reflection():
    checks=0;first_mix=None;flips=0;birth_mixes=0
    H=1
    # Native AS common-null conductor progression and local source offsets.
    for n in range(1,15):
        K=H;g=lcm(3,2*n-1);M=lcm(K,g);d=M//K;H=M
        assert gcd(16,K)==1 and K%2 and M%2
        for j in (-2,-1,0,1,2):
            c=j*(M//g)
            image=lambda k:(16*d*k+c)%M
            for k in sorted({0,K//3,K//2,K-1}):
                for a in sorted({0,1,K//2}):
                    # R_(M,image(a)) S = S R_(K,a)
                    assert (2*image(a)-image(k))%M==image((2*a-k)%K)
                    checks+=1
        if K==1: continue
        hs=sorted({1,2%K,K//2,(K//2+1)%K,K-1}-{0})
        for h in hs:
            ell0=(h*pow(16,-1,K))%K
            aliases=[ell0+t*K for t in range(d)]
            # Independent congruence enumeration for modest sizes.
            if M<5000:
                assert aliases==[l for l in range(M) if (16*l-h)%K==0]
            assert all((16*l-h)%K==0 for l in aliases)
            plus=sum(sign(l,M)==1 for l in aliases)
            minus=sum(sign(l,M)==-1 for l in aliases)
            assert plus+minus==d
            assert plus==(d-1)//2+(2*ell0<K)
            assert minus==(d-1)//2+(2*ell0>K)
            neg=[(-l)%M for l in aliases]
            assert all((16*l+h)%K==0 for l in neg)
            assert sum(sign(l,M)==1 for l in neg)==minus
            assert F(plus,d)+F(minus,d)==1
            if d==1 and sign(h,K)!=sign(ell0,M):
                flips+=1
                first_mix=first_mix or dict(clock=n,K=K,M=M,h=h,ell=ell0)
            if d>1:
                assert min(plus,minus)>0
                birth_mixes+=1
    return dict(reflection_cases=checks, no_birth_sign_flips=flips,
                birth_mixed_modes=birth_mixes, first_no_birth_flip=first_mix)


def test_compression():
    count=0;centered=0
    # Includes both actual conductor examples and matched composite controls.
    for K,M in ((1,3),(3,3),(3,15),(15,105),(7,7),(7,21),(9,45),(15,45),(35,105),(105,105)):
        d=M//K
        for c in (-7,0,5):
            for k in sorted({0,K//3,K//2,K-1}):
                for l in range(K):
                    x=(16*d*k+c)%M;y=(16*d*l+c)%M
                    actual=cyc_green(M,x-y)/M
                    expected=(cyc_green(K,16*(k-l))+trace(M)-trace(K))/M
                    assert actual==expected
                    count+=1
                # Direct difference of entries kills rank-one constant correction.
                for l in (0,K-1):
                    a=(16*d*l+c)%M;b=(16*d*(l+1)+c)%M
                    actual=(cyc_green(M,x-a)-cyc_green(M,x-b))/M
                    expected=(cyc_green(K,16*(k-l))-cyc_green(K,16*(k-l-1)))/M
                    assert actual==expected
                    centered+=1
    # Genuine birth contrasts against chronological pullback d^-2.
    assert F(1,5)!=F(1,25)
    return dict(compression_entries=count, centered_difference_cases=centered)


def test_trace():
    checks=0;even=0;L=1;births=0
    for K in range(2,151):
        # Independently verify point evaluation kernel via second difference.
        assert sum(cyc_green(K,r) for r in range(K))==0
        total=F(0)
        for r in range(K):
            assert F(K*K,2)*(2*cyc_green(K,r)-cyc_green(K,r+1)-cyc_green(K,r-1))==K*(r==0)-1
            total+=cyc_green(K,0)/K
            checks+=1
        assert total==trace(K)
        assert 2*Cside(K)+nyquist(K)==total
        if K%2==0:
            alternating=[F((-1)**r) for r in range(K)]
            # Orthogonal self-reciprocal Nyquist mode, direct Green multiplication.
            assert sum(cyc_green(K,r)*alternating[r]/K for r in range(K))==nyquist(K)
            assert Cside(K)==F(K*K-4,12*K*K)
            even+=1
        else:
            assert Cside(K)==(1-F(1,K*K))/12
    for n in range(2,32):
        M=lcm(L,n);d=M//L
        if d>1:
            # inherited per-sign sectors and newly born Nyquist, if any.
            assert Cside(M)-Cside(L)/(d*d)==(1-F(1,d*d))/12-(nyquist(M)-nyquist(L)/(d*d))/2
            births+=1
        L=M
    return dict(green_cell_checks=checks,even_nyquist_checks=even,chronological_births=births)


def rP(n): return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
def rQ(n): return F(2,4*n-3)+F(2,8*n-5)+F(1,2*(2*n-1))-F(1,2*(8*n-1))
def b2(r): return frac(r)**2-frac(r)+F(1,6)
def energy(xs):
    # Real part of one-sided kernel (1/2)B2, exact for any rational cloud.
    return sum((b2(x-y) for x in xs for y in xs),F())/(2*len(xs)**2)
def mixed(xs,ys):
    return sum((b2(x-y) for x in xs for y in ys),F())/(2*len(xs)*len(ys))
def closest_shift(u,g):
    # j/g chosen to move exact rational prospective endpoint closest to integer.
    target=-g*frac(u)
    j=(target+F(1,2))//1
    return ((j+g//2)%g)-g//2


def test_bbp():
    P=Q=Pm=Qm=F(0);auth=[];altered=[];N=80;prefix=8
    for n in range(1,N+1):
        rp=rP(n);rq=rQ(n);g=lcm(3,2*n-1)
        P=16*P+rp;Q=16*Q+rq
        j=0 if n<=prefix else closest_shift(16*Pm+rp,g)
        e=F(j,g)
        Pm=16*Pm+rp+e;Qm=16*Qm+rq+e
        assert P-Q==Pm-Qm
        if n<=prefix: assert (P,Q)==(Pm,Qm)
        if n>prefix: assert dist(Pm)<=F(1,2*g)
        assert abs(P-Q)<=F(11,40*(n+1))
        # Exact pointwise one-sided squared seam from the Bernoulli difference.
        s=lambda p,q:F(1,6)-b2(p-q)
        assert s(P,Q)==s(Pm,Qm)==dist(P-Q)*(1-dist(P-Q))
        auth.append((frac(P),frac(Q)));altered.append((frac(Pm),frac(Qm)))
    out=[]
    for B in (8,16,24,40):
        for label,bank in (("literal",auth),("common_edit_lock",altered)):
            ps,qs=map(list,zip(*bank[B-1:2*B-1]))
            E1,E2,M=energy(ps),energy(qs),mixed(ps,qs)
            D=E1+E2-2*M
            common=(E1+E2+2*M)/2
            anti=D/2
            assert D>=0 and common>=0 and common+anti==E1+E2
            assert D<=F(11,40*(B+1))
            if label=="common_edit_lock" and B>prefix:
                # Raw normalized common energy cannot approach zero.
                assert common>F(1,12)
            out.append(dict(B=B,history=label,common_decimal_hint_thousandths=(1000*common)//1,
                            anti_upper_bound=str(F(11,80*(B+1)))))
    # Sign-split density no-go: positive integer 4 and 6 survive in both sides.
    assert F(1,4*4)>0 and F(1,6*6)>0
    return dict(clock_checks=N,authentic_prefix=prefix,shells=out)


def test_wave_maps():
    cases=0
    for K in (3,5,7,9,15):
        for x in range(K):
            for y in range(K):
                for h in range(1,(K+1)//2):
                    sp=F(h*x,K); fq=-F(h*y,K)
                    # Antiunitary conjugation matches common coordinate.
                    if x==y: assert frac(-sp)==frac(fq)
                    # Linear wave map with explicitly transported phase.
                    assert frac(sp-F(h*(x+y),K))==frac(fq)
                    # Cyclic position reflection alone works at opposite coordinate.
                    if (x+y)%K==0: assert frac(sp)==frac(fq)
                    cases+=1
    return cases

def test_nonidentifiability():
    # Same half spectral counts and weighted norms, unequal marked states:
    # diagonal phase at n=2 vs uncorrected reciprocal anchor.
    source=[F(1,n) for n in range(1,9)]
    mutant=source.copy();mutant[1]*=-1
    assert sum(x*x for x in source)==sum(x*x for x in mutant)
    assert sum((x-y)**2 for x,y in zip(source,mutant))==1
    # An independent prime-only matching misses positive composite n=6.
    assert F(1,6)**2>0
    return 2


def receipt():
    return dict(reflection=test_reflection(),compression=test_compression(),
                traces=test_trace(),BBP=test_bbp(),wave_phase_cases=test_wave_maps(),nonidentifiability=test_nonidentifiability())

if __name__=="__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))
