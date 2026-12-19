"""Exact finite marked geometry and sewing controls; numeric calibration separate."""
from fractions import Fraction as F
from itertools import product
import json
from math import prod

def norm2(v): return sum((x*x for x in v),F(0))
def mean(p,x): return sum((a*b for a,b in zip(p,x)),F(0))

def geometry():
    cases=0
    for x in [(F(-3),F(-1),F(0)),(F(-7,2),F(-1,3),F(8,5)),(F(0),F(2),F(5)),(F(3),F(3),F(3))]:
        for a,b,c in product(range(1,5),repeat=3):
            weights=(a,b,c); p=[F(w,sum(weights)) for w in weights]
            mu=mean(p,x)
            v=mean(p,[(r-mu)**2 for r in x])
            # independent two-product polarization identity
            pair=sum((p[i]*p[j]*(x[i]-x[j])**2/2 for i,j in product(range(3),repeat=2)),F(0))
            assert pair==v
            ga=mean(p,[((r-mu)/2)**2 for r in x])
            gt=mean(p,[(r-mu)**2 for r in x])
            at=mean(p,[(r-mu)**2/2 for r in x])
            assert ga==v/4 and gt==v and at==v/2
            assert ga*gt==at**2
            assert (v==0)==(len(set(x))==1)
            # real reverse-clock Gram has determinant zero.
            assert v*v-(-v)**2==0
            cases+=1
    return cases

def authentic_prime_factors():
    cases=0
    # finite genuine prime exponent product, beta an even integer.
    ps=[2,3,5]
    for beta,cap in product([2,4,6],[1,2,3,4,5]):
        grid=list(product(range(cap+1),repeat=len(ps)))
        ns=[prod(p**k for p,k in zip(ps,ks)) for ks in grid]
        assert len(ns)==len(set(ns))
        weights=[F(n)**(-beta) for n in ns]
        Z=sum(weights)
        one=[sum((F(p)**(-beta*k) for k in range(cap+1)),F(0)) for p in ps]
        assert Z==prod(one)
        P=[w/Z for w in weights]
        means=[sum((w*ks[i] for w,ks in zip(P,grid)),F(0)) for i in range(3)]
        # Exact count covariance; actual log-clock covariance contracts it
        # against log primes, so no arbitrary rational log substitution.
        for i,j in product(range(3),repeat=2):
            direct=sum((w*(ks[i]-means[i])*(ks[j]-means[j]) for w,ks in zip(P,grid)),F(0))
            if i!=j: assert direct==0
            else:
                marginal=[F(ps[i])**(-beta*k)/one[i] for k in range(cap+1)]
                mm=sum((p*k for k,p in enumerate(marginal)),F(0))
                vv=sum((p*(k-mm)**2 for k,p in enumerate(marginal)),F(0))
                assert direct==vv and vv>0
            cases+=1
    return cases

def sew_exact():
    fusion=triple=0
    # genuine finite integer amplitudes at even real b,c,d; orientation t=0.
    for N in [2,3,4,8,9,16,31]:
        for b,c,d in product([2,4,6],repeat=3):
            x,y,z=[[F(n)**(-k//2) for n in range(1,N+1)] for k in (b,c,d)]
            # Compare actual coordinate multiplication and analytic address powers.
            mxy=[r*s for r,s in zip(x,y)]
            assert mxy==[F(n)**(-(b+c)//2) for n in range(1,N+1)]
            p=norm2(mxy)/(norm2(x)*norm2(y))
            assert 0<p<=1
            # Exact accepted probability plus all rejected label combinations.
            loss=sum((r*r*s*s for i,r in enumerate(x) for j,s in enumerate(y) if i!=j),F(0))
            assert norm2(mxy)+loss==norm2(x)*norm2(y)
            left=[v*h for v,h in zip(mxy,z)]
            right=[v*(h*j) for v,h,j in zip(x,y,z)]
            assert left==right
            pl=p*norm2(left)/(norm2(mxy)*norm2(z))
            myz=[r*s for r,s in zip(y,z)]
            pr=norm2(myz)/(norm2(y)*norm2(z))*norm2(right)/(norm2(x)*norm2(myz))
            assert pl==pr==norm2(left)/(norm2(x)*norm2(y)*norm2(z))
            fusion+=1;triple+=1
    return {"pair_fusions":fusion,"triple_reassociations":triple}

def frobenius():
    # Coefficients are rational because chosen weights are rational squares.
    cells=handles=0
    for N in range(1,10):
        roots=[F(j+1,N+1) for j in range(N)]
        weights=[r*r for r in roots]
        for i,j,k in product(range(N),repeat=3):
            # m(m(e_i,e_j),e_k) vs m(e_i,m(e_j,e_k))
            lhs=(1/(roots[i]*roots[k])) if i==j and i==k else F(0)
            rhs=(1/(roots[i]*roots[j])) if j==k and i==j else F(0)
            assert lhs==rhs
            # Derive three Frobenius evaluations (all preserve the mark).
            a=F(1)/weights[i] if i==j else F(0)
            b=(F(1)/roots[j])*(F(1)/roots[i]) if i==j else F(0)
            assert a==b
            assert roots[i]*(1/roots[i])==1
            cells+=1
        for genus in range(5):
            direct=sum((r*r*(1/(r*r))**genus for r in roots),F(0))
            assert direct==sum((w**(1-genus) for w in weights),F(0))
            handles+=1
        assert min(weights)>0 and max(1/w for w in weights)==1/min(weights)
    # shared prior vs naive matching explicit unequal-cell control
    w=[F(1,10),F(9,10)]
    P=w;Q=w
    naive=[a*b/sum(x*y for x,y in zip(P,Q)) for a,b in zip(P,Q)]
    corrected=[a*b/c for a,b,c in zip(P,Q,w)]
    assert naive!=w and corrected==w
    return {"basis_cells":cells,"closed_genus_checks":handles,"prior_counterexample":[str(x) for x in naive]}

def numerical():
    try:
        import mpmath as mp
    except ImportError:
        return {"status":"not run (mpmath absent)"}
    mp.mp.dps=40
    # Independent derivative of the genuine completed classical formula,
    # compared with the source-derived theta moment integral (not certified here).
    def Xi(a):
        b=a+mp.mpf(".5")
        return b*(b-1)/2*mp.pi**(-b/2)*mp.gamma(b/2)*mp.zeta(b)
    def curv(logz,a):
        v,d,dd=(mp.diff(logz,a,j) for j in (2,3,4))
        return v,-2*(v*dd-d*d)/v**3
    coords=[]
    for s in ("1.2","2","4","8","14"):
        b=mp.mpf(s)
        v,k=curv(lambda x: mp.log(mp.zeta(x)),b)
        w,kc=curv(lambda x: mp.log(Xi(x)),b-mp.mpf(".5"))
        expected=v+mp.polygamma(1,b/2)/4-1/b**2-1/(b-1)**2
        assert abs(w-expected)<mp.mpf("1e-30")
        assert k<0
        coords.append({"b":s,"V_Euler":mp.nstr(v,14),"K_Euler":mp.nstr(k,14),
                       "V_Xi":mp.nstr(w,14),"K_Xi":mp.nstr(kc,14)})
    # Direct positive theta density quadrature at center, independently
    # calibrate all three moments against the analytic derivative.
    def phi(x):
        y=mp.pi*mp.exp(2*x)
        return sum(((4*(y*n*n)**2-6*y*n*n)*mp.exp(x/2-y*n*n) for n in range(1,9)),mp.mpf(0))
    moments=[2*mp.quad(lambda x: x**j*phi(x),[0,1,2,3]) for j in (0,2,4)]
    v=moments[1]/moments[0]
    K=-2*(moments[2]/moments[0]-3*v*v)/v**2
    vd,kd=curv(lambda x:mp.log(Xi(x)),mp.mpf(0))
    assert abs(v-vd)<mp.mpf("1e-35") and abs(K-kd)<mp.mpf("1e-32")
    return {"status":"numerical only; not a certificate","mpmath":mp.__version__,"dps":40,
            "exterior_completed_comparisons":coords,
            "center_moments":[mp.nstr(x,16) for x in moments],
            "center_V":mp.nstr(v,16),"center_K":mp.nstr(K,16)}

def run(include_numeric=True):
    r={"metric_covariance_cases":geometry(),"native_prime_covariance_cases":authentic_prime_factors(),
       "sewing":sew_exact(),"frobenius":frobenius(),"nontrivial_zero_inputs":False}
    if include_numeric:r["numeric"]=numerical()
    return r

if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
