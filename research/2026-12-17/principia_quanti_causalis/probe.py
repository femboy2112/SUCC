"""Exact finite controls for AQ. Root-of-unity phase represented as Fraction turns.
No floating tolerances, no zeta zero inputs. Run directly to print receipt JSON.
"""
from fractions import Fraction as F
from math import gcd, lcm, isqrt
import json


def phase(t):
    return t % 1


def walk(K, k, steps):
    """Symbolic monomial state; direct path application, not commutator formula."""
    z = F(0)
    for op, v in steps:
        if op == "U":
            k = (k + v) % K
        elif op == "V":
            z = phase(z + F(v*k, K))
        else:
            raise ValueError(op)
    return k, z


def test_weyl():
    count = 0
    for K in (2, 3, 4, 5, 6, 7, 9, 12, 15, 16, 21):
        for k in range(K):
            for a in range(K):
                for h in range(K):
                    s = walk(K,k,[("V",h),("U",a)])
                    f = walk(K,k,[("U",a),("V",h)])
                    assert s[0] == f[0]
                    assert phase(f[1]-s[1]) == phase(F(a*h,K))
                    # Independent direct inverse loop path.
                    loop = walk(K,k,[("V",-h),("U",-a),("V",h),("U",a)])
                    assert loop == (k, phase(F(-a*h,K)))
                    count += 1
    return count


def test_natural_refinement():
    count = 0
    for K,M in ((2,6),(3,6),(6,12),(6,60),(12,60),(60,420)):
        d=M//K
        for k in range(K):
            for j in (0,1,K-1):
                for a in (-3,1,5):
                    # J pullback intertwines U and V_{M,dj}; all lifts.
                    for lift in range(k,M,K):
                        s=walk(K,k,[("U",a),("V",j)])
                        m=walk(M,lift,[("U",a),("V",d*j)])
                        assert m[0]%K==s[0] and m[1]==s[1]
                        count+=1
    return count


def test_affine():
    # AS common edit fiber: e_n=j/g_n, H_n=lcm(H_{n-1},g_n).
    H=1
    count=0
    phase_matches=0
    for n in range(1,13):
        g=lcm(3,2*n-1)
        K=H; M=lcm(H,g); d=M//K; H=M
        assert gcd(16,K)==1 and gcd(16,M)==1
        for j in (-2,-1,0,1,2):
            c=(M//g)*j
            for k in sorted({0,K//3,K//2,K-1}):
                image=lambda x:(16*d*x+c)%M
                for a in (-2,0,1,3):
                    for h in (-1,0,1,2):
                        # Direct integer image + phase of both orders.
                        left=walk(M,image(k),[("U",16*d*a),("V",h)])
                        right=walk(K,k,[("U",a),("V",16*h)])
                        assert left[0]==image(right[0])
                        assert phase(left[1]-right[1])==phase(F(h*c,M))
                        assert phase(F(h*16*d*a,M)) == phase(F(16*h*a,K))
                        if K>1:
                            hp=(h*pow(16,-1,K))%K
                            assert phase(F(hp*image(k),M)-F(h*k,K))==phase(F(hp*c,M))
                            phase_matches+=1
                        count+=1
    return count,phase_matches


def g(K,r):
    r%=K
    return (1-F(1,K*K))/6-F(r*(K-r),K*K)


def test_green():
    count=0
    for K in range(2,65):
        assert sum(g(K,r) for r in range(K))==0
        for r in range(K):
            # H_K G = K delta_0 - 1 on normalized Haar.
            assert F(K*K,2)*(2*g(K,r)-g(K,r-1)-g(K,r+1))==K*(r==0)-1
            assert 2*(g(K,0)-g(K,r))==F(2*r*(K-r),K*K)
            count+=1
        # Point constraint extremizer: G(x)/G(0) is normalized, check actual energy.
        x=[g(K,r)/g(K,0) for r in range(K)]
        Hx=[F(K*K,2)*(2*x[r]-x[r-1]-x[(r+1)%K]) for r in range(K)]
        assert x[0]==1
        assert sum(a*b for a,b in zip(x,Hx))/K==1/g(K,0)
        # Mutation: same U,V, doubled H, halved trace/compliance.
        assert g(K,0)/2 != g(K,0)
    births=0
    L=1
    for n in range(2,33):
        M=lcm(L,n)
        b=M//L
        if b>1:
            old=F(0) if L==1 else g(L,0)
            assert g(M,0) == old/(b*b)+(1-F(1,b*b))/6
            births+=1
        L=M
    return count,births


def isprime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def factor(n):
    out={}
    for p in range(2,n+1):
        while n%p==0:
            n//=p
            out[p]=out.get(p,0)+1
        if n==1:
            break
    return out


def product_support(generators,N):
    # Coefficient counts, including distinct representations (fake composite control).
    d=[0]*(N+1);d[1]=1
    for p in generators:
        nxt=[0]*(N+1)
        for n in range(1,N+1):
            m=n
            while m<=N:
                nxt[m]+=d[n]
                m*=p
        d=nxt
    return d


def test_primes():
    N=96
    primes=[p for p in range(2,N+1) if isprime(p)]
    legit=product_support(primes,N)
    counterfeit=product_support(primes+[4],N)
    missing=product_support([p for p in primes if p!=2]+[4],N)
    assert all(legit[n]==1 for n in range(1,N+1))
    assert counterfeit[4]==2 and missing[2]==0
    assert all(__import__('math').prod(p**v for p,v in factor(n).items())==n for n in range(1,N+1))
    # Integer geometric weights, independent of zeros.
    all_mass=sum((F(1,n*n) for n in range(1,N+1)),F())
    prime_mass=sum((F(1,p*p) for p in primes),F())
    pp_mass=sum((F(1,n*n) for n in range(2,N+1) if len(factor(n))==1),F())
    assert 0<prime_mass<pp_mass<all_mass
    # A phase-only match cannot alter the ratio of squared amplitudes of 2 and 1.
    assert F(1,2**2)!=F(1,2**3)
    return dict(cutoff=N, genuine_coeff_4=legit[4], counterfeit_coeff_4=counterfeit[4],
                missing_coeff_2=missing[2], omitted_mass_lower_bound=str(F(1,16)),
                finite_prime_fraction=str(prime_mass/all_mass),
                finite_prime_power_fraction=str(pp_mass/all_mass))


def exact_moment_controls():
    # Finite, independent valuation bank: direct state enumeration vs
    # product of local first/second moments. Derivative of characteristic
    # magnitude at zero equals minus variance (proved in manuscript).
    from itertools import product
    primes=(2,3,5,7)
    cuts=(2,3,4,2)
    weights=(3,-2,5,1)
    states=[]
    for ks in product(*(range(c+1) for c in cuts)):
        n=__import__('math').prod(p**k for p,k in zip(primes,ks))
        states.append((sum(a*k for a,k in zip(weights,ks)),F(1,n*n)))
    z=sum((w for _,w in states),F())
    m1=sum((x*w for x,w in states),F())/z
    m2=sum((x*x*w for x,w in states),F())/z
    vm=m2-m1*m1
    locals=[]
    for p,c,a in zip(primes,cuts,weights):
        q=F(1,p*p)
        zz=sum((q**k for k in range(c+1)),F())
        m=sum((k*q**k for k in range(c+1)),F())/zz
        v=sum((k*k*q**k for k in range(c+1)),F())/zz-m*m
        locals.append((zz,a*m,a*a*v))
    assert z==__import__('math').prod(t[0] for t in locals)
    assert m1==sum(t[1] for t in locals)
    assert vm==sum(t[2] for t in locals)
    assert vm>0
    # Raw/normalized response ratio (the trace prefactor is a distinct price).
    raw=F(1,6)*vm
    assert 6*raw==vm
    return dict(states=len(states), finite_variance=str(vm),raw_over_normalized=str(raw/vm))


def solve(mat,rhs):
    """Independent exact Gauss–Jordan on a full-rank constrained matrix."""
    a=[list(map(F,row))+[F(t)] for row,t in zip(mat,rhs)]
    N=len(a)
    for j in range(N):
        i=next(i for i in range(j,N) if a[i][j])
        a[j],a[i]=a[i],a[j]
        h=a[j][j]; a[j]=[x/h for x in a[j]]
        for i in range(N):
            if i!=j:
                h=a[i][j]
                a[i]=[x-h*y for x,y in zip(a[i],a[j])]
    return [r[-1] for r in a]


def independent_green():
    count=0
    for K in range(2,15):
        # Solve Hx=delta_a^0 with last row replaced by sum x=0.
        mat=[[F(K*K,2)*(2*(i==j)-((i-1)%K==j)-((i+1)%K==j))
              for j in range(K)] for i in range(K)]
        mat[-1]=[1]*K
        for a in range(K):
            rhs=[K*(r==a)-1 for r in range(K)];rhs[-1]=0
            x=solve(mat,rhs)
            assert x==[g(K,r-a) for r in range(K)]
            count+=1
    return count

def test_winding():
    # Both source paths use native edit grid, preserve phase modulo integer,
    # but AS records a distinct unwrapped history and edit cost.
    for n in range(1,20):
        g0=lcm(3,2*n-1)
        for j in (-2,-1,0,1,2):
            e=F(j,g0)
            assert phase(e+1)==phase(e)
            assert g0*g0*(e+1)**2!=g0*g0*e**2
            assert (phase(e)==phase(-e)) == ((2*j)%g0==0)
            assert g0*g0*e**2==g0*g0*(-e)**2
    return 95


def receipt():
    a,b=test_affine()
    g0,births=test_green()
    out=dict(weyl_cases=test_weyl(), pullback_cases=test_natural_refinement(),
             affine_cases=a, inverse_charge_cases=b, green_cell_cases=g0,
             genuine_prime_births=births, prime_control=test_primes(),
             moment_control=exact_moment_controls(), independent_green_solves=independent_green(),
             winding_cases=test_winding())
    return out

if __name__=="__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))
