"""Rooted chronological Gauss atom; exact square shells and born phase spectral witness."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter
from math import comb, isqrt
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'principia_electrodynamices_arithmeticae'))
import electrodynamics as ed
gf=ed.gf;cc=ed.cc
RROW=list(cc.talisman_rows(100))[-1]
_,R,D,_,_=RROW
MOD=243
RATIO=F(1,3); T=F(1,64); K=F(1)
assert D%MOD==0

def flux(M,S):
    return [sum(i>=j for i in S) for j in range(1,M+1)]

def potential(S):
    n=len(S)
    return sum((2*(n-i)-1)*s for i,s in enumerate(S))

def base(n):return n*(n+1)*(2*n+1)//6

def gaps(S):
    return tuple(s-p-1 for p,s in zip((0,)+S,S))

def from_gaps(g):
    s=0;out=[]
    for a in g:s+=1+a;out.append(s)
    return tuple(out)

def excitation(g):
    return sum((len(g)-i)**2*x for i,x in enumerate(g))

def shell_dp(n,M):
    # Independent product expansion with gap-budget coordinate.
    dp={(0,0):1}
    for k in range(1,n+1):
        out=Counter()
        for (e,c),v in dp.items():
            for a in range(M-n-c+1):out[(e+a*k*k,c+a)]+=v
        dp=out
    res=Counter()
    for (e,c),v in dp.items():res[e]+=v
    return res

def infinite_shell(n,L):
    dp=[1]+[0]*L
    for k in range(1,n+1):
        for e in range(k*k,L+1):dp[e]+=dp[e-k*k]
    return dp

def gamma_coeff(l):
    return gf.fib_coeff(F(1),RATIO,l+1)[l]

def gamma_tail_bound(n,t=T):
    return 2*n*abs(t)*(1/(1-RATIO-RATIO**2)-1)

def hop(M,S,i,j,flat=False,t=T):
    A=M+1
    w={k:(1 if flat else k) for k in range(1,A)}
    U,sgn,phase=ed.hop(A,S,i,j,R,MOD,w)
    return U,-t*gamma_coeff(abs(i-j))*sgn,phase

def hop_rows(M,S,flat=False):
    for j in S:
        for i in range(1,M+1):
            if i not in S:yield hop(M,S,i,j,flat)

def polynomial_turn(a,p):
    # Exact Q(zeta_243): reduce z^243=1, z^162=-1-z^81.
    v=int(p*MOD);assert F(v,MOD)==p%1
    v%=MOD
    return {v:a} if v<162 else {v-162:-a,v-81:-a}

def ring_add(*items):
    out=Counter()
    for item in items:out.update(item)
    return {k:v for k,v in out.items() if v}

def ring_scale(a,k):return {i:k*v for i,v in a.items() if k*v}

def atan_interval(x,n=18):
    a=sum(((-1)**k*x**(2*k+1)/F(2*k+1) for k in range(n)),F())
    b=a+(-1)**n*x**(2*n+1)/F(2*n+1)
    return min(a,b),max(a,b)

def pi_interval():
    a,b=atan_interval(F(1,5));c,d=atan_interval(F(1,239))
    return 16*a-4*d,16*b-4*c

def cos_bound(p):
    from math import factorial
    pl,pu=pi_interval();x=2*pl*p;y=2*pu*p
    assert 0<=x<=y<=1
    def series(z,n):return sum(((-1)**k*z**(2*k)/factorial(2*k) for k in range(n)),F())
    return series(y,12),series(x,13)

def tri_spectrum(flat=False):
    # Three states in N=2,M=3; actual native phases from ED.
    ss=[(1,2),(2,3),(1,3)];diag=list(map(potential,ss))
    def e(U,V):
        i=next(iter(set(V)-set(U)));j=next(iter(set(U)-set(V)))
        z,a,p=hop(3,U,i,j,flat);assert z==V
        return a,p
    pairs=[e(ss[0],ss[1]),e(ss[1],ss[2]),e(ss[2],ss[0])]
    a=prod([a for a,p in pairs]);p=sum((p for a,p in pairs),F())%1
    assert a>0
    # characteristic p(x) = product(x-v) - sum(|h|² (x-v_opposite)) - 2*a*cos(2pi*p)
    cl,cu=cos_bound(min(p,1-p))
    if flat:assert p==0;cl=cu=F(1)
    diag=tuple(map(F,diag));op=[diag[2],diag[0],diag[1]]
    def poly(x):
        q=prod([x-v for v in diag])-sum((h*h*(x-v) for (h,_),v in zip(pairs,op)),F())
        return q-2*a*cu,q-2*a*cl
    def sign(x):
        l,u=poly(x)
        return -1 if u<0 else 1 if l>0 else 0
    bands=[]
    for v in diag:
        b=gamma_tail_bound(2);l,u=v-b,v+b
        assert sign(l)*sign(u)==-1
        sl=sign(l)
        for _ in range(50):
            x=(l+u)/2;s=sign(x)
            if not s:break
            if s==sl:l=x
            else:u=x
            if u-l<F(1,10**14):break
        assert u-l<F(1,10**13)
        bands.append([l,u])
    moment=ring_scale(ring_add(polynomial_turn(F(1),p),polynomial_turn(F(1),(-p)%1)),3*a)
    return dict(diag=diag,amplitude=a,phase=p,intervals=bands,loop_moment=moment)

def prod(v):
    a=F(1)
    for z in v:a*=z
    return a

def cutoff(n,M,Lambda,t=T):
    B=gamma_tail_bound(n,t);gap=K*(base(n)+M+1-n)-B-Lambda
    if n<1 or M<n or gap<=0:raise ValueError('invalid spectral window')
    return B*B/gap

def tag(M,S,q):
    A=M+1
    n,P,H,C=gf.mark(A,S)
    x,y=gf.state(A,S,q)
    w=gf.word(A,S);rank=gf.debt(A,S)
    assert P*y==H*x+C
    return dict(M=M,S=S,q=q,n=n,P=P,H=H,C=C,x=x,y=y,w=w,debt=rank,
                flux=flux(M,S),potential=potential(S),L1=5*A+3*n,central=10*(A-2*n),
                source=gf.masks(A,S,q,R,D),gamma=gf.gamma_check(A,S,q))

def run():
    counts=Counter();sample=[];shells=[];holds=[]
    for M in range(1,11):
        for n in range(M+1):
            hist=Counter()
            for S in combinations(range(1,M+1),n):
                f=flux(M,S);rho=[-n]+[int(j in S) for j in range(1,M+1)]
                edges=[(j,j-1) for j in range(1,M+1)]
                assert ed.incidence(M+1,edges,f)==rho
                V=sum(v*v for v in f);assert potential(S)==V
                g=gaps(S);assert from_gaps(g)==S and V==base(n)+excitation(g)
                hist[V-base(n)]+=1;counts['gauss_shell_states']+=1
                if M<=5:
                    g0,E,p=ed.green(M+1,edges,rho)
                    assert g0==f and E==F(V,2);counts['green_direct']+=1
                if M<=7:
                    for U,a,ph in hop_rows(M,S):
                        i=next(iter(set(U)-set(S)));j=next(iter(set(S)-set(U)))
                        U0,a0,ph0=hop(M,U,j,i);assert (U0,a0,ph0)==(S,a,-ph%1)
                        z=flux(M,U);delta=[int(min(i,j)<=k<max(i,j))*(1 if i>j else -1) for k in range(0,M)]
                        # edge k corresponds to j=k+1; move to right changes flux on edges j+1...i.
                        assert [v-u for u,v in zip(f,z)]==delta
                        assert gf.debt(M+1,U)==gf.debt(M+1,S)
                        counts['gauge_hops']+=1
                    assert sum((abs(a) for U,a,p in hop_rows(M,S)),F())<=gamma_tail_bound(n)
                if M==6 and n in (2,3) and len(sample)<4:
                    sample.append(tag(M,S,-2**40 if len(sample)%2==0 else 2**40))
                if M==10 and n==4 and S[-1]==10 and len(holds)<4:
                    holds.append(dict(S=S,flux=f,potential=V,delta=V-base(n)))
            assert hist==shell_dp(n,M) and sum(hist.values())==comb(M,n)
            assert hist[0]==1;counts['shell_polynomials']+=1
            if M==10 and n in (1,2,3,4):shells.append(dict(M=M,N=n,histogram=sorted(hist.items())))
    # Infinite gap-coordinate partition coefficient stabilizes as N and the window grow.
    for L in (12,25,40):
        n=isqrt(L);a=infinite_shell(n,L)
        assert a==infinite_shell(n+5,L)
        b=shell_dp(n,n+L)
        assert a==[b[i] for i in range(L+1)]
        counts['stabilizations']+=1
    flat=tri_spectrum(True);curved=tri_spectrum(False)
    assert flat['amplitude']==curved['amplitude'] and curved['phase']==F(4,243) and flat['phase']==0
    assert all(a[1]<b[0] or b[1]<a[0] for a,b in zip(flat['intervals'],curved['intervals']))
    assert ring_add(curved['loop_moment'],ring_scale(flat['loop_moment'],-1))
    aperture=[]
    loop=[(1,2),(2,3),(1,3),(1,2)]
    for d in (9,27,81,243):
        turns=[];lifted=[]
        for S,U in zip(loop,loop[1:]):
            i=next(iter(set(U)-set(S)));j=next(iter(set(S)-set(U)))
            turns.append(ed.hop(4,S,i,j,R,d,{k:k for k in range(1,4)})[2])
            lifted.append(ed.hop(4,S,i,j,R,243,{k:k*(243//d) for k in range(1,4)})[2])
        assert turns==lifted and sum(turns,F())%1==F(4,d)
        aperture.append(dict(d=d,turn=F(4,d),lift_to=243))
    # Charge-neutral vacuum control in the sister's anomaly-free rank: root even cuts are not the compact ground.
    controls=[]
    for n in range(1,11):
        A=2*(n+1);S=tuple(range(2,2*n+1,2));U=tuple(range(1,n+1))
        assert gf.debt(A,S)==gf.debt(A,U)==-13*(n+1)
        assert potential(S)==2*base(n) and potential(U)==base(n)
        assert gf.state(A,S,0)[0]==1
        assert 10*(A-2*(n+1))==0
        controls.append(dict(N=n,A=A,root=S,compact=U,debt=-13*(n+1),root_energy=potential(S),compact_energy=potential(U)))
    # Exact boundary cutoff receipts and two hostile mutation controls.
    cuts=[]
    for n in (1,2,3,5):
        for M in (n+10,n+20,n+40):
            L=F(base(n)+4);err=cutoff(n,M,L)
            cuts.append(dict(N=n,M=M,Lambda=L,error=err))
    assert ed.incidence(4,[(1,0),(2,1),(3,2)],[2,1,1])!=[-2,1,1,0]
    try:cutoff(2,2,F(base(2)+1));raise AssertionError('invalid cutoff admitted')
    except ValueError:pass
    return dict(counts=dict(counts),shells=shells,stable_square_partitions=infinite_shell(6,40),sample=sample,holdout=holds,flat=flat,curved=curved,root_controls=controls,cutoff=cuts,aperture=aperture,constants=dict(d=MOD,row=100,t=T,r=RATIO,kappa=K))

if __name__=='__main__':
    r=run();Path(__file__).with_name('receipt.json').write_text(json.dumps(r,indent=2,default=str)+'\n')
    print(r['counts']);print('square shells',r['stable_square_partitions'][:14])
    for a,b in zip(r['flat']['intervals'],r['curved']['intervals']):
        print('flat',list(map(float,a)),'curved',list(map(float,b)))
