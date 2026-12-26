"""Exact rational Bernoulli source, parity and compensation probes.
The complex incomplete sums are finite calibration only, NOT cofinal estimates.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, sqrt
from pathlib import Path
import importlib.util
import json

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("foliorum_probe",HERE/"foliorum_probe.py")
S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)
C=S.C;RN=S.RN;RP=S.RP;CP=S.CP;AP=S.AP
X=tuple(F(o,8) for o in (7,4,3,2))
W=(4,-2,-1,-1)
DENS=tuple(F(8,15)*sum(w for a,w in ((4,2),(3,1),(2,1)) if a<=i<7) for i in range(8))


def dist(x):
    x=F(x)%1
    return min(x,1-x)


def green(x):
    x=F(x)%1
    return x*x-x+F(1,6)


def odd(x):
    return (F(1,4)-dist(x))/2


def even(x):
    return green(2*x)/4


def energy(points,weights,kernel=green):
    return sum((a*b*kernel(x-y) for x,a in zip(points,weights)
                for y,b in zip(points,weights)),F(0))


def primitive_density(d):
    vals=[F(0)]
    for v in d:vals.append(vals[-1]+v/8)
    assert vals[-1]==0
    avg=sum((a+b)/16 for a,b in zip(vals,vals[1:]))
    return 2*sum(((a-avg)**2+(a-avg)*(b-avg)+(b-avg)**2)/24
                 for a,b in zip(vals,vals[1:]))


def primitive_atoms(weights):
    vals=[];v=F(0)
    for i in range(8):
        v+=sum(w for o,w in zip(X,weights) if 8*o==i)
        vals.append(v)
    assert v==0
    avg=sum(vals)/8
    return 2*sum((v-avg)**2 for v in vals)/8


def source_probe():
    assert sum(DENS)/8==1 and sum(W)==0
    jumps=tuple(DENS[i]-DENS[(i-1)%8] for i in range(8))
    assert jumps==tuple(-F(8,15)*sum(w for x,w in zip(X,W) if 8*x==i)
                         for i in range(8))
    mass=sum((F(w,8)*(X[0]-a) for a,w in zip(X[1:],(2,1,1))),F(0))
    assert mass==F(15,64) and mass*F(16,15)==F(1,4)
    # Exact inverse-square integral on every original cell vs literal signed poles.
    for x in (F(1),F(9,8),F(3),F(57,5)):
        direct=sum((F(w,8)/(x-o) for o,w in zip(X,W)),F(0))
        via_density=mass*sum((v*(1/(x-F(i+1,8))-1/(x-F(i,8)))
                              for i,v in enumerate(DENS) if v),F(0))
        assert direct==via_density
    assert green(0)==F(1,6) and green(F(1,2))==-F(1,12)
    assert green(0)-green(F(1,2))==F(1,4)
    assert S.mass_prefix((0,),F(1))==F(1,16)
    z=[v-1 for v in DENS]
    zoo=[(v-z[(i+4)%8])/2 for i,v in enumerate(z)]
    zee=[(v+z[(i+4)%8])/2 for i,v in enumerate(z)]
    l2=sum(v*v/8 for v in z);ol2=sum(v*v/8 for v in zoo)
    j=energy(X,W);jo=energy(X,W,odd);je=energy(X,W,even)
    assert j==primitive_atoms(W)==F(199,32)==2*F(15,8)**2*l2
    assert jo==F(45,8)==2*F(15,8)**2*ol2 and je==F(19,32) and j==jo+je
    ed,eo,ee=map(primitive_density,(z,zoo,zee))
    assert (ed,eo,ee)==(F(3289,86400),F(3,80),F(49,86400))
    assert ed==eo+ee
    # Independent exact integrated-Green energy via piecewise polynomial moments
    # G_e is a folded kernel; its density under x->2x is pairwise averaged.
    folded=tuple((DENS[i]+DENS[i+4])/2-1 for i in range(4))
    assert primitive_density(tuple(v for v in folded for _ in range(2)))/4==ee
    return {"density":[str(v) for v in DENS],"derivative_jumps":[str(v) for v in jumps],
            "raw_mass":str(mass),"analytic_mass":"1/4","future_age_mass":"1/16",
            "antipodal_gap":"1/4","density_l2":str(l2),"odd_density_l2":str(ol2),
            "charge_energy":str(j),"odd_charge_energy":str(jo),"even_charge_energy":str(je),
            "density_energy":str(ed),"odd_density_energy":str(eo),"even_density_energy":str(ee),
            "literal_resolvent_checks":4}


def lane_probe():
    gram=[[16*odd(x-y) for y in X] for x in X]
    assert gram==[[2,-1,-2,-1],[-1,2,1,0],[-2,1,2,1],[-1,0,1,2]]
    nchecks=0
    for a,b,c in product(range(-4,5),repeat=3):
        weights=(a,b,c,-a-b-c)
        e=energy(X,weights,odd)
        assert 8*e==2*a*a+(a+b)**2+(b+c)**2
        assert e>=F(1,40)*sum(v*v for v in weights)
        nchecks+=1
    # Determinant of restricted matrix minus λ(I+11^T) at rational probes.
    def det(M):
        return sum(M[0][i]*(M[1][(i+1)%3]*M[2][(i+2)%3]-
                            M[1][(i+2)%3]*M[2][(i+1)%3]) for i in range(3))
    A=((3,1,0),(1,2,1),(0,1,1))
    for lam in (F(0),F(1,8),F(1,40),F(5,32),F(1,3)):
        val=det([[F(A[i][j],8)-lam*(1+(i==j)) for j in range(3)] for i in range(3)])
        assert val==-(8*lam-1)*(128*lam*lam-40*lam+1)/256
    lo,hi=S.square_root_interval(F(17));sharp=((5-hi)/32,(5-lo)/32)
    assert sharp[0]>F(1,40)>0
    # Half-turn symmetric signed countermeasure is invisible outside fixed addresses.
    assert energy([F(0),F(1,2),F(1,4),F(3,4)],[1,1,-1,-1],odd)==0
    assert energy(X,(1,0,1,0),odd)==0 # fails zero mass restriction
    return {"gram_times_16":[[int(v) for v in row] for row in gram],
            "sharp_constant":"(5-sqrt(17))/32",
            "sharp_interval":C.interval_decimal(*sharp),"zero_sum_integer_checks":nchecks,
            "nonzero_mass_null_control":True,"changed_address_null_control":True}


def metric_probe():
    nchecks=0
    for q in (3,5,7,15,31,64):
        for i in range(q):
            x=F(i,q)
            assert green(0)-green(x)==dist(x)*(1-dist(x))
            assert green(x)==odd(x)+even(x)
            assert energy([F(0),x],[1,-1],odd)==dist(x)
            if i: assert dist(x)>=F(1,q)
            nchecks+=1
    return {"grid_point_checks":nchecks,"integer_alias_requires_winding":True,
            "minimal_edit_squared_norm":"1/Q"}


def ledger_probe(A,N):
    g=C.gamma_probe(A,N)
    f0,f1=map(F,g["finite_part_interval"])
    x=A*(N+1);s0,s1=C.source_bounds(x,32)
    mass0,mass1=x*x*s0,x*x*s1
    a,b=mass0-f1,mass1-f0
    g0,g1=S.gamma_bounds()
    target0,target1=F(1,4)-g1,F(1,4)-g0
    # Direct finite mass error (certified endpoint, not assumed asymptotic constant).
    err=max(abs(mass0-F(1,4)),abs(mass1-F(1,4)))+2/(C.KAPPA*A)+F(1,2*N)
    assert max(abs(a-target1),abs(b-target0))<=err+F(1,10**18)
    return {"A":A,"N":N,"finite_ledger_interval":C.interval_decimal(a,b),
            "finite_mass_interval":C.interval_decimal(mass0,mass1),
            "limit_interval":C.interval_decimal(target0,target1,12),
            "curvature_correction_interval":g["correction_interval"],
            "error_bound":C.interval_decimal(err,err,12)[1]}


def prob_energy(points,kernel=green):
    weights=[F(1,len(points))]*len(points)
    return energy(points,weights,kernel)


def four_rail(points):
    e=prob_energy(points)
    oddvals=[prob_energy([2**j*x for x in points],odd) for j in range(4)]
    f=prob_energy([16*x for x in points])
    assert e==sum((v/4**j for j,v in enumerate(oddvals)),F(0))+f/256
    assert all(v>=0 for v in oddvals)
    return e,oddvals,f


def parity_probe(B=16):
    # Literal, unwrapped rational BBP history (all carries retained).
    U=CP.rational_history(2*B)
    pts=U[B:2*B]
    e,od,f=four_rail(pts)
    H=lcm(*(x.denominator for x in pts))
    assert H%2
    assert all(v>=F(1,8*H*H) for v in od)
    nxt=prob_energy(U[B+1:2*B+1])
    end=F(B-1,2*B*B)
    kicks=2*sum(abs(U[n+1]-16*U[n]) for n in range(B,2*B))/B
    assert abs(nxt-e)<=end and abs(f-nxt)<=kicks
    assert abs(F(255,256)*e-sum((v/4**j for j,v in enumerate(od)),F(0)))<=(end+kicks)/256
    # A distinct exact complete rational orbit tests endpoint-only identity.
    x=F(7,37);complete=[(16**n*x)%1 for n in range(B+1)]
    ec,oc,fc=four_rail(complete[:-1])
    assert fc==prob_energy(complete[1:])
    assert abs(fc-ec)<=end
    # Uniform grid exact floor; mutation raises it, except H=1.
    for q in (3,5,7,15):
        p=[F(i,q) for i in range(q)]
        assert prob_energy(p,odd)==F(1,8*q*q)
        assert prob_energy(p[:-1]+[p[0]],odd)>F(1,8*q*q)
    # Finite prefix of {0,8} tape, exact half-turn symmetry but not uniform.
    bad=[sum((F(8*bit,16**(i+1)) for i,bit in enumerate(bits)),F(0))
         for bits in product((0,1),repeat=3)]
    assert prob_energy(bad,odd)==0 and prob_energy(bad)>0
    return {"B":B,"raw_odd_grid_bits":H.bit_length(),
            "raw_total_green_numeric":float(e),"raw_four_odd_energies_numeric":list(map(float,od)),
            "raw_exact_four_rail_identity":True,"exact_raw_endpoint_kick_bound":True,
            "exact_complete_orbit_endpoint_bound":True,"odd_grid_floor_checks":4,
            "single_rail_countermodel_prefix":True}


def compensation_probe(B=256):
    J=1;h=1;d,q=RN.full_lift(B,h);N=2*B+24
    U=CP.rational_history(N);raw=RP.raw_cofactor(U)
    rows=[AP.chart(U,raw,t,J,h,d,N) for t in range(B,2*B)]
    P={p:RP.literal_lane_ports(N,p,RP.threshold(B,p)) for p in (3,5)}
    # include uncompensated, one compensated, high-divisibility partial,
    # fully compensated, and nonunit frequency. These are retrospective tests.
    settings=[(0,0),(1,0),(0,1),(1-3**3,1-5**2),(1,1)]
    out=[]
    for k3,k5 in settings:
        k={3:k3,5:k5};res=[];twisted=[];checks=0;depths={3:set(),5:set()}
        for row in rows:
            n=row[0];t=n
            pphase=sum((q*16*P[p][0][n-1] for p in P),F(0))
            inv=sum((k[p]*q*16*P[p][0][n-1] for p in P),F(0))
            phi=row[2]-q*C.conic(n)
            residual=sum(((1-k[p])*q*16*P[p][0][n-1] for p in P),F(0))
            assert phi+pphase-inv==phi+residual
            res.append(CP.char(phi+residual))
            twist=F(7,13)*t*t-F(5,17)*t
            twisted.append(CP.char(phi+residual+twist))
            for p in P:
                base=(q*16*P[p][0][n-1]).denominator
                act=((1-k[p])*q*16*P[p][0][n-1]).denominator
                assert act==base//gcd(base,1-k[p])
                depths[p].add(act)
            l=3
            if n+l>=rows[-1][0]+1 or any(any(P[p][3][v] for v in range(n,n+l)) for p in P):continue
            later=sum(((1-k[p])*q*16*P[p][0][n+l-1] for p in P),F(0))
            assert later-residual==(16**l-1)*residual
            for p in P:
                z=(1-k[p])*q*16*P[p][0][n-1]
                denom=z.denominator
                actual=((16**l-1)*z).denominator
                assert actual==denom//gcd(denom,16**l-1)
            checks+=1
        assert checks>0
        mean=abs(sum(res)/B);tm=abs(sum(twisted)/B)
        if (k3,k5)==(1,1):assert mean>.99999 and depths=={3:{1},5:{1}}
        out.append({"k3":k3,"k5":k5,"effective_conductors":{str(p):sorted(v) for p,v in depths.items()},
                    "exact_epoch_lag_rows":checks,"matched_conic_pairing_abs_numeric":mean,
                    "quadratically_twisted_pairing_abs_numeric":tm})
    # Arbitrary real-linear twist on actual smaller conductor pair,
    # including one constant. Complete DFT normalization verifies the
    # coefficient bound with no zero-DC claim under added twist.
    small=[]
    for Q3,Q5 in ((1,25),(9,5),(9,25),(1,1)):
        T=max(1,Q3//3)*max(1,Q5//5)
        f=[CP.char(F(pow(16,t,Q3),Q3)+F(pow(16,t,Q5),Q5)) for t in range(T)]
        coeff=[sum(f[t]*CP.char(F(-m*t,T)) for t in range(T)) for m in range(T)]
        assert max(map(abs,coeff))<=sqrt(Q3*Q5)+1e-10
        twist=F(1,101)
        direct=sum(f[t%T]*CP.char(twist*t) for t in range(2*T+3))
        via=sum(coeff[m]/T*sum(CP.char((F(m,T)+twist)*t) for t in range(2*T+3)) for m in range(T))
        assert abs(direct-via)<1e-10
        small.append({"conductors":[Q3,Q5],"period":T,"twisted_dft_reconstruction":True})
    return {"B":B,"q":q,"comparators":out,"small_product_twist_controls":small,"calibration_only_numeric_phasors":True}


def main():
    print(json.dumps({"status":"exact rational identities and finite phasor calibration; OB-16 OPEN",
        "source":source_probe(),"lane":lane_probe(),"metric":metric_probe(),
        "oily":[ledger_probe(A,32) for A in (16,256,65536)],
        "parity":[parity_probe(B) for B in (8,16,32)],
        "compensation":[compensation_probe(B) for B in (128,256)]},
        indent=2,sort_keys=True))


if __name__=="__main__":main()
