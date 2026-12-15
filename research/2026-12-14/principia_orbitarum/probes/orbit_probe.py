"""Exact root audit: rotation representation, integral rail matrix, word swaps.
No asymptotic estimate is promoted by this finite probe.
"""
from fractions import Fraction as F
from collections import Counter,defaultdict
from math import gcd
from pathlib import Path
import json
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

checks=Counter()
def off(w,n):
    k=c=0
    for j in range(n):
        if w>>j&1:c=3*c+2**j;k+=1
    return k,c
def rot(w,n):return (w>>1)|((w&1)<<(n-1))
def orbit(w,n):
    a=[];v=w
    while v not in a:a.append(v);v=rot(v,n)
    return a
def mul_poly(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def polynomial(roots):
    p=[F(1)]
    for x in roots:p=mul_poly(p,[x,F(1)])
    return p

def affine_poly(p,a,b):
    out=[F(0)]*len(p);power=[F(1)]
    for c in p:
        for i,x in enumerate(power):out[i]+=c*x
        power=mul_poly(power,[b,a])
    return out

strata=[];swap_classes=Counter();partial=None
for n in range(1,13):
    seen=set();node_den=defaultdict(Counter)
    for w in range(2**n):
        if w in seen:continue
        words=orbit(w,n);seen.update(words)
        k,c=off(w,n);D=2**n-3**k
        cs=[off(v,n)[1] for v in words]
        g=gcd(c,abs(D));q=abs(D)//g
        assert all(gcd(z,abs(D))==g for z in cs)
        checks['rotation_denominator']+=len(words)
        for v,z,znext in zip(words,cs,cs[1:]+cs[:1]):
            b=v&1
            assert 2*znext==3**b*z+b*D
            checks['rotation_affine']+=1
        if len(words)==n:
            node_den[k][q]+=n
            # Primitive rotation action is free: nonidentity shifts have zero trace.
            assert all(rot(w,n)!=w for _ in [0]) if n>1 else True
            for j in range(1,n):
                assert all(words[(i+j)%n]!=words[i] for i in range(n))
                checks['free_rotation_trace']+=1
            if D>0 and 1<g<D and partial is None:
                partial={'n':n,'k':k,'word':''.join(str((w>>i)&1) for i in range(n)),'D':D,'gcd':g,'denominator':q,'states':[str(F(z,D)) for z in cs]}
        if D>0 and k and len(words)==n and n<=9:
            xs=[F(z,D) for z in cs]
            O=[x for x,v in zip(xs,words) if v&1];E=[x for x,v in zip(xs,words) if not v&1]
            po,pe=polynomial(O),polynomial(E)
            lhs=[2**n*a for a in mul_poly(po,pe)]
            rhs=[3**k*a for a in mul_poly(affine_poly(po,F(2,3),F(1,3)),affine_poly(pe,F(2),F(0)))]
            assert lhs==rhs;checks['spectral_polynomial']+=1
            for alpha in (F(0),F(1,3),F(1)):
                product=F(1)
                for x,v in zip(xs,words):
                    product*=1+((1-alpha)/(3*(x+alpha)) if v&1 else alpha/(x+alpha))
                assert product==F(2**n,3**k)
                checks['origin_defect']+=1
            for h in (1,2,3):
                lhs=(2**h-1)*sum(x**h for x in E)
                rhs=(3**h-2**h)*sum(x**h for x in O)
                from math import comb
                rhs+=sum(comb(h,j)*3**j*sum(x**j for x in O) for j in range(h))
                assert lhs==rhs;checks['moment_identity']+=1
        # Adjacent transposition within the same necklace is an arithmetic unit.
        ww=set(words)
        for v in words:
            for j in range(n-1):
                if ((v>>j)&3) in (1,2):
                    v2=v^(3<<j)
                    if v2 in ww:
                        assert gcd(off(v2,n)[1]-off(v,n)[1],abs(D))==1
                        assert g==1
                        swap_classes[(n,k)]+=1;checks['in_orbit_swap']+=1
        # Endpoint exchange pair in one necklace.
        if n>=2:
            for v in words:
                if v&1 and not(v>>(n-1)&1):
                    v2=v^1^(1<<(n-1))
                    if v2 in ww:
                        c1=off(v,n)[1];c2=off(v2,n)[1]
                        assert c2==3*c1+D-2**(n-1) and g==1
                        checks['endpoint_swap']+=1
    for k,count in node_den.items():
        assert all(v%n==0 for v in count.values());checks['denominator_sector_ranks']+=len(count)
        if n in (4,5,6,8):strata.append({'n':n,'k':k,'primitive_denominator_words':dict(count)})

# Integer lattice matrix audit is separate from iterative offset generation.
for n in range(1,8):
    for w in range(2**n):
        bs=[w>>i&1 for i in range(n)];k,c=off(w,n);D=2**n-3**k
        M=sp.zeros(n)
        for i,b in enumerate(bs):M[i,i]-=3**b;M[i,(i+1)%n]+=2
        assert M.det()==(-1)**(n-1)*D;checks['matrix_determinant']+=1
        sn=smith_normal_form(M,domain=sp.ZZ)
        assert [abs(int(sn[i,i])) for i in range(n)]==[1]*(n-1)+[abs(D)]
        checks['smith_normal_form']+=1
        ell=sp.Matrix([[2**i*3**sum(bs[i+1:]) for i in range(n)]])
        assert list(ell*M)==[D]+[0]*(n-1)
        assert (ell*sp.Matrix(bs))[0]==c
        checks['cokernel_functional']+=2
        states=[];v=w
        for i in range(n):states.append(sp.Rational(off(v,n)[1],D));v=rot(v,n)
        assert M*sp.Matrix(states)==sp.Matrix(bs);checks['matrix_solution']+=1

# Explicit mechanical words: floor/ceiling construction, not enumeration.
for n in range(2,161):
    for k in range(1,n):
        upper=[((i+1)*k+n-1)//n-(i*k+n-1)//n for i in range(n)]
        lower=[((i+1)*k)//n-(i*k)//n for i in range(n)]
        w=sum(b<<i for i,b in enumerate(upper));_,c=off(w,n);D=2**n-3**k
        d=gcd(n,k);n0=n//d;k0=k//d
        expected=abs(2**n0-3**k0)
        assert F(c,D).denominator==expected;checks['mechanical_reduced_denominator']+=1
        if d==1:
            assert upper[0]==1 and upper[-1]==0 and lower[0]==0 and lower[-1]==1 and upper[1:-1]==lower[1:-1]
            t=pow(k,-1,n)
            assert lower==[upper[(i+t)%n] for i in range(n)]
            assert lower==upper[::-1]
            assert gcd(c,abs(D))==1
            checks['mechanical_rotation_and_gcd']+=4
        if D>0 and expected==1:
            assert (n0,k0)==(2,1);checks['mechanical_integer_exception']+=1

# Gamma ratios certified as products of rational rising factorials.
def rising(a,r):
    z=F(1)
    for i in range(r):z*=a+i
    return z
for m in range(7,100,2):
    if gcd(m,6)>1:continue
    d=4 if m%6==1 else 2
    for k in range(1,41):
        a=[x for x in range(m,m+6*k+1) if gcd(x,6)==1][:k]
        direct=F(1)
        for x in a:direct*=F(3*x+1,3*x)
        h=(k+1)//2;l=k//2
        gamma=rising(F(m,6)+F(1,18),h)/rising(F(m,6),h)
        gamma*=rising(F(m+d,6)+F(1,18),l)/rising(F(m+d,6),l)
        assert direct==gamma;checks['gamma_rational_identity']+=1

# A cyclic invariant projection need not fill every Fourier sector: diagonal
# arithmetic projection is essential. The rank-one constant projector commutes.
J=sp.ones(5)/5
R=sp.zeros(5)
for i in range(5):R[(i+1)%5,i]=1
assert J*J==J and J*R==R*J and J.rank()==1
checks['commutation_only_countermodel']+=1
print(json.dumps({'checks':dict(checks),'total_exact_checks':sum(checks.values()),'primitive_strata':strata,
 'partial_denominator_control':partial,'mechanical_max_length':160},indent=2,sort_keys=True))
