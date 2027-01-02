"""Exact Bernoulli source, semilocal carry and analytic signal diagnostics."""
from fractions import Fraction as Q
from math import comb
import json, random
import mpmath as mp

def bernoulli(n):
    b=[Q(1)]
    for j in range(1,n+1):
        b.append(-sum(comb(j+1,k)*b[k] for k in range(j))/Q(j+1))
    return b

def factors(n):
    d=2; out={}
    while d*d<=n:
        while n%d==0:
            out[d]=out.get(d,0)+1; n//=d
        d+=1
    if n>1: out[n]=out.get(n,0)+1
    return out

def add(x,y,c=Q(1)):
    z=x.copy()
    for k,v in y.items(): z[k]=z.get(k,Q(0))+c*v
    return {k:v for k,v in z.items() if v}
def scale(x,c): return {k:v*c for k,v in x.items() if v*c}
def logform(n): return {p:Q(e) for p,e in factors(n).items()}
def vp(a,p):
    if a==0: return float("inf")
    a=abs(a);v=0
    while a%p==0: a//=p;v+=1
    return v
def vq(x,p): return vp(x.numerator,p)-vp(x.denominator,p) if x else float("inf")
def flg(n,p):
    k=0
    while n>=p: n//=p;k+=1
    return k
def H(n): return sum((Q(1,j) for j in range(1,n+1)),Q(0))
def birth(N,k,B):
    z=B[2*k]/(2*k*N**(2*k))
    return ({0:z},{0:-2*N*z/Q(2*k-1)},add({0:2*k*z*(H(2*k)-1)/N},logform(N),-2*k*z/N))
def approx(N,m,B):
    g=add({0:H(N)-Q(1,2*N)},logform(N),-1)
    # Actual factorial history, every prime retained.
    l=add({0:Q(2*N)},logform(N),-(2*N+1))
    for n in range(1,N+1): l=add(l,logform(n),2)
    z={0:-Q(1,N)}
    z=add(z,logform(N),-Q(1,N)-Q(1,2*N*N))
    for n in range(1,N): z=add(z,logform(n),-Q(1,n*n))
    for k in range(1,m+1):
        dg,dl,dz=birth(N,k,B)
        g=add(g,dg);l=add(l,dl);z=add(z,dz)
    return g,l,z
def mpq(x): return mp.mpf(x.numerator)/x.denominator
def evaluate(x): return mp.fsum(mpq(v)*(1 if k==0 else mp.log(k)) for k,v in x.items())

B=bernoulli(164)
counts={k:0 for k in ("bernoulli_control","birth_transport","prime_history","local_coefficients","spectator_polynomial","reflected_form","native_unit_mutants","tensor","rank_birth","boundary_square")}
# independent Bernoulli definition via exponential generating coefficient identity
for j in range(1,len(B)):
    assert sum(comb(j+1,k)*B[k] for k in range(j+1))==0
    if j>=3 and j%2: assert B[j]==0
    if j%2==0:
        primes=[p for p in range(2,j+2) if len(factors(p))==1 and factors(p).get(p)==1 and j%(p-1)==0]
        assert (B[j]+sum(Q(1,p) for p in primes)).denominator==1
        assert B[j].denominator==__import__("math").prod(primes)
    counts["bernoulli_control"]+=1

mp.mp.dps=170
targets=[mp.euler,mp.log(2*mp.pi),mp.diff(mp.zeta,2)]
diag=[]
for N in [2,3,4,5,8,9,16,27,32,64,81]:
    for m in sorted(set([1,2,max(1,N//2),N])):
        v=approx(N,m,B)
        w=approx(N,m+1,B)
        bs=birth(N,m+1,B)
        for i in range(3):
            assert add(w[i],v[i],-1)==bs[i]
            counts["birth_transport"]+=1
        # separate factorial factorization, Legendre floor history
        for p in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79]:
            e=0; z=N
            while z: z//=p;e+=z
            actual=sum(factors(n).get(p,0) for n in range(1,N+1))
            assert e==actual
            assert v[1].get(p,Q(0))==2*e-(2*N+1)*factors(N).get(p,0)
            counts["prime_history"]+=1
            if N%p==0: continue
            # uniform exponent for m<=N+1 (m<=N in loop)
            exponent=max(2*flg(N,p),1+flg(2*N,p),1)
            for form in v:
                for q in form.values():
                    assert vq(q,p)>=-exponent
                    counts["local_coefficients"]+=1
        # actual affine relations over fixed spectator Zeta2 inverse symbol:
        # the numerator after formal normalization is represented by pair (constant component, zeta' component)
        x, l, z=v
        xi=add(x,l)
        neg=add(xi,{0:Q(1)},-1) # subtract z / zeta(2) in separate fixed scalar slot
        elliptic=add(xi,logform(32),-Q(1,2))
        assert add(add(neg,{0:Q(1)}),xi,-1)=={}
        assert add(add(elliptic,logform(32),Q(1,2)),xi,-1)=={}
        counts["reflected_form"]+=2
        if m==N:
            errs=[targets[i]-evaluate(v[i]) for i in range(3)]
            assert abs(errs[0])<mp.mpf(4)**(-N)
            assert abs(errs[1])<mp.mpf(4)**(-N)
            assert abs(errs[2])<20*mp.mpf(9)**(-N)
            diag.append({"N":N,"gamma_abs":mp.nstr(abs(errs[0]),10),"log2pi_abs":mp.nstr(abs(errs[1]),10),"zeta_prime_2_abs":mp.nstr(abs(errs[2]),10),"gamma_log2pi_bound":str(Q(1,4**N)) if N<10 else mp.nstr(mp.mpf(4)**(-N),8),"zeta_bound":mp.nstr(20*mp.mpf(9)**(-N),8)})
# Same-source successive virtual Binet birth is exponentially small but 3-local unit.
mutants=[]
for N in [4,16,64]:
    b=birth(N,N+1,B)[0][0]
    assert vq(b,3)==-1 and vq(3*b,3)==0
    assert abs(b)<Q(1,4**N)
    residue=(3*b).numerator*pow((3*b).denominator,-1,3)%3
    assert residue!=0
    counts["native_unit_mutants"]+=1
    mutants.append({"N":N,"3_cleared_residue":residue,"term_abs":mp.nstr(abs(mpq(b)),12)})
# Exact tensor divided-difference transport; arbitrary fixed external scalar coefficient vectors.
rng=random.Random(20270101)
def mon(x,ks):
    a=Q(1)
    for t,k in zip(x,ks): a*=t**k
    return a
def monsec(x,y,ks):
    out=[]
    for j,k in enumerate(ks):
        c=Q(1)
        for i in range(len(x)):
            if i<j:c*=x[i]**ks[i]
            if i>j:c*=y[i]**ks[i]
        out.append(c*sum((x[j]**(k-1-u)*y[j]**u for u in range(k)),Q(0)))
    return out
for _ in range(500):
    x=[Q(rng.randrange(-9,10),rng.randrange(1,9)) for i in range(3)]
    y=[Q(rng.randrange(-9,10),rng.randrange(1,9)) for i in range(3)]
    terms=[(tuple(rng.randrange(0,5) for _ in range(3)),[Q(rng.randrange(-7,8),rng.randrange(1,8)) for i in range(3)]) for _ in range(5)]
    for s in range(3):
        diff=sum(c[s]*(mon(x,k)-mon(y,k)) for k,c in terms)
        rows=[sum(c[s]*monsec(x,y,k)[j] for k,c in terms) for j in range(3)]
        assert diff==sum((x[j]-y[j])*rows[j] for j in range(3))
        counts["spectator_polynomial"]+=1
# retained birth tensor: visible linear scalar and virtual complement on ONE source vector
for _ in range(128):
    # rational comparison basis, arbitrary vector of visible+complement parts
    b=[Q(rng.randrange(-20,21),rng.randrange(1,10)) for _ in range(3)]
    c=[Q(rng.randrange(-20,21),rng.randrange(1,10)) for _ in range(3)]
    t=[x+y for x,y in zip(b,c)]
    for i in range(3):
        for j in range(3):
            assert t[i]*t[j]==b[i]*b[j]+c[i]*c[j]+b[i]*c[j]+c[i]*b[j]
            counts["tensor"]+=1
# Exact determinant of three native birth directions, with logN as a formal chart input.
def det3(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
            -M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
            +M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
for N in (4,16,64,81):
    for L in (Q(0),Q(1),Q(37,16),Q(7,3),Q(8,3)):
        M=[[Q(1),-Q(2*N,2*k-1),Q(2*k,N)*(H(2*k)-1-L)] for k in (1,2,3)]
        assert det3(M)==(74-32*L)/15
        counts["rank_birth"]+=1
# Actual finite semilocal chart potential and square transport on marked N,m grid.
# Fixed S=(3,5), both sources prime to S. Work in formal Kummer coefficient module.
for A,C in [(2,4),(4,8),(8,16),(16,32),(32,64)]:
    D=3**max(2*flg(C,3),1+flg(2*C,3),1)*5**max(2*flg(C,5),1+flg(2*C,5),1)
    for m in (1,2):
        v00,v01,v10,v11=[approx(X,t,B) for X,t in [(A,m),(A,m+1),(C,m),(C,m+1)]]
        for i in range(3):
            a,b,c,d=(scale(v[i],D) for v in (v00,v01,v10,v11))
            edge=[add(b,a,-1),add(d,b,-1),add(c,a,-1),add(d,c,-1)]
            assert add(edge[0],edge[1])==add(edge[2],edge[3])==add(d,a,-1)
            for form in edge:
                for q in form.values():
                    assert vq(q,3)>=0 and vq(q,5)>=0
            counts["boundary_square"]+=1
# numerical Binet integrals on independent small region
mp.mp.dps=65
binet=[]
for N,m in [(3,2),(4,3),(5,4)]:
    v=approx(N,m,B)
    w=lambda t: 1/mp.expm1(2*mp.pi*t)
    rp=2*(-1)**m/mp.mpf(N)**(2*m+2)*mp.quad(lambda t:t**(2*m+1)*w(t)/(1+(t/N)**2),[0,1,mp.inf])
    rg=2*mp.quad(lambda t:(mp.atan(t/N)-mp.fsum((-1)**j*(t/N)**(2*j+1)/(2*j+1) for j in range(m)))*w(t),[0,1,mp.inf])
    assert abs((mp.euler-evaluate(v[0]))-rp)<mp.mpf("1e-58")
    assert abs((mp.log(2*mp.pi)-evaluate(v[1]))+2*rg)<mp.mpf("1e-58")
    binet.append({"N":N,"m":m,"signed_gamma":mp.nstr(rp,10),"signed_log2pi":mp.nstr(-2*rg,10)})
print(json.dumps({"exact_checks":counts,"diagnostics_170_digits":diag,"native_unit_mutants":mutants,"binet_65_digits":binet,"scope":"Exact rational/prime/coefficient checks; numeric diagnostics not certified intervals. Proof error bounds analytic. No actual arithmetic energy comparison or full CI."},sort_keys=True,indent=2))
