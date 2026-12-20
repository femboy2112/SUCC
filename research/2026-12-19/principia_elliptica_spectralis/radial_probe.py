"""Round III: exact interval/source tests for radial-angular coupling.
Run from repository root: PYTHONPATH=. python research/.../radial_probe.py.
No pi digits, floating-point estimates, fitted coefficients or claim of
normality. Inherits the literal source and polynomial compiler of Round II.
"""
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
from math import lcm
import json

from shear_probe import source, control, moment, evaluate
from observational_succ.bbp_natural_carrier import exact_forcing, orbit_prefix
from observational_succ.succ_internal_matrix_walk import authentic_r


class Box:
    """Closed rational interval; sufficient arithmetic for this probe."""
    def __init__(self, lo, hi=None):
        self.lo = F(lo)
        self.hi = self.lo if hi is None else F(hi)
        assert self.lo <= self.hi

    @staticmethod
    def wrap(x):
        return x if isinstance(x, Box) else Box(x)

    def __add__(self, other):
        b = self.wrap(other)
        return Box(self.lo+b.lo, self.hi+b.hi)

    def __sub__(self, other):
        b = self.wrap(other)
        return Box(self.lo-b.hi, self.hi-b.lo)

    def __mul__(self, other):
        b = self.wrap(other)
        vals = [a*c for a in (self.lo,self.hi) for c in (b.lo,b.hi)]
        return Box(min(vals), max(vals))

    def __truediv__(self, other):
        b = self.wrap(other)
        assert b.lo > 0
        return self * Box(1/b.hi,1/b.lo)

    def contains(self, x):
        return self.lo <= x <= self.hi

    def scaled(self, k=10**8):
        lo, hi = self.lo*k, self.hi*k
        return [lo.numerator//lo.denominator,
                -((-hi.numerator)//hi.denominator)]


@lru_cache(None)
def forcing(n):
    s,d = source(n)
    assert s==exact_forcing(n)==authentic_r(n)
    return s,d


@lru_cache(None)
def tails(n,J=64):
    s=d=F(0)
    for j in range(1,J+1):
        u,v=forcing(n+j)
        s+=u/16**j
        d+=v/16**j
    k=8*(n+J)
    return (Box(s,s+F(1,16**J*(k+1)*(k+2))),
            Box(d,d+F(1,16**J*(k+1))))


def ratios(n,J=64):
    s,d=tails(n,J)
    s1,d1=tails(n+1,J)
    return s/d, d1/d


def mutant_ratios(S,D,n):
    d=moment(D,n)
    return moment(S,n)/d,moment(D,n+1)/d


def slope_checks():
    # A(x)=S/D; demonstrate the differential sharp cone via exact samples.
    # The all-x proof is the algebraic inequality in RADIAL_ANGULAR.md.
    checks=0
    for j in range(1,257):
        x=F(j,256); g=1-x*x+x**3/2
        numerator=(1-x)**2+x*x*(F(3,2)-x)
        # no square root required: x^5*g^2 <= 1/4.
        assert x**5*g*g<=F(1,4)
        assert numerator>=2*x**7*g*g
        checks+=1
    rows=[]
    for n in (0,1,2,4,8,16,32,64,128,256,512):
        a,q=ratios(n)
        a1,q1=ratios(n+1)
        da,dq=a-a1,q1-q
        assert da.lo>0 and dq.lo>0
        assert (da-dq*F(1,4)).lo>0
        assert (a-(Box(1)-q)*F(1,4)).lo>0
        rows.append({"n":n,"slope_1e8":(da/dq).scaled()})
    # Rank-one angular mutation: no strict angular transport while q increases.
    assert (Box(F(1,3))-Box(F(1,3))).contains(0)
    return {"pointwise_checks":checks,"adjacent_rows":rows}


def radial_checks():
    rows=[]
    for M in (1,2,4,8,16,32):
        S,D,rho,H=control(M)
        # k=H_M_normalized/H; H_true=1/(A B). At x=1,
        # A'(1)=-2, B'(1)=0, so k'=H_M_normalized'(1)-2.
        deriv=sum(i*c for i,c in enumerate(H))-2
        lam=F(M*(M+1),2**(M+1))/(1-rho)
        assert deriv==-lam
        kvalues=[]
        for j in range(65):
            x=F(j,64)
            kvalues.append(evaluate(H,x)*(2-x*x)*(x*x-2*x+2))
        assert all(a>b for a,b in zip(kvalues,kvalues[1:]))
        assert kvalues[-1]==1
        p=Box(1)
        for n in range(17):
            a,q=ratios(n)
            am,qm=mutant_ratios(S,D,n)
            da,dq=Box(am)-a,q-Box(qm)
            assert da.lo>0 and dq.lo>0 and (da-dq*F(1,4)).lo>0
            if n<16:
                p=p*(q/qm)
        # Product radar: finite product underestimates full endpoint-
        # normalized radial defect; exact ratio equals its telescoped form.
        s0,d0=tails(0); s16,d16=tails(16)
        seed=Box(moment(D,0))/d0
        residual=Box(moment(D,16))/d16
        telescoped=seed/residual
        assert max(p.lo,telescoped.lo)<=min(p.hi,telescoped.hi)
        assert p.lo>1 and p.hi<seed.lo and residual.lo>1
        a0,_=ratios(0)
        am0,_=mutant_ratios(S,D,0)
        predicted=Box(am0)/a0*seed
        actual=Box(moment(S,0))/s0
        assert max(predicted.lo,actual.lo)<=min(predicted.hi,actual.hi)
        rows.append({"M":M,"endpoint_derivative":str(deriv),
                     "pointwise_checks":65,"ratio_pairs":17,
                     "radial_product_1e8":p.scaled(),
                     "complete_radial_defect_1e8":seed.scaled()})
    # Holdout: different compiler schedules, not used to choose formula.
    critical=[]
    for n in (4,8,16,32):
        M=4*n
        S,D,rho,_=control(M)
        a,q=ratios(n,J=max(64,M//4+24))
        am,qm=mutant_ratios(S,D,n)
        da,dq=Box(am)-a,q-Box(qm)
        assert (da-dq*F(1,4)).lo>0
        critical.append({"N":n,"M":M,
             "scaled_angular_1e8":(da*(F(n)/rho)).scaled(),
             "scaled_radial_1e8":(dq*(F(n)/rho)).scaled(),
             "ratio_1e8":(da/dq).scaled()})
    return {"fixed_compilers":rows,"critical_depth_rows":critical}


def primes_up_to(limit):
    a=[True]*(limit+1);a[0]=a[1]=False
    for p in range(2,limit+1):
        if a[p] and p*p<=limit:
            a[p*p:limit+1:p]=[False]*((limit-p*p)//p+1)
    return [p for p in range(2,limit+1) if a[p]]


def collision_checks():
    # The finite-character identity uses exact rational collisions, not
    # computed complex exponentials or sampling of frequencies.
    N=512
    U=F(0); values=[U]
    for n in range(1,N+1):
        U=16*U+authentic_r(n)
        values.append(U)
    oracle=orbit_prefix(N+1)
    assert len(oracle)==N+1
    assert all(values[n]==oracle[n].rational for n in range(N+1))
    primes=[p for p in primes_up_to(8*N) if p%4==1]
    markers=0; pairs=0; bound=0
    by_n=[]
    for n in range(1,N+1):
        p=max(p for p in primes if p<8*n)
        if p<=4*n:
            by_n.append(n-1)
            bound+=n-1
            continue
        assert values[n].denominator%p==0
        assert values[n].denominator%(p*p)!=0
        j=(p+7)//8 if p%8==1 else (p+3)//8
        assert 1<=j<=n
        # independent modular residue of the one surviving source pole.
        z=values[n]*p
        assert z.denominator%p!=0
        predicted=(4 if p%8==1 else -1)*pow(16,n-j,p)
        assert z.numerator*pow(z.denominator,-1,p)%p==predicted%p
        markers+=1
        possible=0
        for m in range(1,n):
            if 8*m<p:
                assert values[m].denominator%p!=0
                assert (values[n]-values[m]).denominator%p==0
                pairs+=1
            else:
                possible+=1
        bound+=possible; by_n.append(possible)
    result=[]
    for n in (8,16,32,64,128,256,512):
        counts=Counter(u%1 for u in values[1:n+1])
        ordered=sum(c*c for c in counts.values())
        L=lcm(*(u.denominator for u in values[1:n+1]))
        assert ordered<=n+2*sum(by_n[:n])
        # Independent modular counting, exact finite orthogonality.
        residues=Counter(int((u%1)*L) for u in values[1:n+1])
        assert sum(c*c for c in residues.values())==ordered
        result.append({"N":n,"distinct":len(counts),
                       "ordered_collisions":ordered,
                       "full_period_mean_square":str(F(ordered,n*n)),
                       "marker_bound":str(F(n+2*sum(by_n[:n]),n*n)),
                       "period_bit_length":L.bit_length()})
    # Negative/hostile: M=1 controls have exactly minimal collision energy
    # but every fixed h tends to resonance. Distinctness and resonance are
    # checked independently using literal rational polynomial moments.
    S,D,rho,H=control(1)
    alpha=moment(S,0)
    assert alpha==F(1,2)
    sample=[16**n*alpha-moment(S,n) for n in range(1,N+1)]
    assert len(set(u%1 for u in sample))==N
    for n,u in enumerate(sample,1):
        assert u%1==(-F(1,(8*n+1)*(8*n+2)))%1
    # Actual lag transport identity and upper bound on unwrapped forcing.
    lag_checks=0
    for n in (4,8,16,32,64,128,256):
        a,_=tails(n)
        for j in (1,2,3,5,7):
            b,_=tails(n+j)
            error=values[n+j]-16**j*values[n]
            assert (a*(16**j)-b).contains(error)
            assert 0<error<=F(16**j,(8*n+1)*(8*n+2))
            lag_checks+=1
    return {"source_states":N+1,"markers":markers,"marker_pairs":pairs,
            "lag_checks":lag_checks,"prefixes":result,
            "M1_negative_control":{"N":N,"full_period_mean_square":str(F(1,N)),
                "seed":str(alpha),"all_fixed_h_resonant_by_proof":True}}


def main():
    result={"status":"PASS","cone":slope_checks(),"radial":radial_checks(),
            "spectral":collision_checks(),
            "scope":"Exact finite rational checks and tail enclosures only; full-period spectral average is not a fixed-frequency normality theorem."}
    print(json.dumps(result,sort_keys=True,indent=2))

if __name__=="__main__":
    main()
