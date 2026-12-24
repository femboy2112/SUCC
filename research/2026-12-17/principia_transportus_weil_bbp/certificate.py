"""Exact WBT-02/03/03b/06 arithmetic, no numerical zeros or digit data."""
from fractions import Fraction as F
from math import gcd, isqrt, lcm
import json

def poles(n, chart):
    if chart=="P":
        return [(4,8*n-7),(-2,8*n-4),(-1,8*n-3),(-1,8*n-2)]
    return [(2,4*n-3),(2,8*n-5),(1,2*(2*n-1)),(-1,2*(8*n-1))]

def force(n, chart="P"):
    return sum((F(c,d) for c,d in poles(n,chart)),F(0))

def tape(limit, chart="P"):
    u=[F(0)]
    for n in range(1,limit+1):
        u.append(16*u[-1]+force(n,chart))
    return u

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def fresh(B, mixed=False):
    return [p for p in range(8*B+1,16*B-8)
            if prime(p) and (mixed or p%4==1)]

def birth(p):
    return p//8+1

def p_component(x,p):
    if x.denominator%p:
        return 0
    d=x.denominator//p
    assert d%p
    return x.numerator*pow(d,-1,p)%p

def coeff(p,chart):
    residue=p%8
    if chart=="P":
        return {1:4,5:-1}.get(residue,0)
    return {3:2,7:-pow(2,-1,p)}.get(residue,0)

def block_sizes(B, ps):
    starts=sorted({B,2*B}|{birth(p) for p in ps})
    return [v-u for u,v in zip(starts,starts[1:])]

def check_fresh(B):
    P,Q=tape(2*B-1),tape(2*B-1,"Q")
    ps=fresh(B,True)
    L=lcm(*(d for n in range(1,2*B) for ch in ("P","Q") for _,d in poles(n,ch)))
    check=0
    for p in ps:
        assert L%p==0 and L%(p*p)!=0
        for n in range(B,2*B):
            for ch,t in [("P",P),("Q",Q)]:
                predicted=coeff(p,ch)*pow(16,n-birth(p),p)%p if n>=birth(p) else 0
                assert p_component(t[n],p)==predicted
                check+=1
            for h,k in [(1,-1),(3,5),(-7,2)]:
                c=h*coeff(p,"P")+k*coeff(p,"Q")
                predicted=c*pow(16,n-birth(p),p)%p if n>=birth(p) else 0
                assert p_component(h*P[n]+k*Q[n],p)==predicted
                if n>=birth(p):
                    assert predicted!=0
                check+=1
        # All residues are visited in the conditional nonzero-unit mean.
        c=coeff(p,"P")+coeff(p,"Q")
        assert sorted((a*c)%p for a in range(1,p))==list(range(1,p))
    # Reconstruct the true P/Q seam using CRT disjoint factors.
    prod=1
    for p in ps: prod*=p
    rest=L//prod
    for n in range(B,2*B):
        for t in (P,Q):
            base=t[n]-sum((F(p_component(t[n],p),p) for p in ps),F(0))
            assert rest%base.denominator==0
            check+=1
    return {"B":B,"P_fresh":len(fresh(B)),"joint_fresh":len(ps),
            "P_max_block":max(block_sizes(B,fresh(B))),
            "joint_max_block":max(block_sizes(B,ps)),
            "component_checks":check}

def check_null():
    # Cross multiplication calibrates the exact derivative of the log primitive.
    points=0
    for j in range(101):
        x=F(j,100)
        cp=4-2*x**3-x**4-x**5
        cq=4*x+2*x*x+2*x**3-x**6/2
        assert (cp-cq)/(16-x**8)==-x/(2*(2-x*x))-(x-1)/(2*(x*x-2*x+2))
        points+=1
    return points

def check_early_mutation(N=3,limit=80):
    P,Q=tape(limit),tape(limit,"Q")
    # alpha lies between partial sums and partial plus the tail bound.
    alpha0=tape(32)[32]/16**32
    denom=2**90
    k=F((alpha0*denom).__floor__(),denom)
    assert abs(k-alpha0)<F(1,2**90)
    # Construct from actual rational approximants, retaining dyadic perturbations.
    shifts=[F(0)]*(N+1)
    checks=0
    for n in range(N+1,limit+1):
        terms=n+12
        t=sum((force(n+j)/16**j for j in range(1,terms+1)),F(0))
        tail_bound=F(1,16**terms*(8*(n+terms)+1)**2)
        den=2**(n+22)
        target=16**n*k-P[n]-t
        d=F((target*den).__floor__(),den)
        assert d.denominator&(d.denominator-1)==0
        shifts.append(d)
        delta=d-16*shifts[n-1]
        assert delta.denominator&(delta.denominator-1)==0
        error=F(1,den)+tail_bound
        # Tiny perturbation after transition; exact rational bounds.
        if n>N+1:
            assert abs(delta)<=error+16*prev_error
        else:
            assert abs(delta)<F(1,10**5)
        distance=min((P[n]+d)%1,(-P[n]-d)%1)
        if (16**n*k).denominator==1:
            assert distance<=F(1,(8*n+1)**2)+error
            checks+=1
        assert (P[n]+d)-(Q[n]+d)==P[n]-Q[n]
        prev_error=error
    # Odd-primary invariance at every chosen p in every tested shell.
    invariant=0
    for B in (5,9,16,32):
        for p in fresh(B,True):
            for n in range(B,2*B):
                assert p_component(P[n]+shifts[n],p)==p_component(P[n],p)
                assert p_component(Q[n]+shifts[n],p)==p_component(Q[n],p)
                invariant+=2
    return {"literal_prefix":N,"last_clock":limit,"small_phase_checks":checks,
            "odd_component_invariance_checks":invariant}

def check_cyclotomic():
    # Norm at integer q splits exactly into cyclotomic polynomials.
    # Check independent Mobius product via divisor recursion and mu.
    def mu(n):
        s=1
        for p in range(2,isqrt(n)+1):
            if n%p==0:
                n//=p
                if n%p==0: return 0
                s=-s
        return -s if n>1 else s
    count=0
    for q in (2,3,5):
        vals={}
        for m in range(1,80):
            earlier=1
            for d in range(1,m):
                if m%d==0: earlier*=vals[d]
            val=F(q**m-1,earlier)
            assert val.denominator==1
            vals[m]=val.numerator
            mob=F(1)
            for d in range(1,m+1):
                if m%d==0: mob*=F(q**d-1)**mu(m//d)
            assert val==mob
            phi=sum(gcd(a,m)==1 for a in range(1,m+1))
            assert F(val,q**phi)==mob/q**phi
            count+=1
    return count

def receipt():
    return {"fresh_prime_cases":[check_fresh(B) for B in (7,13,31,64,127)],
            "cyclotomic_integer_norm_checks":check_cyclotomic(),
            "null_primitive_exact_points":check_null(),
            "mutant":check_early_mutation(),
            "status":"exact rational finite checks; no universal or selected-phase claim"}

if __name__=="__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))
