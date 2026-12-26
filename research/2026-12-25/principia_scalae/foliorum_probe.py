"""Marked conic sheets, exact aperture/constant certificates, finite atlas tests.
Complex phase/FFT outputs calibrate operators only, not asymptotic proofs.
"""
from fractions import Fraction as F
from math import sqrt
from itertools import product
from pathlib import Path
import importlib.util
import json

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("conicae_probe",HERE/"conicae_probe.py")
C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C)
RN=C.RN;RP=C.RP;CP=C.CP;AP=C.AP
LANE_WEIGHTS=(6,4,5)
DIGITS={sum(w for w,on in zip(LANE_WEIGHTS,bits) if on):bits
        for bits in product((0,1),repeat=3)}
ETA=F(1,64)


def square_root_interval(lo,hi=None):
    if hi is None: hi=lo
    return C.sqrt_bounds(F(lo))[0],C.sqrt_bounds(F(hi))[1]


def sheet_brackets(n):
    """Exact rational brackets from the actual positive source (no float root)."""
    X=F(n)-C.MU;lo,hi=C.source_bounds(n)
    L2lo,L2hi=1/(4*hi),1/(4*lo)
    assert 0<L2lo<L2hi<X*X
    Klo,Khi=X*X-L2hi,X*X-L2lo
    rho0,rho1=Klo/(X*X+L2hi),Khi/(X*X+L2lo)
    s0,s1=square_root_interval((1+rho0)/2,(1+rho1)/2)
    a0,a1=square_root_interval((1-rho1)/2,(1-rho0)/2)
    R0,R1=square_root_interval(X*X+L2lo,X*X+L2hi)
    d0,d1=C.delta_bounds(n)
    # Certify interval contact of the two independently expanded forms.
    assert d0>0 and max(d0,R0*(s0-a1))<=min(d1,R1*(s1-a0))
    assert s0>a1
    return {"K":(Klo,Khi),"rho":(rho0,rho1),"s":(s0,s1),"a":(a0,a1),
            "delta":(d0,d1),"R":(R0,R1)}


def exact_sheet_identity(X,L):
    """Algebraic identity using rational test vectors, never numerical equality."""
    assert X>L>0
    u,v=X+L,X-L;N2=u*u+v*v
    rho=2*u*v/N2
    s2=(u+v)**2/(2*N2);a2=(u-v)**2/(2*N2)
    assert u*v==X*X-L*L
    assert s2+a2==1 and s2-a2==rho
    assert 2*X*L/N2==(X*L)/(X*X+L*L)
    # Radial amplification of the parity difference: common sqrt denom.
    assert ((u+v)/2-(u-v)/2)==X-L
    return rho,s2,a2


def gamma_bounds(N=65536):
    # Exact rational enclosure of H_N by integer fixed-point sums.
    scale=10**30
    h=sum(scale//n for n in range(1,N+1))
    h0,h1=F(h,scale),F(h+N,scale)
    l0,l1=C.log_bounds(N+1)
    return h0-l1+F(1,2*(N+1)),h1-l0+F(1,2*N)


def inverse_return(lags,steps=128):
    lo=F(0);hi=F(1)
    assert len(lags)>=2
    for _ in range(steps):
        x=(lo+hi)/2
        if sum(x**j for j in lags)<=1:lo=x
        else:hi=x
    assert sum(lo**j for j in lags)<=1<=sum(hi**j for j in lags)
    return lo,hi


def mass_prefix(digits,tail=F(0)):
    assert all(d in DIGITS for d in digits) and 0<=tail<=1
    n=len(digits)
    return sum((F(d,16**(i+1)) for i,d in enumerate(digits)),F(0))+tail/16**n


def aperture_probe():
    assert set(DIGITS)=={0,4,5,6,9,10,11,15}
    assert len(DIGITS)==8
    masses=[F(l,15) for l in LANE_WEIGHTS]
    assert masses==[F(2,5),F(4,15),F(1,3)]
    assert sum(masses)==1
    for k in range(1,5):
        for j in range(3):
            assert sum(F(LANE_WEIGHTS[j],16**(a+1)) for a in range(k))+masses[j]/16**k==masses[j]
    for n in range(1,5):
        for seq in product(sorted(DIGITS),repeat=n):
            m=mass_prefix(seq)
            assert m+mass_prefix(tuple(15-d for d in seq),F(1))==1
    assert mass_prefix((4,),F(1))==mass_prefix((5,),F(0))
    assert all(not (F(d,16)<=F(1,2)<=F(d+1,16)) for d in DIGITS)
    sg= square_root_interval(F(5))
    g2=(F(3)-sg[1])/2,(F(3)-sg[0])/2
    assert F(97,256)<g2[0]<g2[1]<F(98,256)
    ss=square_root_interval(F(2))
    silver2=(3-2*ss[1],3-2*ss[0])
    assert F(2,16)<silver2[0]<silver2[1]<F(3,16)
    return {"digit_set":sorted(DIGITS),"lane_masses":[str(x) for x in masses],
            "age0":"15/16","later_ages":"1/16","excluded_open_gap":["7/16","9/16"],
            "dimension":"3/4","finite_prefix_complement_checks":sum(8**n for n in range(1,5)),
            "endpoint_alias_preserved":True,"golden_squared_excluded":True,
            "silver_squared_excluded":True}


def nearest_gamma_aperture():
    g0,g1=gamma_bounds();lo,hi=g0*g0,g1*g1
    digits=[]
    for _ in range(12):
        k=(16*lo).__floor__();j=(16*hi).__floor__()
        assert k==j
        if k not in DIGITS:break
        digits.append(k);lo=16*lo-k;hi=16*hi-k
    assert digits==[5,5,4,11] and k==2
    below=max(d for d in DIGITS if d<k)
    above=min(d for d in DIGITS if d>k)
    left=mass_prefix(tuple(digits+[below]),F(1))
    right=mass_prefix(tuple(digits+[above]),F(0))
    assert left==F(349361,1048576) and right==F(87341,262144)
    assert left<g0*g0<g1*g1<right
    a,b=square_root_interval(left);c,d=square_root_interval(right)
    assert b<g0<g1<c
    assert g1-a<c-g1   # left distance strictly smaller even at worst bound
    dlo,dhi=a-g1,b-g0;elo,ehi=c-g1,d-g0
    assert F(-11357,10**10)<dlo<dhi<F(-11354,10**10)
    assert F(13425,10**10)<elo<ehi<F(13429,10**10)
    return {"gamma_squared_prefix":"554B2","forbidden_digit":2,
            "lower_mass":str(left),"upper_mass":str(right),
            "lower_amplitude_interval":C.interval_decimal(a,b,14),
            "upper_amplitude_interval":C.interval_decimal(c,d,14),
            "lower_minus_gamma_interval":C.interval_decimal(dlo,dhi,12),
            "upper_minus_gamma_interval":C.interval_decimal(elo,ehi,12),
            "nearest":"lower","mechanism":"nearest-match comparison, not a source-selected actual observer"}


def constant_atlas():
    gam0,gam1=gamma_bounds()
    atlas=[]
    def item(name,bounds,meaning,mechanism):
        x,y=bounds
        assert 0<=x<=y<=1
        diff0,diff1=x-gam1,y-gam0
        assert diff0>0 or diff1<0
        atlas.append({"constant":name,"value_interval":C.interval_decimal(x,y,14),
                      "minus_gamma_interval":C.interval_decimal(diff0,diff1,10),
                      "sign":"positive" if diff0>0 else "negative",
                      "mechanism":mechanism,"meaning":meaning})
    item("1",(F(1),F(1)),"single retained mark / symmetric unit","equal-sheet")
    for m in (2,3,4,5,8,16):
        item(f"1/sqrt({m})",square_root_interval(F(1,m)),
             f"one coordinate of {m} equal orthogonal marks",
             "native conic-sheet coordinate" if m==2 else "equal-sheet comparison")
    for l,meaning in [(6,"offset 4 negative lane group"),(4,"offset 3 negative lane group"),(5,"offset 2 negative lane group")]:
        for x,label in ((l,meaning),(15-l,"complement of "+meaning)):
            item(f"sqrt({x}/15)",square_root_interval(F(x,15)),label,"native BBP whole-mark amplitude")
    for n in (15,1):
        item(f"sqrt({n}/16)",square_root_interval(F(n,16)),
             "age zero" if n==15 else "all later ages","native BBP whole-mark amplitude")
    for k in (1,2,3,4):
        a,b=square_root_interval(F(k*k+4));r=((a-k)/2,(b-k)/2)
        item(f"inverse metallic {k}",r,"positive projective recurrence coordinate",
             "native silver exchange coordinate (not its recurrence)" if k==2 else "metallic return comparison")
        item(f"metallic {k} Cayley x",(F(k)/b,F(k)/a),
             f"unit circle direction {k}:2","circle projection comparison")
        item(f"metallic {k} Cayley y",(F(2)/b,F(2)/a),
             f"unit circle direction {k}:2","circle projection comparison")
    for name,lag in (("inverse plastic",(2,3)),("inverse supergolden",(1,3)),
                     ("inverse tribonacci",(1,2,3)),("inverse tetranacci",(1,2,3,4))):
        item(name,inverse_return(lag),"positive recurrence root with lags "+str(lag),
             "delay recurrence comparison")
    sq5=square_root_interval(F(5));sq2=square_root_interval(F(2))
    for name,br,meaning in [
        ("cos(pi/3)",(F(1,2),F(1,2)),"equilateral half-sector"),
        ("cos(pi/5)",((1+sq5[0])/4,(1+sq5[1])/4),"pentagonal half-sector"),
        ("sin(pi/5)",square_root_interval((5-sq5[1])/8,(5-sq5[0])/8),"pentagonal complementary projection"),
        ("cos(pi/6)",square_root_interval(F(3,4)),"hexagonal half-sector"),
        ("cos(pi/8)",square_root_interval((2+sq2[0])/4,(2+sq2[1])/4),"octagonal half-sector"),
        ("sin(pi/8)",square_root_interval((2-sq2[1])/4,(2-sq2[0])/4),"octagonal complementary projection"),
    ]: item(name,br,meaning,"cyclotomic projection comparison")
    return {"gamma_interval":C.interval_decimal(gam0,gam1,12),"exactly_bracketed":True,"entries":atlas}


def paired_ledger(A,N):
    # Conic Gamma receipt has outward rational brackets; same source sheet endpoint.
    g=C.gamma_probe(A,N)
    s0,s1=sheet_brackets(A*(N+1))["s"]
    f0,f1=map(F,g["finite_part_interval"])
    lo,hi=s0-f1,s1-f0
    assert lo>0
    gam0,gam1=gamma_bounds()
    h0,h1=square_root_interval(F(1,2))
    err=2/(C.KAPPA*A)+F(1,2*N)+(s1-h0)
    assert max(abs(lo-(h1-gam0)),abs(hi-(h0-gam1)))<=err
    return {"A":A,"N":N,"paired_ledger_interval":C.interval_decimal(lo,hi),
            "native_limit_interval":C.interval_decimal(h0-gam1,h1-gam0,12),
            "retained_correction_interval":g["correction_interval"],
            "total_retained_error_upper":C.interval_decimal(err,err,12)[1]}


def conic_derivative(x,a,d,k):
    z=F(x)-a;Q=z*z-d
    values=[1/(4*Q)]
    for i in range(1,k+1):
        lower=2*i*z*values[i-1]
        if i>=2:lower+=i*(i-1)*values[i-2]
        values.append(-lower/Q)
    return values[k]


def far_leaf_probe(B=256):
    # Finite literal two-port fixture from parent. Real phase difference at
    # wrong shift uses exact rational derivative/tail bounds.
    r=RN.prime_difference_probe(B);n=r["finite_epoch_anchor"];q=r["q"]
    shifts=tuple(r["finite_strides"])
    a=F(0);d=C.D
    assert abs(a-C.MU)>F(1,10)
    def val(t):
        return RN.S_derivative(t,2,24)[0]-conic_derivative(t,a,d,2)
    dd=q*RN.finite_diff(val,n,shifts)
    debt=abs(q)*sum((RN.S_derivative(n+sum(i*j for i,j in zip(bits,shifts)),2,24)[1]
                    for bits in product((0,1),repeat=2)),F(0))
    assert dd-debt>0
    # Quadratic comparison disappears at leaf second derivative.
    poly=lambda t:F(5,13)*t*t-F(2,5)*t+F(1,7)
    assert RN.finite_diff(poly,n,shifts)==2*F(5,13)*shifts[0]*shifts[1]
    assert RN.finite_diff(poly,n,shifts+(1,))==0
    return {"B":B,"wrong_shift":"0","prime_conductors":r["primary_conductors"],
            "real_leaf_curvature_interval":C.interval_decimal(dd-debt,dd+debt),
            "positive_sign":True}


def twisted_primary_lag_probe(B=256):
    N=2*B+40;d,q=RN.full_lift(B,1)
    bank={p:RP.literal_lane_ports(N,p,RP.threshold(B,p)) for p in (3,5)}
    a=3;f=lambda t:F(7,13)*t*t-F(5,17)*t
    checks=0
    for n in range(B,2*B-a):
        if any(any(v[3][t] for t in range(n+1,n+a+1)) for v in bank.values()):
            continue
        orig=lambda t:q*16*sum((v[0][t] for v in bank.values()),F(0))+f(t)
        pred=q*16*(16**a-1)*sum((v[0][n] for v in bank.values()),F(0))+f(n+a)-f(n)
        assert orig(n+a)-orig(n)==pred
        assert f(n+a)-f(n)==F(7,13)*(2*a*n+a*a)-F(5,17)*a
        checks+=1
    assert checks>0
    return {"B":B,"lag":a,"exact_joint_twisted_lag_rows":checks,
            "quadratic_difference_linear":True}


def dictionary_probe(B=256,bank=(3,5)):
    # Actual high lift and cofactor, finite atlas and calibration age width 4.
    J=1;h=1;d,q=RN.full_lift(B,h);N=2*B+20
    U=CP.rational_history(N);R=RP.raw_cofactor(U)
    rows=[AP.chart(U,R,t,J,h,d,N) for t in range(B,2*B)]
    A=[CP.char(row[2]) for row in rows]
    Dvec=[CP.char(q*C.conic(row[0])) for row in rows]
    c=AP.actual_coefficient(B,J,3)[0]
    P=[F(0)]*(N+1)
    for p in bank:
        hist,_,_,_=RP.literal_lane_ports(N,p,RP.threshold(B,p))
        P=[x+y for x,y in zip(P,hist)]
    Pph=[];Cph=[]
    for row in rows:
        n=row[0];Pph.append(CP.char(q*16*P[n-1]));Cph.append(CP.char(q*16*(U[n-1]-P[n-1])))
        H,theta,k,_,_,_=R[n-1]
        assert (q*16*(U[n-1]-theta/H)-row[3]).denominator==1
    C_lo=CP.vlow(Cph,max(1,B//32))
    Fhi=[p*(x-y) for p,x,y in zip(Pph,Cph,C_lo)]
    hit=C.global_project(Fhi,Dvec,max(1,B//32))
    Z=[a*p for a,p in zip(A,Pph)]
    Y=[x*p.conjugate()*v for x,p,v in zip(c,Pph,hit)]
    # Fixed calibration atoms include exact conic, wrong shift, near shift,
    # arbitrary declared quadratic twists; no fitting from Z/Y.
    settings=[(C.MU,C.D,F(0),F(0)),
              (F(0),C.D,F(1,7),F(3,13)),
              (C.MU+F(1,B),F(0),F(-1,17),F(5,11))]
    atoms=[[CP.char(-q*C.conic(row[0],a,off)+j*t*t+k*t)
            for t,row in enumerate(rows)] for a,off,j,k in settings]
    G=[[RP.inner(x,y) for y in atoms] for x in atoms]
    gramlow=min(G[i][i].real-sum(abs(G[i][j]) for j in range(len(atoms)) if j!=i)
                for i in range(len(atoms)))
    assert gramlow>0
    basis=[]
    for atom in atoms:
        v=atom[:]
        for e in basis:
            z=RP.inner(e,v);v=[x-z*a for x,a in zip(v,e)]
        norm=RP.norm(v);assert norm>0
        basis.append([x/norm for x in v])
    def project(v):
        out=[0j]*B
        for e in basis:
            a=RP.inner(e,v);out=[x+a*y for x,y in zip(out,e)]
        return out
    Zbar=[z.conjugate() for z in Z]
    means=[abs(RP.inner(Zbar,a)) for a in atoms]
    proj_bound=sqrt(sum(x*x for x in means)/gramlow)
    assert RP.norm(project(Zbar))<=proj_bound+1e-10
    yhit=project(Y);Yperp=[x-y for x,y in zip(Y,yhit)]
    removed=AP.mean([z*y for z,y in zip(Z,yhit)])
    full=AP.mean([z*y for z,y in zip(Z,Y)])
    residual=AP.mean([z*y for z,y in zip(Z,Yperp)])
    assert abs(full-removed-residual)<1e-10
    assert abs(removed)<=proj_bound*RP.norm(Y)+1e-10
    w,_,_=RP.fleet(4);Uc,Vc,cov,fact,shared,_=RP.columns(Z,Yperp,w,[True]*B)
    assert abs(shared-residual)<1e-10 and abs(cov+fact-residual)<1e-10
    rbasis=RP.adaptive_basis(Vc,2);rdel=RP.projected_pair(Uc,Vc,rbasis)
    cap=float(max(w))*(1+3*RP.max_offdiag(Z,4))
    rbound=sqrt(len(rbasis)*cap)*sqrt(sum(RP.norm(v)**2 for v in Vc))
    assert abs(rdel)<=rbound+1e-10
    # True matched-but-fully-compensated comparison: retains nearly unit lock.
    comp=[p.conjugate()*z.conjugate() for p,z in zip(Pph,Dvec)]
    lock=AP.mean([z*y for z,y in zip(Z,comp)])
    # Exact even lift preserves original scalar pairing (finite complex test).
    even=AP.mean([z*y/2+z*y/2 for z,y in zip(Z,comp)])
    odd=AP.mean([z*y/2-z*y/2 for z,y in zip(Z,comp)])
    assert abs(even-lock)<1e-12 and abs(odd)<1e-12
    return {"B":B,"bank":list(bank),"q":q,"finite_age_width":4,
            "dictionary_gram_lower_numeric":gramlow,
            "atom_pairings_numeric":means,"source_projection_bound":proj_bound,
            "source_projection_norm":RP.norm(project(Zbar)),
            "full_real":full.real,"removed_abs":abs(removed),
            "remaining_real":residual.real,"centered_real":cov.real,
            "factored_real":fact.real,"rank_deleted_abs":abs(rdel),"rank_bound":rbound,
            "compensated_lock_real":lock.real,"even_lock_real":even.real,"odd_lift_abs":abs(odd),
            "calibration_only":True}


def main():
    sheets=[]
    for x in (1,8,32,128,512):
        br=sheet_brackets(x)
        sheets.append({"n":x,**{k:C.interval_decimal(*v) for k,v in br.items()}})
    print(json.dumps({"status":"exact brackets and finite complex calibrations; selected trace OPEN",
                      "sheet_brackets":sheets,"paired_ledgers":[paired_ledger(A,128) for A in (16,256,65536)],
                      "aperture":aperture_probe(),"nearest_gamma_aperture":nearest_gamma_aperture(),"constants":constant_atlas(),
                      "far_leaf":far_leaf_probe(),"twisted_lag":twisted_primary_lag_probe(),
                      "dictionary":[dictionary_probe(128,(3,)),dictionary_probe(256,(3,5))]},
                      indent=2,sort_keys=True))

if __name__=="__main__":main()
