#!/usr/bin/env python3
"""Exact finite algebra and numerical determinant controls; not a transcendence proof."""
import itertools, math, random, json
from fractions import Fraction as Q
from collections import Counter
import mpmath as mp

def rref(A,p=None):
    A=[[Q(x) if p is None else int(x)%p for x in row] for row in A]
    if not A: return A,[]
    m,n=len(A),len(A[0]); piv=[]
    for j in range(n):
        k=len(piv)
        i=next((i for i in range(k,m) if A[i][j]),None)
        if i is None: continue
        A[k],A[i]=A[i],A[k]
        inv=1/A[k][j] if p is None else pow(A[k][j],-1,p)
        A[k]=[x*inv if p is None else x*inv%p for x in A[k]]
        for i in range(m):
            if i==k: continue
            x=A[i][j]
            A[i]=[v-x*w if p is None else (v-x*w)%p for v,w in zip(A[i],A[k])]
        piv.append(j)
        if len(piv)==m: break
    return A,piv

def rank(A,p=None):return len(rref(A,p)[1])
def ker(A,p=None):
    B,piv=rref(A,p); n=len(A[0]); out=[]
    for j in range(n):
        if j in piv: continue
        v=[0]*n;v[j]=1
        for i,k in enumerate(piv):v[k]=-B[i][j] if p is None else -B[i][j]%p
        out.append(v)
    return out
def matvec(A,v):return [sum(x*y for x,y in zip(row,v)) for row in A]
def pairs(A,D):return [row+other for row,other in zip(A,D)]
def cols_to_rows(cols,m):return [list(row) for row in zip(*cols)] if cols else [[] for _ in range(m)]

# Generic quotient rank law, evaluated independently through an explicit kernel basis.
rng=random.Random(417976); count=0; mods=0; guards=0
for i in range(250):
    n,t,m,r=[rng.randint(1,6) for _ in range(4)]
    mk=lambda a,b:[[rng.randint(-3,3) for _ in range(b)] for __ in range(a)]
    E,S,D=mk(t,n),mk(m,n),mk(m,r)
    # Inject some exact guarded maps S=A E+D C.
    if i%3==0:
        A,C=mk(m,t),mk(r,n)
        S=[[sum(A[j][k]*E[k][l] for k in range(t))+sum(D[j][k]*C[k][l] for k in range(r)) for l in range(n)]for j in range(m)]
    B=[row+[0]*r for row in E]+pairs(S,D)
    rq=rank(B)
    for p in [None,2,3,5,7,11,31]:
        e,d=rank(E,p),rank(D,p)
        K=ker(E,p); image=cols_to_rows([matvec(S,k) for k in K],m)
        defect=rank(pairs(image,D),p)-d
        assert rank(B,p)==e+d+defect
        count+=1
        if i%3==0:
            assert defect==0;guards+=1
        if p is not None:
            assert rank(B,p)<=rq;mods+=1

# Exact Haar symmetric tensor basis: functions at all sign corners.
# Integer unnormalised basis; inner-product norm square is 2^n * binomial(n,k).
haar=[]
for n in range(0,10):
    subsets=[list(itertools.combinations(range(n),k)) for k in range(n+1)]
    V=[[sum(math.prod(s[j] for j in subset) for subset in subs) for subs in subsets]
       for s in itertools.product([-1,1],repeat=n)]
    G=[[sum(row[i]*row[j] for row in V) for j in range(n+1)] for i in range(n+1)]
    assert G==[[2**n*math.comb(n,i) if i==j else 0 for j in range(n+1)]for i in range(n+1)]
    assert rank(V)==n+1
    for p in (3,5,7,11):
        assert rank(V,p)==n+1
    # characteristic 2 cannot distinguish signs for n>0
    if n:assert rank(V,2)<n+1
    haar.append({"degree":n,"rank":n+1,"corners":2**n})

# Elliptic curve trace relation; count points independently with brute force.
E_rows=[]
for p in (3,5,7,11,13,17,19,23,29,31,37,41):
    card=1+sum((y*y-x*x*x+x)%p==0 for x in range(p) for y in range(p))
    a=p+1-card
    # char polynomial model: h=[[0,-p],[1,a]]; det(h)*tr(h^-1)=tr(h).
    inv_trace=Q(a,p)
    assert p*inv_trace==a
    if p%4==3: assert a==0
    E_rows.append({"p":p,"points":card,"trace":a})

# Direct finite-field trace test (unrelated to the point-count tautology).
trace_checks=0
for p in (3,5,7,11,31):
    for _ in range(200):
        a,b,c,d=[rng.randrange(p) for _ in range(4)]
        det_h=(a*d-b*c)%p
        if det_h==0: continue
        ia,ib,ic,id_=[x*pow(det_h,-1,p)%p for x in (d,-b,-c,a)]
        assert (a*ia+b*ic)%p==1 and (a*ib+b*id_)%p==0
        assert (c*ia+d*ic)%p==0 and (c*ib+d*id_)%p==1
        assert (a+d-det_h*(ia+id_))%p==0
        trace_checks+=1
    assert rank([[1,1],[-1,1]],p)==2
assert rank([[1,1],[-1,1]],2)==1

# Clean support on common integer operand lattice. Bad positions remain counted.
sieve=[]
for M,p in itertools.product((17,64,257,1024),(5,7,11,31,101)):
    bad=[n for n in range(1,M+1) if n%p==0 or (2*n-1)%p==0 or (2*n+1)%p==0]
    assert len(bad)<=3*math.ceil(M/p)
    assert len(bad)+sum(n%p!=0 and (2*n-1)%p!=0 and (2*n+1)%p!=0 for n in range(1,M+1))==M
    sieve.append({"M":M,"prime":p,"bad":len(bad),"clean":M-len(bad)})

# Determinant checks: direct log product, closed form, even/odd finite product.
mp.mp.dps=65
det=[]
for m in (16,64,256,1024,4096):
    L={}
    for z in (mp.mpf(1),mp.mpf('0.5'),mp.mpf('-0.5')):
        finite=mp.fsum(mp.log1p(z/n)-z/n for n in range(1,m+1))
        target=-mp.euler*z-mp.loggamma(1+z)
        tail=abs(target-finite)
        bound=z*z/(2*m*(1-abs(z)/(m+1)))
        assert tail<=bound
        L[str(z)]=finite
        det.append({"m":m,"z":str(z),"tail_abs":mp.nstr(tail,14),"bound":mp.nstr(bound,14)})
    a,b=L['0.5'],L['-0.5']
    assert abs(a+b-mp.fsum(mp.log1p(-mp.mpf(1)/(4*n*n)) for n in range(1,m+1)))<mp.mpf('1e-57')
    assert abs(a-b-(mp.log(2*m+1)-mp.harmonic(m)))<mp.mpf('1e-57')
    # determinant factors rational before the exponential counterterm.
    ap=math.prod(Q(2*n+1,2*n) for n in range(1,m+1))
    am=math.prod(Q(2*n-1,2*n) for n in range(1,m+1))
    assert ap==(2*m+1)*am

# Model fails if same-lattice condition discarded; real-small is not exact zero.
assert rank([[1,0],[0,Q(1,10**8)]])==2
assert rank([[1,0],[0,0]])==1
assert rank([[0]])==0 and rank([[1]],5)==1 # mutation, not reduction

xi=mp.euler+mp.log(2*mp.pi)
assert abs(1+mp.diff(mp.zeta,-1)/mp.zeta(-1)+mp.diff(mp.zeta,2)/mp.zeta(2)-xi)<mp.mpf('1e-58')
assert abs(mp.log(8)-2*(-mp.euler/2-mp.loggamma(mp.mpf('1.5')))-xi)<mp.mpf('1e-58')
result={"finite_field_trace_checks":trace_checks,"block_rank_checks":count,"arithmetic_no_increase_checks":mods,"guard_checks":guards,
"haar":haar,"elliptic_point_counts":E_rows,"sieve":sieve,"determinant":det,
"qualification":"Finite exact checks and numerical analytic calibration only. No actual-period relation lift tested."}
print(json.dumps(result,indent=2))
