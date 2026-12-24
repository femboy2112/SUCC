"""Exact binary curvature/paired-spectrum calibration; no floating Fourier sums."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys
import json

sys.path.insert(0,str(Path(__file__).resolve().parents[2] /
                      "2026-12-19/principia_elliptica_spectralis"))
from radial_probe import forcing, tails
from shear_probe import source


def rmod(t,q):
    return (4*pow(8*t-7,-1,q)-pow(8*t-3,-1,q)
            -(3*t-1)*pow((2*t-1)*(4*t-1),-1,q))%q


def coeff(t,j,q):
    assert j>=1
    return (4*(-8)**j*pow(pow(8*t-7,-1,q),j+1,q)
            -(-8)**j*pow(pow(8*t-3,-1,q),j+1,q)
            -((-2)**j//2)*pow(pow(2*t-1,-1,q),j+1,q)
            -((-4)**j//2)*pow(pow(4*t-1,-1,q),j+1,q))%q


def steady(t,q,j=0):
    scale=1
    result=0
    while scale<q:
        result+=scale*(rmod(t,q) if j==0 else coeff(t,j,q))
        t-=1
        scale*=16
    return result%q


def clock(q):
    vals=[0]
    for n in range(1,q+1):
        vals.append((16*vals[-1]+rmod(n,q))%q)
    assert vals[-1]==0
    vals.pop()
    assert len(set(vals))==q
    assert all(steady(n,q)==x for n,x in enumerate(vals))
    return vals


def val(x):
    assert x
    return (abs(x)&-abs(x)).bit_length()-1


def check_even_lag(f,q,h,l,direct):
    # f carries the exponent G, not the complex character.
    delta=[(f[(n+l)%q]-f[n])%q for n in range(q)]
    if l%(q//8)==0:
        assert all(x==(3*l)%q for x in delta)
        return 1,q,0
    u=2**(q.bit_length()-1-val(l)-3)
    assert all((delta[(n+u)%q]-x)%q==q//2 for n,x in enumerate(delta))
    if direct:
        counts=Counter((-h*x)%q for x in delta)
        # Independent cyclotomic coefficient cancellation.
        assert all(counts[k]==counts[k+q//2] for k in range(q//2))
    return 0,q,q//2 if direct else 0


def paired_inverse(q,h):
    # Fourier transform of the certified even-lag correlation:
    # eight nonzero rows at l=j*q/8, with phase -3*h*l/q.
    ok=0
    for k in range(q//2):
        exps=[((-3*h-k)*j*(q//8))%q for j in range(8)]
        want=(k+3*h)%8==0
        if want:
            assert set(exps)=={0}
            ok+=1
        else:
            c=Counter(exps)
            assert all(c[x]==c[x+q//2] for x in range(q//2))
    assert ok==q//16
    return ok


def main():
    rows=[]
    lag_rows=[]
    lag_deriv=lag_coeff=0
    deriv=coeffs=steady_checks=source_checks=0
    for q in (32,64,128,256,512,1024,4096):
        f=clock(q)
        steady_checks+=q
        # Independent exact rational source, at addresses not all at origin.
        for n in (1,2,3,7,19,32,63,65,127):
            r,d=forcing(n)
            assert (r,d)==source(n)
            assert rmod(n,q)==r.numerator*pow(r.denominator,-1,q)%q
            source_checks+=1
        for n in range(0,q,max(1,q//64)):
            assert steady(n,q,1)%8==3
            for j in range(1,min(6,q.bit_length()-1)):
                x=steady(n,q,j)
                assert val(x)==j-1
                coeffs+=1
            for u in (2,4,6,8,12,16):
                if val(u)+2 < q.bit_length()-1:
                    diff=(steady(n+u,q,1)-steady(n,q,1))%q
                    assert val(diff)==val(u)+2
                    deriv+=1
        # Fixed odd AND even temporal lags: independent derivative and
        # Taylor coefficient tests, including rotated-difference profiles.
        B=q.bit_length()-1
        for l in (1,2,3,6,13):
            v=val(l)
            for n in range(0,q,max(1,q//16)):
                if 2+v<B:
                    assert val((steady(n+l,q,2)-steady(n,q,2))%q)==2+v
                    lag_coeff+=1
                for u in (2,4,6):
                    if 3+v+val(u)<B:
                        diff=(steady(n+l+u,q,1)-steady(n+u,q,1)
                              -steady(n+l,q,1)+steady(n,q,1))%q
                        assert val(diff)==3+v+val(u)
                        lag_deriv+=1
            m=(B+1)//2
            L=B-m
            if L>v+3:
                # Count the stationary residue cells exactly; verify inner
                # linear phase congruence on full binary period.
                for ratio in (False,True):
                    def D(n):
                        return (f[(n+l)%q]-f[n%q])%q
                    def Dp(n):
                        return (steady(n+l,q,1)-steady(n,q,1))%q
                    def G(n):
                        return (D(n+3)-16*D(n+2))%q if ratio else D(n+3)
                    def Gp(n):
                        return (Dp(n+3)-16*Dp(n+2))%q if ratio else Dp(n+3)
                    surviving=0
                    for x in range(2**m):
                        d=Gp(x)
                        assert all((G(x+(2**m)*y)-G(x)-(2**m)*y*d)%q==0
                                   for y in range(2**L))
                        surviving+=d%(2**L)==0
                    cap=min(2**m,2**(m-L+v+4))
                    assert surviving<=cap
                    lag_rows.append(dict(q=q,lag=l,ratio=ratio,surviving=surviving,
                                         cap=cap,cells=2**m,modular_checks=q))
        # One shifted authentic clock AND its ratio with another
        # aligned depth (Q ratio 16). Distinct fresh high-q holdout
        # shifts are reserved, not used in the all-lag training cells.
        a,b=(7,4) if q==4096 else (3,2)
        ratio=16**(a-b)
        profiles=[("carrier",[f[(n+a)%q] for n in range(q)]),
                  ("ratio",[(f[(n+a)%q]-ratio*f[(n+b)%q])%q for n in range(q)])]
        # 4096 holdout ratio nontrivial: also test adjacent depths.
        if q==4096:
            profiles.append(("adjacent_holdout",[(f[(n+11)%q]-16*f[(n+10)%q])%q for n in range(q)]))
        for name,g in profiles:
            lags=list(range(0,q,2)) if q<=512 else sorted(set(
                [j*q//8 for j in range(8)] +
                [2*i for i in (1,3,7,13,19,37,61)] +
                [2**i for i in range(1,q.bit_length()-3)]))
            coherent=checks=cyclo=0
            for l in lags:
                a0,b0,c0=check_even_lag(g,q,-3,l,direct=q<=512)
                coherent+=a0; checks+=b0; cyclo+=c0
            pairs=paired_inverse(q,-3)
            rows.append(dict(q=q,profile=name,lags=len(lags),coherent_lags=coherent,
                             modular_checks=checks,cyclotomic_checks=cyclo,
                             nonzero_pairs=pairs,paired_mass=str(F(16,q)),
                             exhaustive=(q<=512)))
    # Actual signed half-lag root angle relative to unwrapped analytic phase:
    # independent rational moment enclosures, no pi digit evaluations.
    M=480
    U=[F(0)]
    for n in range(1,M+1):
        U.append(16*U[-1]+forcing(n)[0])
    pairchecks=0
    for a,h,N,j in ((1,1,13,1),(1,-3,31,5),(2,1,23,2),
                    (2,4,71,3),(3,64,51,4),(2,-2,173,2)):
        Q=16**a
        from math import gcd
        q=Q//gcd(Q,h)
        l=j*q//2
        for n in range(N,N+5):
            m=n+l
            x=U[n+a]; y=U[m+a]
            bx=x.numerator*pow(x.denominator,-1,Q)%Q
            by=y.numerator*pow(y.denominator,-1,Q)%Q
            assert F(h*(by-bx),Q)%1==F(j%2,2)
            diff=(y-x)/Q-(U[m]-U[n])
            t0,t1=tails(n,24)[0],tails(m,24)[0]
            u0,u1=tails(n+a,24)[0],tails(m+a,24)[0]
            signed=(t1-t0)+(u0-u1)/Q
            assert signed.contains(diff)
            actual=u0-u1
            bound=F(16*l,(8*(n+a)+1)*(8*(n+a)+2)*(8*(n+a)+3))
            assert 0<actual.lo<=actual.hi<=bound
            pairchecks+=1
    # Integer linear mask: still isometric, but one-line spectral lock.
    q=256
    lin=list(range(q))
    delta=[(lin[(n+2)%q]-lin[n])%q for n in range(q)]
    assert set(delta)=={2}  # prescribed native zero-lag test fails
    # Curved mask with a constant invariant payload: the allowed paired
    # masses sum to one despite the individual line bound 16/q.
    assert paired_inverse(q,1)*F(16,q)==1
    # Exact row-sum bound for the single-line projection estimate.
    for i in range(64):
        assert F(3*i+1,3*4**i)<=F(1,3)
    return dict(status="PASS",steady_clock_checks=steady_checks,source_checks=source_checks,
                coefficient_checks=coeffs,derivative_checks=deriv,profiles=rows,
                lag_coefficient_checks=lag_coeff,lag_derivative_checks=lag_deriv,
                lag_stationary_cells=lag_rows,
                signed_analytic_pairs=pairchecks,linear_clock_rejected=True,
                constant_payload_dense_energy="1",row_sum_checks=64,
                asymptotic_zero_atom_proved=False)


if __name__=="__main__":
    print(json.dumps(main(),sort_keys=True,indent=2))
