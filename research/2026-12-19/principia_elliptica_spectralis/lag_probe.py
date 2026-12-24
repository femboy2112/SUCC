"""Exact source/hostile tests for Round IV (no digit-oracle input).

Trigonometric finite probes use a Machin enclosure *only* to evaluate
already-authenticated rational phases; no floating-point values enter.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb
import json

from shear_probe import source, add, scale, mul, evaluate
from radial_probe import tails
from observational_succ.bbp_natural_carrier import exact_forcing
from observational_succ.succ_internal_matrix_walk import authentic_r
from observational_succ.infinite_realization import pi_enclosure

B = list(map(F, (1,2,0,2,-1)))  # A(1-w)B(1-w), w=1-x
G = list(map(F, (F(1,2),F(1,2),F(1,2),-F(1,2))))
W = [F(0),F(1)]
ONE = [F(1)]


def ceil(q):
    return -((-q.numerator)//q.denominator)


def norm(p):
    return sum(abs(a) for a in p)


def derivative(p):
    return [i*p[i] for i in range(1,len(p))]


def zeros(L):
    return [F(0)]*L


def endpoint_split(L):
    """1/B = P_(L-1) + w^L C/B, exactly."""
    P=[F(1)]
    for i in range(1,L):
        P.append(-sum(B[j]*P[i-j] for j in range(1,min(4,i)+1)))
    residual=add(ONE,scale(mul(B,P),-1))
    assert all(c==0 for c in residual[:L])
    return P,residual[L:]


@lru_cache(None)
def geo(K):
    t=add(ONE,scale(B,-F(1,4)))
    s=v=ONE
    for _ in range(1,K):
        v=mul(v,t)
        s=add(s,v)
    return scale(s,F(1,4))


def integrate(p):
    return sum(c/F(i+1) for i,c in enumerate(p))


def moment_w(p,n):
    # beta weights, exact for powers of 1-x
    a=F(1,8*n+1); z=F(0)
    for j,c in enumerate(p):
        if j:
            a*=F(j,8*n+j+1)
        z+=c*a
    return z


def h_for(P,C,L,K,delta=F(0)):
    return add(P,zeros(L)+mul(add(C,[delta]),geo(K)))


def monotone_dyadic(L,delta0=F(1,32)):
    P,C=endpoint_split(L)
    c0=norm(C)+2*delta0; c1=norm(derivative(C))
    K=1
    while True:
        r=F(3,4)**K
        if c0*r<=delta0/4 and c1*r+c0*K*F(3,4)**(K-1)<=L*delta0/4:
            break
        K+=1
    base=h_for(P,C,L,K)
    I=integrate(zeros(L+1)+geo(K))
    alpha_base=integrate(mul(W,base))
    low=alpha_base+delta0*I
    high=alpha_base+2*delta0*I
    bits=1
    while True:
        alpha=F(ceil(low*2**bits),2**bits)
        if alpha<=high:
            break
        bits+=1
    delta=(alpha-alpha_base)/I
    assert delta0<=delta<=2*delta0
    h=h_for(P,C,L,K,delta)
    S,D=mul(W,h),mul(G,h)
    k=mul(B,h); k[0]-=1
    assert all(v==0 for v in k[:L])
    assert k[L]>0
    assert integrate(S)==alpha
    last=None
    for i in range(65):
        w=F(i,64); z=1+evaluate(k,w)
        assert 1<=z<=1+F(5,4)*delta0*2
        assert last is None or z>last
        last=z
    # Exact zero seed and eventual dyadic resonance, not a digit test.
    a=F(0)
    for n in range(1,9):
        a=16*a+16*moment_w(S,n-1)-moment_w(S,n)
        assert a==16**n*alpha-moment_w(S,n)
    return {"L":L,"K":K,"dyadic_seed":str(alpha),"scale":str(delta),
            "jet_zero_count":L,"monotonic_samples":65,
            "degree":len(h)-1,"resonant_from_no_later_than":ceil(F(bits,4))}


def xp(k):
    return [F((-1)**j*comb(k,j)) for j in range(k+1)]


def solve(A,b):
    A=[list(row)+[v] for row,v in zip(A,b)]
    n=len(b)
    for i in range(n):
        j=next(j for j in range(i,n) if A[j][i])
        A[i],A[j]=A[j],A[i]
        pivot=A[i][i]
        A[i]=[v/pivot for v in A[i]]
        for j in range(n):
            if j!=i:
                factor=A[j][i]
                A[j]=[a-factor*b for a,b in zip(A[j],A[i])]
    return [row[-1] for row in A]


def exact_prefix(T,L):
    # Independent linear functionals: S/D forcing n<=T and alpha.
    p=[]; target=[]
    for j in range(1,T+1):
        w=mul(xp(8*(j-1)),add([F(16)],scale(xp(8),-1)))
        p.extend([mul(w,W),mul(w,G)])
        target.extend(source(j))
    p.append(W)
    gram=[[integrate(zeros(L)+mul(a,b)) for b in p] for a in p]
    P,C=endpoint_split(L)
    alpha,_=tails(0,64)
    K=16
    while K<=256:
        h0=h_for(P,C,L,K)
        # On w in [0,1], H-h0 = w^L C t^K/B.
        err=norm(C)*F(3,4)**K
        bits=4*K
        dyadic=F(ceil(alpha.lo*2**bits),2**bits)
        rhs=target+[dyadic]
        c=solve(gram,[v-integrate(mul(a,h0)) for a,v in zip(p,rhs)])
        correction=sum(abs(b)*norm(a) for a,b in zip(p,c))
        if err+correction<F(1,8):
            break
        K*=2
    else:
        raise AssertionError("positivity certificate not obtained")
    h=h0
    for a,b in zip(p,c):
        h=add(h,zeros(L)+scale(a,b))
    assert [integrate(mul(a,h)) for a in p]==rhs
    k=add(mul(B,h),[-F(1)])
    assert all(x==0 for x in k[:L])
    s,d=mul(W,h),mul(G,h)
    u=v=F(0)
    for j in range(1,T+1):
        a,b=source(j)
        assert a==16*moment_w(s,j-1)-moment_w(s,j)
        assert b==16*moment_w(d,j-1)-moment_w(d,j)
        u=16*u+a; v=16*v+b
        assert u==16**j*dyadic-moment_w(s,j)
        assert v==16**j*integrate(d)-moment_w(d,j)
    return {"T":T,"L":L,"K":K,"dyadic_seed":str(dyadic),
            "exact_forcing_constraints":2*T,"exact_zero_seed_states":T,
            "positivity_error_ceiling_1e8":ceil((err+correction)*10**8),
            "degree":len(h)-1}


def circle(x):
    x=x%1
    return min(x,1-x)


def ladder_length(N,r):
    J=0
    while 16**(J+1)<=N**r:
        J+=1
    return J


def epsilon(N,d,r):
    if r==2:
        return F(d,(16*N+10)**3)
    if r==1:
        return F(d,4*(16*N+10)**2)
    raise ValueError(r)


def build(nmax):
    u=[F(0)];v=[F(0)]
    for n in range(1,nmax+1):
        s,d=source(n)
        assert s==exact_forcing(n)==authentic_r(n)
        u.append(16*u[-1]+s); v.append(16*v[-1]+d)
    return u,v


def refractory(values,r):
    records=[]; injected=0
    for N in (16,32,64,128,256):
        J=ladder_length(N,r)
        # Finite positive seed shifts: make the first two states exactly
        # coincident for the chosen lag, then test the forced separation.
        for n,d in ((N,1),(N,N//2),(N+N//4,N//4)):
            c=-(values[n+d]-values[n])/F(16**(n+d)-16**n)
            def difference(j):
                return values[n+d+j]-values[n+j]+(16**(n+d+j)-16**(n+j))*c
            assert difference(0)==0
            for j in range(1,J+1):
                w=difference(j)
                assert -F(1,2)<w<-epsilon(N,d,r)
                injected+=1
        count=0; far_count=0
        H=16*N**r
        # Kernel positive bound, rounded upward termwise to 1e-8.
        resolution=10**8
        upper=N*resolution
        for d in range(1,N):
            last=-J-1
            small=epsilon(N,d,r)
            for n in range(N,2*N-d):
                t=circle(values[n+d]-values[n])
                if t<=small:
                    assert n-last>J
                    last=n;count+=1
                else:
                    far_count+=1
                bound=F(1) if not t else min(F(1),F(1,16*H*H*t*t))
                upper+=2*ceil(bound*resolution)
        assert count+far_count==N*(N-1)//2
        assert count<=sum(1+(N-d-1)//(J+1) for d in range(1,N))
        records.append({"N":N,"H":H,"J":J,"near_pairs":count,
                        "far_pairs":far_count,
                        "unweighted_E_upper_1e8":min(resolution,ceil(F(2*upper,N*N)))})
    return {"r":r,"injected_repeat_exclusion_checks":injected,"shells":records}


# Rigorous phase display, independent of the original rational state machine.
GRID=2**40
DISPLAY=10**8
pi=pi_enclosure(20)
pi0=F((pi.lower*GRID).numerator//(pi.lower*GRID).denominator,GRID)
assert 0<=pi.lower-pi0 and pi.upper-pi0< F(2,GRID)
# |2pi(t-t0)|<=8/GRID; |2(pi-pi0)t0|<=2/GRID.
# Taylor remainder <=4^33/33!, tiny compared with display quantization.
from math import factorial
ERR=F(10,GRID)+F(4**33,factorial(33))
assert ERR<F(1,DISPLAY)


@lru_cache(None)
def phasor(t):
    t=(t+F(1,2))%1-F(1,2)
    a=t*GRID
    t0=F(a.numerator//a.denominator,GRID)
    x=2*pi0*t0
    xx=x*x
    co=ct=F(1); si=st=x
    for k in range(1,17):
        ct*= -xx/F((2*k-1)*2*k)
        st*= -xx/F((2*k)*(2*k+1))
        co+=ct;si+=st
    def bounds(v):
        lo=(v-ERR)*DISPLAY; hi=(v+ERR)*DISPLAY
        return lo.numerator//lo.denominator,ceil(hi)
    return bounds(co),bounds(si)


def phase_mean(phases,N):
    boxes=[phasor(x%1) for x in phases]
    return [(F(sum(b[i][0] for b in boxes),N*DISPLAY),
             F(sum(b[i][1] for b in boxes),N*DISPLAY)) for i in range(2)]


def squared(box):
    a=b=F(0)
    for l,u in box:
        a+=0 if l<=0<=u else min(l*l,u*u)
        b+=max(l*l,u*u)
    return a,b


def scaled_box(b):
    l,u=b
    return [(l*DISPLAY).numerator//(l*DISPLAY).denominator,ceil(u*DISPLAY)]


def finite_ladders(values):
    results=[]; comparisons=0
    for N in (32,64,128,256):
        J=ladder_length(N,2)
        for h in (1,3):
            fixed=phase_mean((h*values[n] for n in range(N,2*N)),N)
            ks=[]
            for j in range(1,J+1):
                k=(16**j-1)*h
                w=phase_mean((k*values[n] for n in range(N,2*N)),N)
                corr=phase_mean((h*(values[n+j]-values[n]) for n in range(N,2*N-j)),N)
                # Coordinatewise form of (12), pi<4.
                bound=F(j,N)+F(8*abs(h)*16**j,(8*N+1)*(8*N+2))
                for (a,b),(c,d) in zip(w,corr):
                    assert max(abs(a-d),abs(b-c))<=bound+F(4,DISPLAY)
                    comparisons+=1
                ks.append(scaled_box(squared(w)))
            results.append({"N":N,"h":h,"J":J,"fixed_modulus_squared_1e8":scaled_box(squared(fixed)),
                            "ladder_modulus_squared_1e8":ks})
    return {"transport_coordinate_checks":comparisons,"rows":results,
            "note":"finite exact trig interval evaluations, no extrapolation"}


def positive_definite_checks(values):
    result=[]
    for N in (32,64,128):
        # Use a fresh h=2 rather than those of the preceding ladder probe.
        h=2
        C={0:(F(1),F(1))}
        R={0:(F(1),F(1))}
        for j in range(1,9):
            q=phase_mean((h*(values[n+j]-values[n]) for n in range(N,2*N-j)),N)
            C[j]=squared(q); R[j]=q[0]
        def energy(k,data):
            return tuple((F(1)+2*sum((1-F(j,k))*data[j][i] for j in range(1,k)))/k for i in (0,1))
        for K,L in ((2,6),(3,8),(4,8)):
            for data,name in ((C,"squared_correlation"),(R,"signed_correlation")):
                bk,bl=energy(K,data),energy(L,data)
                assert bk[0]>0 and bl[0]>0
                # Triangular/positive kernel block bound with exact remainder r/L.
                q,r=divmod(L,K)
                a=F(q*K,L); b=F(r,L)
                left=bl[1]-a*a*bk[0]-b*b
                assert left<=0 or left*left<=4*a*a*b*b*bk[0]
                result.append({"N":N,"K":K,"L":L,"kind":name,
                               "short_energy_1e8":scaled_box(bk),
                               "long_energy_1e8":scaled_box(bl)})
    return result


def main():
    u,v=build(528)
    result={"status":"PASS",
            "refractory":[refractory(u,2),refractory(v,1)],
            "monotone_dyadic":[monotone_dyadic(L) for L in (1,2,4,8)],
            "exact_prefix":[exact_prefix(T,L) for T,L in ((1,2),(3,3))],
            "selected_ladders":finite_ladders(u),
            "positive_definite":positive_definite_checks(u),
            "scope":"Finite exact rational/rigorous trigonometric checks. Fixed-character cancellation OPEN."}
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__=="__main__":
    main()
