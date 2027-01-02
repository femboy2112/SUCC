"""Exact arithmetic and non-certified analytic checks for CONSTANTIUM CAUSALIUM."""
from fractions import Fraction as Q
from math import comb, factorial, lcm
import json, random
import mpmath as mp

def bn(x,k):
    v=Q(1)
    for j in range(k): v *= (x-j)/Q(j+1)
    return v

def val(c,x):
    return sum(cj*bn(x,j) for j,cj in enumerate(c))

def diffs(c):
    m=len(c)
    return [sum((-1)**(j-i)*comb(j,i)*val(c,Q(i)) for i in range(j+1)) for j in range(1,m)]

def pval(c,x):
    v=0
    for a in reversed(c): v=v*x+a
    return v

def polyadd(a,b):
    out=[Q(0)]*max(len(a),len(b))
    for i,x in enumerate(a): out[i]+=x
    for i,x in enumerate(b): out[i]+=x
    return out

def mul_linear(a,n):
    return polyadd([-n*x for x in a],[Q(0)]+a)

def newton(r,K):
    out=[Q(1)]; falling=[Q(1)]
    for k in range(1,K+1):
        falling=mul_linear(falling,k-1)
        out=polyadd(out,[x*(r-1)**k/factorial(k) for x in falling])
    return out

def divided(P,n,residue):
    a=list(P);a[0]-=residue
    b=[Q(0)]*(len(a)-1)
    for j in range(len(b)-1,-1,-1):
        b[j]=a[j+1]
        a[j]+=n*b[j]
    assert a[0]==0
    return b

def primitive(P,a,b):
    return sum(q*(b**(j+1)-a**(j+1))/Q(j+1) for j,q in enumerate(P))

def sig(n): return sum(d for d in range(1,n+1) if n%d==0)
def eta_recurrence(N):
    h=[1]
    for n in range(1,N):
        t=-8*sum(sig(k)*h[n-4*k] for k in range(1,n//4+1))-16*sum(sig(k)*h[n-8*k] for k in range(1,n//8+1))
        assert t%n==0
        h.append(t//n)
    return [0]+h
def eta_product(N):
    h=[1]+[0]*(N-1)
    for d in (4,8):
        for k in range(d,N,d):
            for _ in range(2):
                for j in range(N-1,k-1,-1): h[j]-=h[j-k]
    return [0]+h
def mpq(x): return mp.mpf(x.numerator)/x.denominator if isinstance(x,Q) else mp.mpf(x)

rng=random.Random(20270101)
cnt={k:0 for k in ("basis","module","odd_modulus","binary_carry","refinement","hostile","eta_coefficients","interpolation","height","division","open_primitive")}
for m in range(1,19):
    row=[bn(Q(-1,2),j) for j in range(m)]
    e=2*(m-1)-(m-1).bit_count()
    assert lcm(*(q.denominator for q in row))==2**e
    for j,q in enumerate(row):
        assert q==Q((-1)**j*comb(2*j,j),4**j)
        cnt["binary_carry"]+=1
    for j in range(m):
        c=[Q(int(i==j)) for i in range(m)]
        d=diffs(c); t=val(c,Q(-1,2))
        assert [t-sum(row[k]*d[k-1] for k in range(1,m))]+d==c
        cnt["basis"]+=1
    # arbitrary fixed spectator components, independent from boundary coordinates
    for _ in range(16):
        cs=[[Q(rng.randrange(-99,100),rng.randrange(1,13)) for i in range(m)] for k in range(3)]
        for c in cs:
            d=diffs(c); t=val(c,Q(-1,2))
            assert [t-sum(row[k]*d[k-1] for k in range(1,m))]+d==c
            cnt["module"]+=1
            for p in (3,5,7,9,25):
                # Work over Z/pZ on integral vectors; only powers of 2 occur in row.
                cc=[rng.randrange(p) for _ in range(m)]
                w=[(x.numerator*pow(x.denominator,-1,p))%p for x in row]
                t0=sum(a*b for a,b in zip(w,cc))%p
                assert (t0-sum(a*b for a,b in zip(w[1:],cc[1:])))%p==cc[0]
                cnt["odd_modulus"]+=1
    for p in (2,3,5,7):
        for a,b in [(Q(3,7),Q(4,9)),(Q(11),Q(-5,2))]:
            x=Q(7,5)
            lhs=sum(a+b*((x+j)/p-1) for j in range(p))-(a+b*(x-1))
            assert lhs==(p-1)*(a-b/2)
            cnt["refinement"]+=1
    if m>1:
        # in scaled matrix first row loses constant coefficient mod 2
        assert (2**e)%2==0
        cnt["hostile"]+=1
# exact native eta tape
N=384
a=eta_recurrence(N); ap=eta_product(N)
assert a==ap
cnt["eta_coefficients"]=N
mp.mp.dps=45
errors=[]
precision=0
for r in (Q(1,8),Q(1,2),Q(2,3),Q(4,5)):
    for K in (5,9,17,33,65):
        P=newton(r,K)
        for n in range(K+1):
            assert pval(P,Q(n))==r**n
            cnt["interpolation"]+=1
        den=r.denominator**K*factorial(K)
        assert all((x*den).denominator==1 for x in P)
        cnt["height"]+=len(P)
        nodes=[n for n in (1,5,9,13) if n<=K]
        u,v=Q(-1,2),Q(1,2)
        rho=1-r; eta=(1+rho)/2; R=max(nodes)+2
        bound=mpq((rho/eta)**(K+1)/(1-eta)**R)
        observed=mp.mpf("0")
        for n in nodes:
            h=divided(P,n,r**n)
            assert polyadd(mul_linear(h,n),[r**n])==P
            assert all((x*den).denominator==1 for x in h)
            cnt["division"]+=1
            w=primitive(h,u,v)
            den2=den*lcm(*range(1,K+1))*2**K
            assert (w*den2).denominator==1
            assert primitive(h,v,u)==-w
            assert primitive(h,u,Q(0))+primitive(h,Q(0),v)==w
            cnt["open_primitive"]+=1
            T=-mp.log(mpq(r)); nn=mp.mpf(n)
            actual=mp.quad(lambda x: (mp.exp(-T*x)-mp.exp(-T*nn))/(x-nn),[mpq(u),mpq(v)])
            convolution=-mp.quad(lambda t: mp.exp(-(T-t)*nn)*(mp.exp(-t*mpq(u))-mp.exp(-t*mpq(v)))/t,[0,T])
            assert abs(actual-convolution)<mp.mpf("1e-37")
            err=abs(actual-mpq(w))
            assert err < bound+mp.mpf("1e-37")
            observed+=abs(Q(a[n],n))*err
            precision+=1
        errors.append({"r":str(r),"K":K,"weighted_observed_error":mp.nstr(observed,12),"per_node_bound":mp.nstr(bound,12)})
# independent direct integral, additive walk, Wallis product
g=mp.quad(lambda t:(2-t)*mp.zeta(2,t),[1,2])
Rhalf=mp.quad(lambda t:(mp.mpf(".5")-t)*mp.zeta(2,t),[1,mp.mpf(".5")])
assert abs(g-mp.euler)<mp.mpf("1e-40")
assert abs(mp.log(2)+g+2*Rhalf-mp.log(2*mp.pi))<mp.mpf("1e-40")
eis=3*mp.quad(lambda y:1/(1+y+y*y),[0,1])
assert abs(eis-(mp.digamma(mp.mpf(2)/3)-mp.digamma(mp.mpf(1)/3)))<mp.mpf("1e-40")
assert abs(eis-mp.pi/mp.sqrt(3))<mp.mpf("1e-40")
# independent native finite log approximants and tail identities (diagnostics)
wallis=[]
for N in (8,64,512):
    gammaN=mp.fsum(mp.mpf(1)/n for n in range(1,N+1))-mp.log(N+1)
    L_N=mp.log(2)-mp.log(N+1)+2*mp.fsum(mp.log(mp.mpf(2*n)/(2*n-1)) for n in range(1,N+1))
    assert 0<mp.euler-gammaN<mp.mpf(1)/(2*N)
    assert 0<mp.log(2*mp.pi)-L_N<mp.mpf(1)/N
    wallis.append({"N":N,"gamma_error":mp.nstr(mp.euler-gammaN,12),"log2pi_error":mp.nstr(mp.log(2*mp.pi)-L_N,12)})
# Boundary mutation: rank-two observer sees no affine change; refinement sees intercept.
for b in (Q(-2),Q(1),Q(3,4)):
    for A in (Q(-1),Q(2)):
        assert val([A,b],Q(2))-2*val([A,b],Q(1))+val([A,b],Q(0))==0
        assert diffs([A,b])==[b] and val([A,b],Q(-1,2))==A-b/2
        cnt["hostile"]+=1
# same loop residue, different open primitive: P= r^z at node 1 plus z-1
for r in (Q(1,2),Q(2,3),Q(4,5)):
    P=newton(r,1); P1=polyadd(P,[Q(-1),Q(1)])
    assert pval(P,1)==pval(P1,1)==r
    assert primitive(divided(P1,1,r),Q(0),Q(1,2))-primitive(divided(P,1,r),Q(0),Q(1,2))==Q(1,2)
    cnt["hostile"]+=1
print(json.dumps({"exact_checks":cnt,"numeric_convolution_checks":precision,"numeric_working_digits":mp.mp.dps,"open_path":errors,"wallis":wallis,"numeric_diagnostics":"not certified intervals; four scalar integral equality checks and per-node convolution diagnostics; errors near working precision are roundoff-limited","scope":"finite exact checks and analytic identities only; no actual mixed comparison zero lift, Lean or full CI"},indent=2,sort_keys=True))
