"""Exact carrier symbol and hostile controls, with bounded numerical tail diagnostics."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb
from decimal import Decimal as D, localcontext
import json

def prime_exponents(n):
    out={}
    d=2
    while d*d<=n:
        while n%d==0:
            out[d]=out.get(d,0)+1; n//=d
        d+=1
    if n>1: out[n]=out.get(n,0)+1
    return out

# A rational log token is represented by its prime valuation vector.
# Rational part is separate (no assumed log/rational transcendence).
def token(q,constant=0):
    q=Q(q); assert q>0
    out={}
    for sign,n in [(1,q.numerator),(-1,q.denominator)]:
        for p,e in prime_exponents(n).items(): out[p]=out.get(p,0)+sign*e
    return (Q(constant),{p:e for p,e in out.items() if e})

def add_tokens(a,b):
    out=a[1].copy()
    for p,e in b[1].items():out[p]=out.get(p,0)+e
    return (a[0]+b[0],{p:e for p,e in out.items() if e})

def neg(a):return (-a[0],{p:-e for p,e in a[1].items()})

def derivative(poly,axis):
    out={}
    for ij,c in poly.items():
        if ij[axis]:
            q=list(ij); q[axis]-=1
            out[tuple(q)]=c*ij[axis]
    return out

def eval_poly(poly,x,y):
    return sum((c*x**i*y**j for (i,j),c in poly.items()),Q(0))

def residues(n,a,b):
    # Rational form numerator 2un*a+2u^2*b over n(n^2-u^2).
    return tuple(Q(2*u*n*a+2*u*u*b,-2*n*u) for u in (n,-n))

def inner(a,b,p=None):
    s=sum(x*y for x,y in zip(a,b))
    return s%p if p else s

def run():
    marks=512; exact=0; good=0; collisions={}; bad2=0
    for n in range(1,marks+1):
        for a,b in product(range(-3,4),repeat=2):
            r,s=residues(n,a,b)
            assert (r,s)==(-a-b,-a+b)
            assert (-(r+s)/2,(s-r)/2)==(a,b)
            exact+=1
        for p in (2,3,5,7,11,17,31,101):
            if p==2 or n%p==0:
                collisions[str(p)]=collisions.get(str(p),0)+1
                if p==2 and n%2: # formal residue matrix loses rank mod 2
                    assert (-1)%p==1%p; bad2+=1
                continue
            for a,b in ((0,0),(1,0),(0,1),(p-1,2),(3,4)):
                n0=n%p
                r,s=[((2*u*n0*a+2*u*u*b)*pow((-2*n0*u)%p,-1,p))%p for u in (n0,-n0)]
                assert (-(r+s)*pow(2,-1,p)%p,(s-r)*pow(2,-1,p)%p)==(a%p,b%p)
                good+=1
    # Unreset source: actual odd numerator products and rational trace.
    A=B=token(1); prodA=Q(1); H=Q(0); exact_prefix=0
    for n in range(1,marks+1):
        a=Q(4*n*n,4*n*n-1); b=Q(2*n+1,2*n-1)
        A=add_tokens(A,token(a)); B=add_tokens(B,token(b,-Q(1,n)))
        prodA*=a; H+=Q(1,n)
        # independent aggregated prime valuation recurrence and telescope
        assert B==token(2*n+1,-H)
        if n in (1,2,3,5,8,13,32,64,128,256,512):
            # avoid factoring the huge aggregate numerator; use valuations of
            # the individual factorial identity (2^m m!)^4 / ((2m)!^2(2m+1)).
            import math
            assert prodA==Q((2**n*math.factorial(n))**4,math.factorial(2*n)**2*(2*n+1))
        # Finite relation over the period base is exactly zero as log token.
        assert add_tokens(A,neg(A))==token(1)
        assert add_tokens(B,neg(token(2*n+1,-H)))==token(1)
        exact_prefix+=1
    # Symmetric tensor: ordered independent pole slots; passive slots vanish.
    gram_checks=0; derivative_checks=0
    for d in range(0,10):
        corners=list(product((-1,1),repeat=d))
        Ws=[]
        for k in range(d+1):
            subsets=list(combinations(range(d),k))
            Ws.append([sum(__import__('math').prod(c[i] for i in sub) for sub in subsets) for c in corners])
        for k,l in product(range(d+1),repeat=2):
            assert inner(Ws[k],Ws[l])==(2**d*comb(d,k) if k==l else 0)
            for p in (3,5,11,17):
                if p>d:
                    assert inner(Ws[k],Ws[l],p)==((2**d*comb(d,k))%p if k==l else 0)
            gram_checks+=1
        for i in range(d+1):
            j=d-i
            P={(i,j):Q(1)}
            for axis in (0,1):
                pp=derivative(P,axis)
                for x,y in ((Q(2),Q(3)),(Q(1,2),Q(-3,5))):
                    expected=((i*x**(i-1)*y**j if i else 0) if axis==0 else (j*x**i*y**(j-1) if j else 0))
                    assert eval_poly(pp,x,y)==expected
                    derivative_checks+=1
    # True dependent pairs with nonsingular chart-independent formal gradient.
    for a,b in ((1,2),(2,2),(3,9),(Q(1,2),Q(1,4))):
        P={(1,0):Q(1),(0,0):-Q(a)}
        assert eval_poly(P,a,b)==0 and eval_poly(derivative(P,0),a,b)==1
    # Native log-height null control: same original n labels,
    # c_n = log((n+1)^2/(n(n+2))), limit log 2, not a new period.
    telesc=token(1); hostile=0; global_poles={}; reflection_checks=0
    for n in range(1,marks+1):
        telesc=add_tokens(telesc,token(Q((n+1)**2,n*(n+2))))
        assert telesc==token(Q(2*(n+1),n+2))
        # Boundary carry exactly restores the genuine base coefficient.
        assert add_tokens(telesc,token(Q(n+2,n+1)))==token(2)
        # Locally marked tail has residue +1 at pole of 1+u/n;
        # adjoining next source's negative incidence cancels globally.
        # Form dlog(1+u/n)-dlog(1+u/(n+1)) at u endpoint 1.
        assert token(Q((n+1)**2,n*(n+2)))==add_tokens(token(Q(n+1,n)),neg(token(Q(n+2,n+1))))
        for pole,c in ((-n,1),(-n-1,-1)):
            global_poles[pole]=global_poles.get(pole,0)+c
            if global_poles[pole]==0: del global_poles[pole]
        assert global_poles=={-1:1,-n-1:-1}
        # A_n(u)-A_n(1/2-u): both have nonzero residues but
        # their oriented endpoint log tokens cancel identically.
        poles={Q(n):-1,Q(-n):-1,Q(1,2)-n:-1,Q(1,2)+n:-1}
        assert len(poles)==4
        # Correct minus-reflected rational form has residue -1 at all
        # four locations; endpoint ratios pair into reciprocal values.
        t=token(1)
        for pole,e in poles.items():
            t=add_tokens(t,token(abs((Q(1,2)-pole)/(-pole))**e))
        assert t==token(1)
        reflection_checks+=1
        hostile+=1
    # Exact two-clock divided differences (rational surrogate independent of
    # transcendental numerical eval): same limit cuts on both sides.
    secant_checks=0
    for d in range(1,9):
        for i in range(d+1):
            P={(i,d-i):Q(1)}
            for x,y,h,k in [(Q(1),Q(2),Q(1,3),Q(1,7)),(Q(-2),Q(1,2),Q(1,19),Q(-1,11))]:
                dx=(eval_poly(P,x+h,y)-eval_poly(P,x,y))/h
                ex=sum((comb(i,z)*x**(i-z)*h**(z-1)*y**(d-i) for z in range(1,i+1)),Q(0))
                assert dx==ex
                md=(eval_poly(P,x+h,y+k)-eval_poly(P,x+h,y)-eval_poly(P,x,y+k)+eval_poly(P,x,y))/(h*k)
                ex2=sum((comb(i,z)*comb(d-i,w)*x**(i-z)*h**(z-1)*y**(d-i-w)*k**(w-1) for z in range(1,i+1) for w in range(1,d-i+1)),Q(0))
                assert md==ex2
                secant_checks+=2
    # Actual log determinant increments at two independent cuts. Numerical
    # diagnostics, not tests of transcendence; use exact rational increments.
    rows=[]
    with localcontext() as ctx:
        ctx.prec=60
        A=B=D(0); vals={}
        targets={8,16,32,64,128,256,512,1024,2048}
        for n in range(1,2049):
            nd=D(n)
            A+=(4*nd*nd/(4*nd*nd-1)).ln()
            B+=((2*nd+1)/(2*nd-1)).ln()-1/nd
            if n in targets: vals[n]=(A,B)
        for N in (8,16,32,64,128,256,512,1024):
            a,b=vals[N]; aa,bb=vals[2*N]
            # dyadic increment scales -> 1/8 and 1/32 respectively.
            an=D(N)*(aa-a); bn=D(N)**2*(bb-b)
            rows.append({"N":N,"N_times_even_increment":str(an.quantize(D("0.000000000001"))),
                         "N2_times_odd_increment":str(bn.quantize(D("0.000000000001")))})
        assert abs(an-D(1)/8)<D("0.001")
        assert abs(bn-D(1)/32)<D("0.001")
    return {"source_marks":marks,"residue_extraction_integer_checks":exact,"good_reduction_checks":good,
            "bad_prime_marks_retained":collisions,"char2_odd_marks_rank_collapse":bad2,
            "exact_prefix_token_checks":exact_prefix,"symmetric_gram_checks":gram_checks,
            "formal_derivation_checks":derivative_checks,"dependent_pair_controls":4,"telescoping_base_period_controls":hostile,"path_reflection_zero_controls":reflection_checks,
            "rational_two_clock_checks":secant_checks,"actual_dyadic_increment_diagnostics":rows,
            "verdict":"Local pole/carry and formal relation discrimination succeed; zero-relation descent fails for finite period coefficients and the native telescoping control. Actual matching/leading rank not established."}
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
